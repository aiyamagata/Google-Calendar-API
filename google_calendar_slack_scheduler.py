"""
カレンダー予定の自動投稿スケジューラー
毎朝9時にGoogle Calendarの予定をSlackに投稿する機能
"""

import os
import schedule
import time
import logging
from datetime import datetime
from google_calendar_client import GoogleCalendarClient
from slack_client import SlackClient


class CalendarScheduler:
    """カレンダー予定の自動投稿スケジューラークラス"""
    
    def __init__(self, slack_channel, slack_token=None, calendar_credentials=None, calendar_token=None):
        """
        CalendarScheduler を初期化
        
        Args:
            slack_channel (str): 投稿先のSlackチャンネルID
            slack_token (str): Slack Bot Token（環境変数からも取得可能）
            calendar_credentials (str): Google Calendar認証情報ファイルのパス
            calendar_token (str): Google Calendarトークンファイルのパス
        """
        self.slack_channel = slack_channel
        self.slack_token = slack_token or os.getenv('SLACK_BOT_TOKEN')
        self.calendar_credentials = calendar_credentials
        self.calendar_token = calendar_token
        
        # クライアントの初期化
        self.slack_client = None
        self.calendar_client = None
        
        # ログ設定
        self._setup_logging()
        
        # クライアントの初期化
        self._initialize_clients()
    
    def _setup_logging(self):
        """ログ設定を初期化"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('calendar_scheduler.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def _initialize_clients(self):
        """SlackとGoogle Calendarクライアントを初期化"""
        try:
            # Slackクライアントの初期化
            if not self.slack_token:
                raise ValueError(
                    "Slack Bot Token が設定されていません。\n"
                    "引数で指定するか、環境変数 SLACK_BOT_TOKEN を設定してください。"
                )
            
            self.slack_client = SlackClient(self.slack_token)
            self.logger.info("✅ Slackクライアントを初期化しました。")
            
            # Google Calendarクライアントの初期化
            self.calendar_client = GoogleCalendarClient(
                credentials_file=self.calendar_credentials,
                token_file=self.calendar_token
            )
            self.logger.info("✅ Google Calendarクライアントを初期化しました。")
            
        except Exception as e:
            self.logger.error(f"❌ クライアントの初期化に失敗しました: {e}")
            raise
    
    def send_daily_schedule(self):
        """
        今日の予定をSlackに投稿するメイン処理
        """
        try:
            self.logger.info("🔄 今日の予定を取得してSlackに投稿します...")
            
            # 今日の予定を取得
            today_events = self.calendar_client.get_today_events()
            
            # Slack投稿用にフォーマット
            formatted_events = self.calendar_client.get_formatted_events_for_slack(today_events)
            
            # Slackに投稿
            today = datetime.now().strftime('%Y年%m月%d日')
            message = f"📅 *{today} の予定*\n\n{formatted_events}"
            
            # リッチメッセージとして投稿
            blocks = [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": f"📅 {today} の予定"
                    }
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": formatted_events
                    }
                }
            ]
            
            response = self.slack_client.send_rich_message(
                channel_id=self.slack_channel,
                blocks=blocks,
                text=message
            )
            
            if response and response.get("ok"):
                self.logger.info("✅ 今日の予定をSlackに正常に投稿しました。")
            else:
                self.logger.error(f"❌ Slack投稿に失敗しました: {response}")
                
        except Exception as e:
            error_message = f"❌ 予定の投稿処理でエラーが発生しました: {e}"
            self.logger.error(error_message)
            
            # エラーをSlackにも投稿
            try:
                self.slack_client.send_message(
                    self.slack_channel,
                    f"🚨 カレンダー予定の自動投稿でエラーが発生しました。\n{error_message}"
                )
            except Exception as slack_error:
                self.logger.error(f"❌ エラーメッセージのSlack投稿にも失敗しました: {slack_error}")
    
    def schedule_daily_post(self, post_time="09:00"):
        """
        毎日の投稿をスケジュール
        
        Args:
            post_time (str): 投稿時刻（HH:MM形式、デフォルト: 09:00）
        """
        schedule.every().day.at(post_time).do(self.send_daily_schedule)
        self.logger.info(f"⏰ 毎日 {post_time} にカレンダー予定を自動投稿するようにスケジュールしました。")
    
    def test_post(self):
        """
        テスト投稿を実行（手動テスト用）
        """
        self.logger.info("🧪 テスト投稿を実行します...")
        self.send_daily_schedule()
    
    def run_scheduler(self):
        """
        スケジューラーを実行（メインループ）
        """
        self.logger.info("🚀 カレンダー予定自動投稿スケジューラーを開始しました。")
        self.logger.info("📝 ログファイル: calendar_scheduler.log")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # 1分ごとにチェック
        except KeyboardInterrupt:
            self.logger.info("⏹️ スケジューラーを停止しました。")
        except Exception as e:
            self.logger.error(f"❌ スケジューラーの実行中にエラーが発生しました: {e}")
            raise


def main():
    """
    メイン実行関数（コマンドライン実行用）
    """
    import argparse
    
    parser = argparse.ArgumentParser(description='カレンダー予定の自動投稿スケジューラー')
    parser.add_argument('--channel', required=True, help='投稿先のSlackチャンネルID（例: #general）')
    parser.add_argument('--time', default='09:00', help='投稿時刻（HH:MM形式、デフォルト: 09:00）')
    parser.add_argument('--test', action='store_true', help='テスト投稿を実行')
    parser.add_argument('--slack-token', help='Slack Bot Token（環境変数SLACK_BOT_TOKENからも取得可能）')
    parser.add_argument('--calendar-credentials', help='Google Calendar認証情報ファイルのパス')
    parser.add_argument('--calendar-token', help='Google Calendarトークンファイルのパス')
    
    args = parser.parse_args()
    
    try:
        # スケジューラーを初期化
        scheduler = CalendarScheduler(
            slack_channel=args.channel,
            slack_token=args.slack_token,
            calendar_credentials=args.calendar_credentials,
            calendar_token=args.calendar_token
        )
        
        if args.test:
            # テスト投稿を実行
            scheduler.test_post()
        else:
            # スケジュールを設定して実行
            scheduler.schedule_daily_post(args.time)
            scheduler.run_scheduler()
            
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
