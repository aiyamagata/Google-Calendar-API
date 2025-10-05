"""
Google Calendar API クライアント
カレンダーの予定を取得する機能を提供
"""

import os
import pickle
from datetime import datetime, timedelta
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


class GoogleCalendarClient:
    """Google Calendar API クライアントクラス"""
    
    # スコープ（読み取り専用）
    SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']
    
    def __init__(self, credentials_file=None, token_file=None):
        """
        GoogleCalendarClient を初期化
        
        Args:
            credentials_file (str): Google Cloud Console からダウンロードした認証情報ファイルのパス
            token_file (str): 保存されたトークンファイルのパス
        """
        self.credentials_file = credentials_file or 'credentials.json'
        self.token_file = token_file or 'token.pickle'
        self.service = None
        self._authenticate()
    
    def _authenticate(self):
        """
        Google Calendar API の認証を実行
        OAuth 2.0 フローを使用して認証を行い、トークンを保存
        """
        creds = None
        
        # 既存のトークンファイルがあるかチェック
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                creds = pickle.load(token)
        
        # トークンが有効でない場合は再認証
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                print("🔄 トークンを更新しています...")
                creds.refresh(Request())
            else:
                print("🔐 Google Calendar API の認証を開始します...")
                print("📝 ブラウザが開いてGoogle認証画面が表示されます。")
                print("⚠️  「このアプリは確認されていません」と表示された場合：")
                print("   1. 「詳細」をクリック")
                print("   2. 「（アプリ名）に移動（安全ではありません）」をクリック")
                print("   3. 会社のGoogleアカウントでログインして権限を許可")
                print("")
                if not os.path.exists(self.credentials_file):
                    raise FileNotFoundError(
                        f"認証情報ファイル '{self.credentials_file}' が見つかりません。\n"
                        "Google Cloud Console から認証情報をダウンロードして配置してください。"
                    )
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, self.SCOPES)
                creds = flow.run_local_server(port=0)
            
            # トークンをファイルに保存
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)
            print("✅ 認証が完了しました。トークンを保存しました。")
        
        # Google Calendar API サービスを構築
        try:
            self.service = build('calendar', 'v3', credentials=creds)
            print("✅ Google Calendar API サービスを初期化しました。")
        except Exception as e:
            print(f"❌ Google Calendar API サービスの初期化に失敗しました: {e}")
            raise
    
    def get_events(self, calendar_id='primary', max_results=10, time_min=None, time_max=None):
        """
        指定した期間の予定を取得
        
        Args:
            calendar_id (str): カレンダーID（デフォルト: 'primary' = メインカレンダー）
            max_results (int): 取得する最大件数
            time_min (datetime): 取得開始時刻（デフォルト: 現在時刻）
            time_max (datetime): 取得終了時刻（デフォルト: 明日の同時刻）
        
        Returns:
            list: 予定のリスト
        """
        if not self.service:
            raise RuntimeError("Google Calendar API サービスが初期化されていません。")
        
        # デフォルトの時刻設定
        if time_min is None:
            time_min = datetime.utcnow()
        if time_max is None:
            time_max = time_min + timedelta(days=1)
        
        # ISO 8601 形式に変換
        time_min_iso = time_min.isoformat() + 'Z'
        time_max_iso = time_max.isoformat() + 'Z'
        
        try:
            print(f"📅 予定を取得中... (期間: {time_min.strftime('%Y-%m-%d %H:%M')} ～ {time_max.strftime('%Y-%m-%d %H:%M')})")
            
            events_result = self.service.events().list(
                calendarId=calendar_id,
                timeMin=time_min_iso,
                timeMax=time_max_iso,
                maxResults=max_results,
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            print(f"✅ {len(events)} 件の予定を取得しました。")
            return events
            
        except HttpError as error:
            print(f"❌ Google Calendar API エラー: {error}")
            raise
    
    def get_today_events(self, calendar_id='primary'):
        """
        今日の予定を取得
        
        Args:
            calendar_id (str): カレンダーID
        
        Returns:
            list: 今日の予定のリスト
        """
        now = datetime.utcnow()
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = start_of_day + timedelta(days=1)
        
        return self.get_events(
            calendar_id=calendar_id,
            time_min=start_of_day,
            time_max=end_of_day
        )
    
    def format_event_for_slack(self, event):
        """
        予定をSlack投稿用にフォーマット
        
        Args:
            event (dict): Google Calendar の予定データ
        
        Returns:
            str: フォーマットされた予定情報
        """
        # 予定のタイトル
        title = event.get('summary', '予定なし')
        
        # 開始時刻
        start = event.get('start', {})
        if 'dateTime' in start:
            # 時刻指定の予定
            start_time = datetime.fromisoformat(start['dateTime'].replace('Z', '+00:00'))
            time_str = start_time.strftime('%H:%M')
        elif 'date' in start:
            # 終日予定
            start_date = datetime.fromisoformat(start['date'])
            time_str = "終日"
        else:
            time_str = "時刻未定"
        
        # 説明（あれば）
        description = event.get('description', '')
        desc_str = f"\n📝 {description}" if description else ""
        
        # 場所（あれば）
        location = event.get('location', '')
        location_str = f"\n📍 {location}" if location else ""
        
        # フォーマット
        formatted = f"🕘 {time_str} - {title}"
        if location_str:
            formatted += location_str
        if desc_str:
            formatted += desc_str
        
        return formatted
    
    def get_formatted_events_for_slack(self, events):
        """
        複数の予定をSlack投稿用にフォーマット
        
        Args:
            events (list): 予定のリスト
        
        Returns:
            str: フォーマットされた予定情報
        """
        if not events:
            return "📅 今日の予定はありません。"
        
        formatted_events = []
        for event in events:
            formatted_events.append(self.format_event_for_slack(event))
        
        return "\n".join(formatted_events)
