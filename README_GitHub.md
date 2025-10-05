# 📅 Google Calendar × Slack 自動投稿ボット

このプロジェクトは、Google Calendar APIとSlack APIを連携して、毎朝9時にカレンダーの予定を自動投稿するボットです。

## 🎯 機能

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

## 🚀 クイックスタート

### 1. リポジトリのクローン
```bash
git clone https://github.com/aiyamagata/Google-Calendar-API.git
cd Google-Calendar-API
```

### 2. 依存関係のインストール
```bash
pip install -r requirements.txt
```

### 3. 環境変数の設定
```bash
# .envファイルを作成
cp .env.example .env

# .envファイルを編集してSlack Bot Tokenを設定
SLACK_BOT_TOKEN=xoxb-your-bot-token-here
```

### 4. Google Calendar認証情報の配置
- Google Cloud Consoleから`credentials.json`をダウンロード
- プロジェクトルートに配置

### 5. 実行
```bash
# 初心者向け（推奨）
python simple_calendar_bot.py

# コマンドライン実行
python google_calendar_slack_scheduler.py --channel "#general" --test
```

## 📋 必要な準備

### Slack App の作成

1. [Slack API](https://api.slack.com/apps) にアクセス
2. 「Create New App」→「From scratch」を選択
3. アプリ名とワークスペースを選択
4. 「OAuth & Permissions」で権限を追加：
   - `chat:write`
   - `channels:read`
5. 「Install to Workspace」でBot Tokenを取得

### Google Calendar API の設定

1. [Google Cloud Console](https://console.cloud.google.com/) でプロジェクト作成
2. Google Calendar API を有効化
3. OAuth 2.0認証情報を作成
4. JSONファイルをダウンロードして`credentials.json`にリネーム

詳細なセットアップ方法は [カレンダー連携_セットアップガイド.md](カレンダー連携_セットアップガイド.md) を参照してください。

## 📁 ファイル構成

```
SlackAPI/
├── google_calendar_client.py           # Google Calendar API クライアント
├── google_calendar_slack_scheduler.py  # カレンダー予定自動投稿スケジューラー
├── simple_calendar_bot.py              # 初心者向け簡単実行スクリプト
├── slack_client.py                     # Slack API クライアント
├── test_calendar_integration.py        # 統合テストスクリプト
├── requirements.txt                    # 依存関係
├── .env.example                       # 環境変数例
├── カレンダー連携_セットアップガイド.md    # 詳細セットアップガイド
└── README.md                          # このファイル
```

## 🔧 使用方法

### テスト投稿
```bash
python google_calendar_slack_scheduler.py --channel "#general" --test
```

### 毎朝9時に自動投稿
```bash
python google_calendar_slack_scheduler.py --channel "#general" --time "09:00"
```

### プログラムから実行
```python
from google_calendar_slack_scheduler import CalendarScheduler

scheduler = CalendarScheduler(
    slack_channel="#general",
    slack_token="xoxb-your-bot-token-here"
)

# テスト投稿
scheduler.test_post()

# 自動投稿開始
scheduler.schedule_daily_post("09:00")
scheduler.run_scheduler()
```

## 📝 投稿されるメッセージ例

```
📅 2024年01月15日 の予定

🕘 09:30 - チームミーティング
📍 会議室A
📝 週次進捗確認

🕘 14:00 - プロジェクトレビュー
📝 新機能の実装状況確認
```

## 🔐 セキュリティ

- 機密情報（APIキー、トークン）は環境変数で管理
- `.gitignore`で機密ファイルを除外
- 認証情報ファイルは手動で配置

## 🐛 トラブルシューティング

### よくあるエラー

1. **`credentials.json`が見つからない**
   - Google Cloud Consoleから認証情報をダウンロードして配置

2. **Slack Bot Tokenが無効**
   - Slack Appの設定でBot Tokenを確認

3. **Botがチャンネルに招待されていない**
   - チャンネルで`/invite @your-bot-name`を実行

4. **「このアプリは確認されていません」**
   - 警告画面で「詳細」→「安全ではありません」をクリック

## 📚 技術スタック

- **Python 3.7+**
- **Google Calendar API**
- **Slack API**
- **OAuth 2.0認証**
- **スケジューラー機能**

## 🤝 貢献

プルリクエストやイシューの報告を歓迎します！

## 📄 ライセンス

MIT License

## 👨‍💻 作者

[yamagataai](https://github.com/aiyamagata)

---

## 📖 関連ドキュメント

- [カレンダー連携_セットアップガイド.md](カレンダー連携_セットアップガイド.md) - 詳細なセットアップ手順
- [Slack API Documentation](https://api.slack.com/)
- [Google Calendar API Documentation](https://developers.google.com/calendar)
