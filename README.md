# about-long-hold-stock

SBI・NISA で**長期保有**する量子・宇宙テーマ銘柄のニュースを、定期的（週1目安）に
Discord 専用チャンネルへ通知する軽量ツール。

- 24時間稼働のターミナルで Claude Code で開き、cron で定期的に Web 調査 → 要約 → Discord 投稿。
- スイング売買bot（auto-investor）とは独立。**実トレードはしない／投資助言ではない**。

運用・セットアップの詳細は [`CLAUDE.md`](./CLAUDE.md) を参照。

## クイックスタート
```bash
cp .env.example .env   # DISCORD_WEBHOOK_URL を記入
pip install -r requirements.txt
echo "接続テスト" | python scripts/post_digest.py --title "セットアップ確認"
```
