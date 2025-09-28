# セキュリティガイド

## 重要な注意事項

⚠️ **このリポジトリには機密情報を含まないように注意してください**

### 絶対にコミットしてはいけないもの

- Bot User OAuth Token (`xoxb-`で始まるトークン)
- 環境変数ファイル (`.env`)
- 認証情報を含むファイル
- 実際のワークスペース固有の情報

### 安全な使用方法

1. **環境変数を使用**
   ```bash
   export SLACK_BOT_TOKEN="xoxb-your-actual-token"
   ```

2. **.envファイルを使用** (コミットしない)
   ```
   SLACK_BOT_TOKEN=xoxb-your-actual-token
   ```

3. **設定ファイルで管理**
   ```python
   BOT_TOKEN = os.getenv('SLACK_BOT_TOKEN', 'xoxb-your-bot-token-here')
   ```

### ファイルの説明

- `slack_client.py` - メインのSlackClientクラス
- `simple_sender.py` - 基本的なメッセージ送信
- `my_message.py` - カスタムメッセージ送信
- `interactive_sender.py` - 対話的メッセージ送信
- `example_usage.py` - 使用例とサンプルコード
- `config.py` - 設定管理
- `requirements.txt` - 依存関係

### セットアップ手順

1. リポジトリをクローン
2. 依存関係をインストール: `pip install -r requirements.txt`
3. Bot Tokenを環境変数で設定
4. スクリプトを実行

### トラブルシューティング

Bot Tokenが設定されていない場合は、適切なエラーメッセージが表示されます。
実際のBot Tokenを設定してから実行してください。
