"""
簡単カレンダーボット
初心者向けのシンプルなカレンダー予定自動投稿ボット
"""

import os
import sys
from google_calendar_slack_scheduler import CalendarScheduler


def main():
    """
    簡単カレンダーボットのメイン実行関数
    """
    print("🤖 簡単カレンダーボットを開始します")
    print("=" * 50)
    
    # 設定値の確認
    slack_channel = input("📝 投稿先のSlackチャンネルを入力してください（例: #general）: ").strip()
    
    if not slack_channel:
        print("❌ チャンネルが指定されていません。")
        return 1
    
    # 環境変数の確認
    slack_token = os.getenv('SLACK_BOT_TOKEN')
    if not slack_token:
        print("❌ 環境変数 SLACK_BOT_TOKEN が設定されていません。")
        print("以下のコマンドで設定してください:")
        print("export SLACK_BOT_TOKEN='xoxb-your-bot-token-here'")
        return 1
    
    # Google Calendar認証ファイルの確認
    credentials_file = 'credentials.json'
    if not os.path.exists(credentials_file):
        print(f"❌ Google Calendar認証ファイル '{credentials_file}' が見つかりません。")
        print("Google Cloud Console から認証情報をダウンロードして配置してください。")
        return 1
    
    try:
        print("🔄 スケジューラーを初期化しています...")
        
        # スケジューラーを初期化
        scheduler = CalendarScheduler(
            slack_channel=slack_channel,
            slack_token=slack_token,
            calendar_credentials=credentials_file
        )
        
        print("✅ スケジューラーの初期化が完了しました。")
        
        # テスト投稿の実行確認
        test_choice = input("🧪 テスト投稿を実行しますか？ (y/n): ").strip().lower()
        if test_choice == 'y':
            print("🔄 テスト投稿を実行しています...")
            scheduler.test_post()
            print("✅ テスト投稿が完了しました。")
        
        # スケジュール実行の確認
        run_choice = input("🚀 毎朝9時の自動投稿を開始しますか？ (y/n): ").strip().lower()
        if run_choice == 'y':
            print("⏰ 毎朝9時にカレンダー予定を自動投稿します。")
            print("📝 ログファイル: calendar_scheduler.log")
            print("⏹️ 停止するには Ctrl+C を押してください。")
            print("=" * 50)
            
            # スケジュールを設定して実行
            scheduler.schedule_daily_post("09:00")
            scheduler.run_scheduler()
        else:
            print("👋 スケジューラーを終了します。")
    
    except KeyboardInterrupt:
        print("\n⏹️ ユーザーによって停止されました。")
        return 0
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
