"""
Bot Tokenなしでのテストスクリプト
実際のBot Tokenを設定する前の確認用
"""

import os
from slack_client import SlackClient


def test_without_token():
    """Bot Tokenなしでのテスト"""
    
    print("🔍 Bot Token設定を確認中...")
    print("-" * 50)
    
    # 環境変数から取得
    token_from_env = os.getenv('SLACK_BOT_TOKEN')
    
    if token_from_env:
        print(f"✅ 環境変数からトークンを取得: {token_from_env[:20]}...")
        
        # トークンの形式をチェック
        if token_from_env.startswith('xoxb-'):
            print("✅ トークンの形式が正しいです")
            
            # 実際のトークンかどうかチェック
            if token_from_env == "xoxb-your-actual-bot-token-here":
                print("⚠️  まだプレースホルダーのトークンが設定されています")
                print("実際のBot Tokenを設定してください")
                print("\n設定方法:")
                print("export SLACK_BOT_TOKEN='xoxb-実際のトークン'")
                return False
            else:
                print("✅ 実際のBot Tokenが設定されています")
                
                # 実際にSlack APIをテスト
                try:
                    slack = SlackClient(token_from_env)
                    print("✅ SlackClientの初期化に成功")
                    
                    # 簡単なAPI呼び出しをテスト
                    channels = slack.list_channels()
                    print(f"✅ API接続成功: {len(channels)}個のチャンネルを取得")
                    return True
                    
                except Exception as e:
                    print(f"❌ API接続エラー: {e}")
                    return False
        else:
            print("❌ トークンの形式が間違っています（xoxb-で始まる必要があります）")
            return False
    else:
        print("❌ 環境変数 SLACK_BOT_TOKEN が設定されていません")
        print("\n設定方法:")
        print("export SLACK_BOT_TOKEN='xoxb-your-bot-token-here'")
        return False
    
    print("-" * 50)


if __name__ == "__main__":
    success = test_without_token()
    
    if not success:
        print("\n📋 次のステップ:")
        print("1. Slack App管理画面でBot Tokenを取得")
        print("2. 環境変数を設定: export SLACK_BOT_TOKEN='実際のトークン'")
        print("3. 再度テストを実行")
