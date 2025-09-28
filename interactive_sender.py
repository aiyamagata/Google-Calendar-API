"""
対話的にメッセージを送信するスクリプト
"""

import os
from slack_client import SlackClient


def interactive_send():
    """対話的にメッセージを送信"""
    
    # Bot Token（環境変数から取得するか、実際の値に置き換えてください）
    BOT_TOKEN = os.getenv('SLACK_BOT_TOKEN', 'xoxb-your-bot-token-here')
    
    # SlackClientを初期化
    slack = SlackClient(BOT_TOKEN)
    
    print("🤖 Slack メッセージ送信ツール")
    print("=" * 40)
    
    # チャンネル選択
    print("送信先チャンネル:")
    print("1. #all-学習用")
    print("2. カスタムチャンネル")
    
    choice = input("選択してください (1 または 2): ").strip()
    
    if choice == "1":
        channel = "#all-学習用"
    elif choice == "2":
        channel = input("チャンネル名を入力してください (例: #general): ").strip()
    else:
        print("❌ 無効な選択です")
        return
    
    # メッセージ入力
    print(f"\n📝 {channel} に送信するメッセージを入力してください:")
    message = input("メッセージ: ").strip()
    
    if not message:
        print("❌ メッセージが空です")
        return
    
    # 確認
    print(f"\n📋 送信内容:")
    print(f"チャンネル: {channel}")
    print(f"メッセージ: {message}")
    
    confirm = input("\n送信しますか？ (y/n): ").strip().lower()
    
    if confirm == 'y' or confirm == 'yes':
        print("\n📤 メッセージを送信中...")
        
        try:
            response = slack.send_message(channel, message)
            
            if response and response.get("ok"):
                print("✅ メッセージ送信に成功しました！")
                print("Slackで確認してみてください。")
            else:
                print("❌ メッセージ送信に失敗しました")
                
        except Exception as e:
            print(f"❌ エラーが発生しました: {e}")
    else:
        print("❌ 送信をキャンセルしました")


if __name__ == "__main__":
    interactive_send()
