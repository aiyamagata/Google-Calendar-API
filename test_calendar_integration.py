"""
カレンダー連携機能のテストスクリプト
実際のAPIを呼び出さずに、機能の動作確認を行う
"""

import os
import sys
from datetime import datetime, timedelta
from unittest.mock import Mock, patch


def test_google_calendar_client():
    """Google Calendar クライアントのテスト"""
    print("🧪 Google Calendar クライアントのテストを開始...")
    
    try:
        from google_calendar_client import GoogleCalendarClient
        
        # モックデータでテスト
        mock_events = [
            {
                'summary': 'テストミーティング',
                'start': {'dateTime': '2024-01-15T09:30:00+09:00'},
                'description': 'テスト用のミーティングです',
                'location': '会議室A'
            },
            {
                'summary': 'プロジェクトレビュー',
                'start': {'dateTime': '2024-01-15T14:00:00+09:00'},
                'description': '週次プロジェクトレビュー',
                'location': ''
            }
        ]
        
        # クライアントのインスタンス化（認証はスキップ）
        with patch('google_calendar_client.GoogleCalendarClient._authenticate'):
            client = GoogleCalendarClient()
            client.service = Mock()
            client.service.events.return_value.list.return_value.execute.return_value = {'items': mock_events}
            
            # 予定のフォーマットテスト
            formatted = client.format_event_for_slack(mock_events[0])
            print(f"✅ 単一予定のフォーマット: {formatted}")
            
            # 複数予定のフォーマットテスト
            formatted_all = client.get_formatted_events_for_slack(mock_events)
            print(f"✅ 複数予定のフォーマット:\n{formatted_all}")
            
        print("✅ Google Calendar クライアントのテストが完了しました。")
        return True
        
    except Exception as e:
        print(f"❌ Google Calendar クライアントのテストでエラー: {e}")
        return False


def test_slack_client():
    """Slack クライアントのテスト"""
    print("🧪 Slack クライアントのテストを開始...")
    
    try:
        from slack_client import SlackClient
        
        # モックトークンでテスト
        test_token = "xoxb-test-token"
        
        with patch('slack_client.WebClient'):
            client = SlackClient(test_token)
            print(f"✅ Slack クライアントの初期化: {client.bot_token == test_token}")
            
        print("✅ Slack クライアントのテストが完了しました。")
        return True
        
    except Exception as e:
        print(f"❌ Slack クライアントのテストでエラー: {e}")
        return False


def test_calendar_scheduler():
    """カレンダースケジューラーのテスト"""
    print("🧪 カレンダースケジューラーのテストを開始...")
    
    try:
        from calendar_scheduler import CalendarScheduler
        
        # モックデータでテスト
        with patch('calendar_scheduler.SlackClient'), \
             patch('calendar_scheduler.GoogleCalendarClient'):
            
            scheduler = CalendarScheduler(
                slack_channel="#test",
                slack_token="xoxb-test-token"
            )
            
            print("✅ カレンダースケジューラーの初期化が完了しました。")
            
        print("✅ カレンダースケジューラーのテストが完了しました。")
        return True
        
    except Exception as e:
        print(f"❌ カレンダースケジューラーのテストでエラー: {e}")
        return False


def test_dependencies():
    """必要なライブラリのインポートテスト"""
    print("🧪 依存関係のテストを開始...")
    
    required_modules = [
        'slack_sdk',
        'google.auth.transport.requests',
        'google.oauth2.credentials',
        'google_auth_oauthlib.flow',
        'googleapiclient.discovery',
        'schedule'
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module} - OK")
        except ImportError as e:
            print(f"❌ {module} - インポートエラー: {e}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n❌ 以下のモジュールが不足しています: {failed_imports}")
        print("以下のコマンドでインストールしてください:")
        print("pip install -r requirements.txt")
        return False
    else:
        print("✅ すべての依存関係が正常にインストールされています。")
        return True


def main():
    """メインテスト関数"""
    print("🚀 カレンダー連携機能のテストを開始します")
    print("=" * 60)
    
    test_results = []
    
    # 依存関係のテスト
    test_results.append(test_dependencies())
    
    # 各コンポーネントのテスト
    test_results.append(test_google_calendar_client())
    test_results.append(test_slack_client())
    test_results.append(test_calendar_scheduler())
    
    print("\n" + "=" * 60)
    print("📊 テスト結果サマリー")
    print("=" * 60)
    
    passed = sum(test_results)
    total = len(test_results)
    
    print(f"✅ 成功: {passed}/{total}")
    print(f"❌ 失敗: {total - passed}/{total}")
    
    if passed == total:
        print("\n🎉 すべてのテストが成功しました！")
        print("実際のAPIを使用する準備ができています。")
        print("\n次のステップ:")
        print("1. Google Cloud Console で認証情報をダウンロード")
        print("2. credentials.json をプロジェクトフォルダに配置")
        print("3. Slack Bot Token を環境変数に設定")
        print("4. python simple_calendar_bot.py を実行")
        return 0
    else:
        print("\n⚠️ 一部のテストが失敗しました。")
        print("エラーメッセージを確認して問題を解決してください。")
        return 1


if __name__ == "__main__":
    exit(main())
