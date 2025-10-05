# Slack API メッセージ送信スクリプト

このプロジェクトは、PythonでSlack APIを使用して指定したチャンネルにメッセージを投稿するスクリプトです。

## 機能

### 基本機能
- 指定したチャンネルにメッセージを投稿
- Bot User OAuth Token を使用した認証
- リッチメッセージ（Block Kit）の送信
- スレッド返信機能
- チャンネル情報の取得
- チャンネル一覧の取得

### 🆕 カレンダー連携機能（発展課題）
- **Google Calendar API との連携**
- **毎朝9時にカレンダーの予定を自動投稿**
- **今日の予定を美しくフォーマットして表示**
- **スケジューラー機能**
- **エラーハンドリングとログ機能**

## 必要な準備

### 1. Slack App の作成

1. [Slack API](https://api.slack.com/apps) にアクセス
2. 「Create New App」をクリック
3. 「From scratch」を選択
4. App Name と Workspace を選択して作成

### 2. Bot Token の取得

1. 作成したAppの「OAuth & Permissions」ページに移動
2. 「Scopes」セクションで以下の権限を追加：
   - `chat:write` - メッセージの送信
   - `channels:read` - チャンネル情報の読み取り
   - `groups:read` - プライベートチャンネルの読み取り
3. 「Install to Workspace」をクリック
4. 「Bot User OAuth Token」をコピー（`xoxb-` で始まるトークン）

### 3. チャンネルへのBot招待

1. 投稿先のチャンネルに移動
2. `/invite @your-bot-name` でBotを招待

## インストール

```bash
# 依存関係をインストール
pip install -r requirements.txt
```

## 使用方法

### 基本的な使用方法

```python
from slack_client import SlackClient

# Bot Token を設定
bot_token = "xoxb-your-bot-token-here"

# SlackClient を初期化
slack = SlackClient(bot_token)

# メッセージを送信
channel_id = "#general"  # または "C1234567890"
message = "こんにちは！テストメッセージです。"

response = slack.send_message(channel_id, message)
```

### 環境変数を使用する場合

```bash
# 環境変数を設定
export SLACK_BOT_TOKEN="xoxb-your-bot-token-here"
```

```python
import os
from slack_client import SlackClient

# 環境変数からBot Tokenを取得
slack = SlackClient()  # 自動的に環境変数から取得

# メッセージを送信
slack.send_message("#general", "環境変数から取得したトークンで送信")
```

### リッチメッセージの送信

```python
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
            "text": "*重要なお知らせがあります*"
        }
    }
]

slack.send_rich_message("#general", blocks=blocks)
```

### スレッド返信

```python
# 最初のメッセージを送信
response = slack.send_message("#general", "新しいトピックです")

# スレッド返信
if response and response.get("ok"):
    thread_ts = response["ts"]
    slack.send_message("#general", "スレッド返信です", thread_ts=thread_ts)
```

## ファイル構成

```
SlackAPI/
├── slack_client.py              # メインのSlackClientクラス
├── google_calendar_client.py    # Google Calendar API クライアント
├── calendar_scheduler.py        # カレンダー予定自動投稿スケジューラー
├── simple_calendar_bot.py       # 初心者向け簡単実行スクリプト
├── simple_sender.py             # シンプルな送信スクリプト
├── example_usage.py             # 使用例とサンプルコード
├── requirements.txt             # 依存関係
├── カレンダー連携_セットアップガイド.md  # カレンダー連携の詳細ガイド
└── README.md                   # このファイル
```

## 実行例

### シンプルな送信スクリプトの実行

```bash
python simple_sender.py
```

### 使用例の実行

```bash
python example_usage.py
```

### 🆕 カレンダー連携ボットの実行

#### 初心者向け（推奨）
```bash
python simple_calendar_bot.py
```

#### コマンドライン実行
```bash
# テスト投稿
python calendar_scheduler.py --channel "#general" --test

# 毎朝9時に自動投稿開始
python calendar_scheduler.py --channel "#general" --time "09:00"
```

詳細なセットアップ方法は [カレンダー連携_セットアップガイド.md](カレンダー連携_セットアップガイド.md) を参照してください。

## チャンネルIDの取得方法

### 方法1: SlackのWebインターフェースから

1. チャンネルを開く
2. チャンネル名をクリック
3. 「About」タブを開く
4. チャンネルIDをコピー（`C` で始まるID）

### 方法2: プログラムで取得

```python
from slack_client import SlackClient

slack = SlackClient("your-bot-token")
channels = slack.list_channels()

for channel in channels:
    print(f"#{channel['name']}: {channel['id']}")
```

## エラーハンドリング

スクリプトには以下のエラーハンドリングが含まれています：

- Bot Token の検証
- チャンネルアクセス権限の確認
- Slack API エラーの適切な処理
- ネットワークエラーの処理

## 注意事項

1. **Bot Token の管理**: Bot Tokenは機密情報です。環境変数や設定ファイルで管理し、バージョン管理システムにコミットしないでください。

2. **権限の設定**: Botに必要な最小限の権限のみを付与してください。

3. **レート制限**: Slack APIにはレート制限があります。大量のメッセージを送信する場合は適切な間隔を空けてください。

4. **チャンネル招待**: Botをチャンネルに招待してからメッセージを送信してください。

## トラブルシューティング

### よくあるエラー

1. **`not_in_channel`**: Botがチャンネルに招待されていません
2. **`invalid_auth`**: Bot Tokenが無効です
3. **`channel_not_found`**: チャンネルIDが間違っています

### デバッグ方法

```python
# チャンネル情報を確認
channel_info = slack.get_channel_info("#your-channel")
print(channel_info)

# 利用可能なチャンネル一覧を確認
channels = slack.list_channels()
for channel in channels:
    print(f"#{channel['name']}: {channel['id']}")
```

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。
