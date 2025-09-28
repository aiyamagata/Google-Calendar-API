"""
自分のメッセージを送信するスクリプト
"""

import os
from slack_client import SlackClient


def send_my_message():
    """自分のメッセージを送信"""
    
    # Bot Token（環境変数から取得するか、実際の値に置き換えてください）
    BOT_TOKEN = os.getenv('SLACK_BOT_TOKEN', 'xoxb-your-bot-token-here')
    
    # SlackClientを初期化
    slack = SlackClient(BOT_TOKEN)
    
    # 送信先チャンネル
    channel = "#all-学習用"
    
    # 送信するメッセージ（ここを変更してください）
    message = "少し内容を変えて送信してみました！どうかな？"
    
    print(f"📤 {channel} にメッセージを送信中...")
    print(f"メッセージ: {message}")
    print("-" * 50)
    
    # メッセージを送信
    response = slack.send_message(channel, message)
    
    if response and response.get("ok"):
        print("✅ メッセージ送信に成功しました！")
        print("Slackで確認してみてください。")
    else:
        print("❌ メッセージ送信に失敗しました")


if __name__ == "__main__":
    send_my_message()
