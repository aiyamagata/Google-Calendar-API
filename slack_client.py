"""
Slack API クライアント
指定したチャンネルにメッセージを投稿する機能を提供
"""

import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError


class SlackClient:
    """Slack API クライアントクラス"""
    
    def __init__(self, bot_token=None):
        """
        SlackClient を初期化
        
        Args:
            bot_token (str): Bot User OAuth Token
                           環境変数 SLACK_BOT_TOKEN からも取得可能
        """
        self.bot_token = bot_token or os.getenv('SLACK_BOT_TOKEN')
        
        if not self.bot_token:
            raise ValueError(
                "Bot User OAuth Token が設定されていません。\n"
                "引数で指定するか、環境変数 SLACK_BOT_TOKEN を設定してください。"
            )
        
        self.client = WebClient(token=self.bot_token)
    
    def send_message(self, channel_id, message, thread_ts=None):
        """
        指定したチャンネルにメッセージを投稿
        
        Args:
            channel_id (str): 投稿先チャンネルID（例: #general または C1234567890）
            message (str): 投稿するメッセージ本文
            thread_ts (str, optional): スレッドのタイムスタンプ（スレッド返信の場合）
        
        Returns:
            dict: 投稿結果のレスポンス
        
        Raises:
            SlackApiError: Slack API エラー
        """
        try:
            response = self.client.chat_postMessage(
                channel=channel_id,
                text=message,
                thread_ts=thread_ts
            )
            
            if response["ok"]:
                print(f"✅ メッセージを正常に投稿しました")
                print(f"チャンネル: {channel_id}")
                print(f"メッセージ: {message}")
                print(f"タイムスタンプ: {response['ts']}")
                return response
            else:
                print(f"❌ メッセージの投稿に失敗しました: {response['error']}")
                return response
                
        except SlackApiError as e:
            print(f"❌ Slack API エラー: {e.response['error']}")
            raise
    
    def send_rich_message(self, channel_id, blocks=None, attachments=None, text=None):
        """
        リッチなメッセージ（ブロックやアタッチメント）を投稿
        
        Args:
            channel_id (str): 投稿先チャンネルID
            blocks (list, optional): Slack Block Kit のブロック配列
            attachments (list, optional): アタッチメント配列
            text (str, optional): フォールバック用テキスト
        
        Returns:
            dict: 投稿結果のレスポンス
        """
        try:
            response = self.client.chat_postMessage(
                channel=channel_id,
                text=text,
                blocks=blocks,
                attachments=attachments
            )
            
            if response["ok"]:
                print(f"✅ リッチメッセージを正常に投稿しました")
                return response
            else:
                print(f"❌ リッチメッセージの投稿に失敗しました: {response['error']}")
                return response
                
        except SlackApiError as e:
            print(f"❌ Slack API エラー: {e.response['error']}")
            raise
    
    def get_channel_info(self, channel_id):
        """
        チャンネル情報を取得
        
        Args:
            channel_id (str): チャンネルID
        
        Returns:
            dict: チャンネル情報
        """
        try:
            response = self.client.conversations_info(channel=channel_id)
            return response["channel"]
        except SlackApiError as e:
            print(f"❌ チャンネル情報の取得に失敗しました: {e.response['error']}")
            raise
    
    def list_channels(self, types="public_channel,private_channel"):
        """
        ワークスペースのチャンネル一覧を取得
        
        Args:
            types (str): 取得するチャンネルタイプ
        
        Returns:
            list: チャンネル一覧
        """
        try:
            response = self.client.conversations_list(types=types)
            return response["channels"]
        except SlackApiError as e:
            print(f"❌ チャンネル一覧の取得に失敗しました: {e.response['error']}")
            raise
