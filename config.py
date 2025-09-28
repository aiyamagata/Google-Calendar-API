"""
Slack API 設定ファイル
環境変数や設定値を管理
"""

import os
from dotenv import load_dotenv

# .envファイルを読み込み
load_dotenv()


class SlackConfig:
    """Slack API 設定クラス"""
    
    # Bot User OAuth Token
    BOT_TOKEN = os.getenv('SLACK_BOT_TOKEN')
    
    # デフォルトチャンネル設定
    DEFAULT_CHANNEL = os.getenv('SLACK_DEFAULT_CHANNEL', '#general')
    
    # アプリケーション設定
    APP_NAME = os.getenv('SLACK_APP_NAME', 'Slack Bot')
    
    # デバッグモード
    DEBUG = os.getenv('SLACK_DEBUG', 'False').lower() == 'true'
    
    @classmethod
    def validate_config(cls):
        """設定の検証"""
        if not cls.BOT_TOKEN:
            raise ValueError(
                "SLACK_BOT_TOKEN 環境変数が設定されていません。\n"
                ".envファイルまたは環境変数で設定してください。"
            )
        
        if not cls.BOT_TOKEN.startswith('xoxb-'):
            raise ValueError(
                "SLACK_BOT_TOKEN は Bot User OAuth Token (xoxb-で始まる) である必要があります。"
            )
        
        return True
    
    @classmethod
    def get_config_info(cls):
        """設定情報を取得"""
        return {
            'bot_token_set': bool(cls.BOT_TOKEN),
            'default_channel': cls.DEFAULT_CHANNEL,
            'app_name': cls.APP_NAME,
            'debug_mode': cls.DEBUG
        }


# 設定の検証（インポート時に実行）
try:
    SlackConfig.validate_config()
    print("✅ Slack設定が正常に読み込まれました")
except ValueError as e:
    print(f"⚠️  Slack設定エラー: {e}")
    print("設定を確認してください。")
