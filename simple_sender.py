"""
シンプルなSlackメッセージ送信スクリプト
環境変数を使用してセキュアに設定
"""

import os
from slack_client import SlackClient


def main():
    """メイン実行関数"""
    
    # 設定値（環境変数または実際の値に置き換えてください）
    BOT_TOKEN = os.getenv('SLACK_BOT_TOKEN') or "xoxb-your-bot-token-here"  # Bot User OAuth Token
    CHANNEL_ID = "#general"  # または "C1234567890" のようなチャンネルID
    MESSAGE = "こんにちは！Slack API からのテストメッセージです。"
    
    print("🚀 Slack メッセージ送信を開始します...")
    print(f"チャンネル: {CHANNEL_ID}")
    print(f"メッセージ: {MESSAGE}")
    print("-" * 50)
    
    try:
        # SlackClient を初期化
        slack = SlackClient(BOT_TOKEN)
        
        # メッセージを送信
        response = slack.send_message(CHANNEL_ID, MESSAGE)
        
        if response and response.get("ok"):
            print("✅ メッセージ送信が完了しました！")
        else:
            print(f"❌ メッセージ送信に失敗しました: {response}")
            
    except Exception as e:
        print(f"❌ エラーが発生しました: {e}")


if __name__ == "__main__":
    main()