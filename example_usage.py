"""
Slack API 使用例
様々なメッセージ送信パターンのサンプルコード
"""

import os
from slack_client import SlackClient


def example_basic_message():
    """基本的なメッセージ送信の例"""
    print("=== 基本的なメッセージ送信 ===")
    
    # Bot Token（環境変数から取得するか、直接指定）
    bot_token = os.getenv('SLACK_BOT_TOKEN', 'xoxb-your-bot-token-here')
    
    # SlackClient を初期化
    slack = SlackClient(bot_token)
    
    # メッセージを送信
    channel_id = "#general"  # または "C1234567890"
    message = "こんにちは！基本的なメッセージです。"
    
    response = slack.send_message(channel_id, message)
    return response


def example_rich_message():
    """リッチメッセージ（ブロック）の例"""
    print("=== リッチメッセージ送信 ===")
    
    bot_token = os.getenv('SLACK_BOT_TOKEN', 'xoxb-your-bot-token-here')
    slack = SlackClient(bot_token)
    
    # Block Kit を使用したリッチメッセージ
    blocks = [
        {
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": "📢 お知らせ"
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*重要なお知らせがあります*\n\n今日の会議は *午後3時* から開始予定です。"
            }
        },
        {
            "type": "divider"
        },
        {
            "type": "section",
            "fields": [
                {
                    "type": "mrkdwn",
                    "text": "*会議時間:*\n午後3:00-4:00"
                },
                {
                    "type": "mrkdwn",
                    "text": "*場所:*\n会議室A"
                }
            ]
        },
        {
            "type": "actions",
            "elements": [
                {
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": "参加する"
                    },
                    "style": "primary",
                    "action_id": "join_meeting"
                },
                {
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": "詳細を見る"
                    },
                    "action_id": "view_details"
                }
            ]
        }
    ]
    
    channel_id = "#general"
    fallback_text = "重要なお知らせがあります。今日の会議は午後3時から開始予定です。"
    
    response = slack.send_rich_message(
        channel_id=channel_id,
        blocks=blocks,
        text=fallback_text
    )
    return response


def example_thread_reply():
    """スレッド返信の例"""
    print("=== スレッド返信 ===")
    
    bot_token = os.getenv('SLACK_BOT_TOKEN', 'xoxb-your-bot-token-here')
    slack = SlackClient(bot_token)
    
    # 最初のメッセージを送信
    channel_id = "#general"
    main_message = "新しいプロジェクトについて議論しましょう！"
    
    main_response = slack.send_message(channel_id, main_message)
    
    if main_response and main_response.get("ok"):
        # スレッド返信を送信
        thread_ts = main_response["ts"]
        thread_message = "プロジェクトの詳細について質問があります。"
        
        thread_response = slack.send_message(
            channel_id=channel_id,
            message=thread_message,
            thread_ts=thread_ts
        )
        return thread_response
    
    return None


def example_channel_info():
    """チャンネル情報取得の例"""
    print("=== チャンネル情報取得 ===")
    
    bot_token = os.getenv('SLACK_BOT_TOKEN', 'xoxb-your-bot-token-here')
    slack = SlackClient(bot_token)
    
    # チャンネル情報を取得
    channel_id = "#general"
    channel_info = slack.get_channel_info(channel_id)
    
    print(f"チャンネル名: {channel_info.get('name')}")
    print(f"チャンネルID: {channel_info.get('id')}")
    print(f"メンバー数: {channel_info.get('num_members', 'N/A')}")
    print(f"説明: {channel_info.get('purpose', {}).get('value', 'N/A')}")
    
    return channel_info


def example_list_channels():
    """チャンネル一覧取得の例"""
    print("=== チャンネル一覧取得 ===")
    
    bot_token = os.getenv('SLACK_BOT_TOKEN', 'xoxb-your-bot-token-here')
    slack = SlackClient(bot_token)
    
    # チャンネル一覧を取得
    channels = slack.list_channels()
    
    print("利用可能なチャンネル:")
    for channel in channels[:10]:  # 最初の10個を表示
        print(f"- #{channel['name']} (ID: {channel['id']})")
    
    return channels


def main():
    """メイン実行関数"""
    print("🚀 Slack API 使用例を実行します...\n")
    
    try:
        # 各例を実行（実際のBot Tokenが設定されている場合のみ）
        bot_token = os.getenv('SLACK_BOT_TOKEN')
        
        if not bot_token or bot_token == 'xoxb-your-bot-token-here':
            print("⚠️  SLACK_BOT_TOKEN 環境変数が設定されていません。")
            print("実際のBot User OAuth Tokenを設定してから実行してください。")
            print("\n設定方法:")
            print("export SLACK_BOT_TOKEN='xoxb-your-actual-bot-token'")
            return
        
        # 基本的なメッセージ送信
        # example_basic_message()
        
        # リッチメッセージ送信
        # example_rich_message()
        
        # スレッド返信
        # example_thread_reply()
        
        # チャンネル情報取得
        example_channel_info()
        
        # チャンネル一覧取得
        example_list_channels()
        
        print("\n✅ すべての例が完了しました！")
        
    except Exception as e:
        print(f"❌ エラーが発生しました: {str(e)}")


if __name__ == "__main__":
    main()
