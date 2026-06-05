# about-long-hold-stock — 長期保有ニュースダイジェスト

## 目的
SBIのNISAで**長期保有**する量子・宇宙系の銘柄について、決められた頻度（**週1目安**）で
ニュース・地合い・テーマの進展をWeb調査し、要約して**Discordの専用チャンネル**に通知する。

- スイング売買bot（`auto-investor`）とは**完全に独立**。
- **実トレードは一切しない。情報通知のみ**（投資助言ではない／最終判断は人間）。

## 仕組み（運用イメージ）
- このリポジトリを **24時間稼働のターミナルでClaude Codeで開く**（auto-investor とは別ターミナル）。
- Claudeが **cron（CronCreate）** でダイジェストタスクを定期発火させる（例: 毎週日曜20:07）。
- 各実行で:
  1. `holdings.md` の銘柄リストを読む。
  2. 各銘柄/テーマのニュース・適時開示・地合い・テーマ動向を **WebSearch** で手早く調べる。
  3. 銘柄ごとに **2〜4行で要約 ＋ 出典URL**。**長期目線**（短期の値動きより、事業・技術・テーマの進展）を重視。
  4. まとめ本文を一時ファイル（例 `digest.md`、gitignore対象）に書き、
     `python scripts/post_digest.py --title "週次ダイジェスト <日付>" --body-file digest.md` でDiscordへ投稿。
- 頻度は「**頻繁すぎず0でない**」＝週1目安。重大材料があればその都度（速報）でも可（色は `0xE67E22`）。

## セットアップ
1. `.env` に `DISCORD_WEBHOOK_URL`（専用チャンネルのwebhook）を設定（`.env.example` をコピー）。
2. `pip install -r requirements.txt`。
3. 投稿テスト: `echo "接続テスト" | python scripts/post_digest.py --title "セットアップ確認"`。

## cron の例（このリポジトリのClaudeセッション内で設定）
- 発火スケジュール: `7 20 * * 0`（毎週日曜 20:07 ／ オフ分でフリート衝突回避）。
- 発火プロンプトの例:
  > holdings.md の銘柄について、直近のニュース・適時開示・テーマ動向を WebSearch で調べ、
  > 銘柄ごとに2〜4行で要約＋出典URLを付けて digest.md に書き、
  > `python scripts/post_digest.py --title "週次ダイジェスト <日付>" --body-file digest.md` で投稿して。
- ローカルcronはセッション内ジョブ（Claude終了で消える）。24h稼働前提。durable運用は要検証。

## ファイル
- `src/notifier.py` … Discord投稿（Embed＋長文分割）。auto-investor の通知コードを流用。
- `scripts/post_digest.py` … 本文を受け取りDiscordへ投稿するCLI。
- `holdings.md` … 監視対象の銘柄リスト（まずここを確定する）。
- `.env` … `DISCORD_WEBHOOK_URL`（**秘密・git管理外**）。

## 注意
- `DISCORD_WEBHOOK_URL` は秘密。**コミットしない**（`.env` は `.gitignore` 済み）。
- 投資助言ではない。事実と出典の提供のみ。
