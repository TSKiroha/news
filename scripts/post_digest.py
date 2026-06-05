"""長期保有ニュースのダイジェストを Discord 専用チャンネルへ投稿する CLI。

使い方:
  # ファイルから本文を渡す
  python scripts/post_digest.py --title "週次ダイジェスト 6/8" --body-file digest.md
  # 標準入力から本文を渡す
  echo "本文..." | python scripts/post_digest.py --title "接続テスト"
  # 色を指定（任意・16進）
  python scripts/post_digest.py --title "量子まとめ" --body-file q.md --color 0x9B59B6
"""
import sys
import os
import io
import argparse

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv

from src.notifier import DiscordNotifier, COLOR_DEFAULT


def main():
    p = argparse.ArgumentParser(description="長期保有ニュースをDiscordへ投稿")
    p.add_argument("--title", required=True, help="ダイジェストのタイトル")
    p.add_argument("--body-file", help="本文ファイル（未指定なら標準入力から読む）")
    p.add_argument("--color", type=lambda x: int(x, 0), default=COLOR_DEFAULT,
                   help="Embedの色（16進。例: 0x9B59B6）")
    args = p.parse_args()

    load_dotenv()
    url = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if not url:
        print("エラー: .env に DISCORD_WEBHOOK_URL を設定してください")
        sys.exit(1)

    if args.body_file:
        body = open(args.body_file, encoding="utf-8").read()
    else:
        body = sys.stdin.read()
    if not body.strip():
        print("エラー: 本文が空です")
        sys.exit(1)

    n = DiscordNotifier(webhook_url=url)
    ok = n.send_digest(args.title, body, color=args.color)
    print("投稿完了" if ok else "投稿失敗")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
