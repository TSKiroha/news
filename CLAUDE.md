# about-long-hold-stock — 長期保有ニュースダイジェスト

SBIのNISAで**長期保有**する量子・宇宙系の銘柄について、定期的（**週1**）にニュース・テーマの
進展をWeb調査し、要約して**Discordの専用チャンネル**へ通知する軽量ツール。

- スイング売買bot（`auto-investor`）とは**完全に独立**。
- **実トレードは一切しない。情報通知のみ**（投資助言ではない／最終判断は人間）。
- **長期目線**：短期の値動きではなく、技術・事業・受注・政策・テーマの進展を重視。

## 運用（クラウドroutine・端末不要）
本番運用は **claude.ai のクラウドroutine** で行う。**ローカル端末やPCを開いておく必要はない**
（kabu等のローカル資源を使わず、WebSearch＋Discord webhookへのPOSTだけで完結するため）。

- routine名: `jp-quantum-space-weekly-digest`
- スケジュール: 毎週日曜 **20:07 JST**（cron `7 11 * * 0` UTC）
- 管理: https://claude.ai/code/routines （routine ID は claude.ai 上で確認）
- 動作: クラウドのClaudeが ①量子・宇宙の最新を WebSearch（無名・小型・新興も毎回1〜2社発掘）→
  ②テーマ別に2〜4行＋出典で要約 → ③Discord webhook へ Embed で POST（量子=紫/宇宙=青）。
- 対象方針: 保有銘柄が未確定の間は「広く浅く・新顔も拾う」。確定したら routine プロンプトを更新する。

> webhook は routine のプロンプト内に保存される（クラウド側）。ローテーション時は routine を更新すること。

## ローカルで手動配信する場合（テスト/臨時）
1. `.env` に `DISCORD_WEBHOOK_URL` を設定（`.env.example` をコピー）。
2. `pip install -r requirements.txt`。
3. 本文を作って投稿:
   `python scripts/post_digest.py --title "週次ダイジェスト <日付>" --body-file digest.md --color 0x9B59B6`
   - 接続テスト: `echo "接続テスト" | python scripts/post_digest.py --title "セットアップ確認"`

## ファイル
- `src/notifier.py` … Discord投稿（Embed＋長文分割）。auto-investor の通知コードを流用。
- `scripts/post_digest.py` … 本文→Discord投稿CLI（ローカル手動用）。
- `holdings.md` … 監視対象の銘柄リスト（確定したらここを更新）。
- `.env` … `DISCORD_WEBHOOK_URL`（**秘密・git管理外**）。

## 開発ルール（auto-investor と同じ運用）
| ブランチ | 役割 |
|----------|------|
| `main` | 安定版。**直接コミット禁止・マージのみ** |
| `release/vX.X` | 開発・修正はここで行う |

1. `main` から `release/vX.X` を切る
2. `release/vX.X` で開発・コミット・プッシュ
3. 完成したら `main` へ **`--no-ff`** でマージ → プッシュ
4. 作業開始前に必ず `git pull` で最新化する

- SSH/GitHub: **TSKiroha** アカウント。リモートは `git@github-tskiroha:TSKiroha/news.git`（SSHエイリアス `github-tskiroha`）。
- `.env` / secrets は**絶対にコミットしない**。
- ライブラリを追加したら `requirements.txt` を更新する。

## 注意
- `DISCORD_WEBHOOK_URL` は秘密。**コミットしない**（`.env` は `.gitignore` 済み）。
- 投資助言ではない。事実と出典の提供のみ。最終判断は人間が行う。
