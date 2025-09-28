"""
Bot Token設定の確認スクリプト
"""

import os
from slack_client import SlackClient


def test_token_setup():
    """Bot Tokenの設定をテスト"""
    
    print("🔍 Bot Token設定を確認中...")
    print("-" * 50)
    
    # 環境変数から取得
    token_from_env = os.getenv('SLACK_BOT_TOKEN')
    
    if token_from_env:
        print(f"✅ 環境変数からトークンを取得: {token_from_env[:20]}...")
        
        # トークンの形式をチェック
        if token_from_env.startswith('xoxb-'):
            print("✅ トークンの形式が正しいです")
            
            # 実際にSlack APIをテスト
            try:
                slack = SlackClient(token_from_env)
                print("✅ SlackClientの初期化に成功")
                
                # 簡単なAPI呼び出しをテスト
                channels = slack.list_channels()
                print(f"✅ API接続成功: {len(channels)}個のチャンネルを取得")
                
            except Exception as e:
                print(f"❌ API接続エラー: {e}")
                
        else:
            print("❌ トークンの形式が間違っています（xoxb-で始まる必要があります）")
    else:
        print("❌ 環境変数 SLACK_BOT_TOKEN が設定されていません")
        print("\n設定方法:")
        print("export SLACK_BOT_TOKEN='xoxb-your-bot-token-here'")
    
    print("-" * 50)


if __name__ == "__main__":
    test_token_setup()
