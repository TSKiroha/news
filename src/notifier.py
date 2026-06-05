"""Discord 通知（長期保有ニュースダイジェスト用）。
jp-auto-investor の src/notifier/discord.py を、ニュース用途に絞って流用。
売買通知の機能は持たず、テキスト/Embed 投稿と長文分割のみ。
"""
import time
import logging

import requests

logger = logging.getLogger(__name__)

# ダイジェスト種別の色（Embed 左帯）
COLOR_DEFAULT = 0x5865F2  # Discord blurple: 通常ダイジェスト
COLOR_QUANTUM = 0x9B59B6  # 紫: 量子テーマ
COLOR_SPACE = 0x3498DB    # 青: 宇宙テーマ
COLOR_SUMMARY = 0x1ABC9C  # ティール: 週次まとめ
COLOR_ALERT = 0xE67E22    # 橙: 重要材料/速報

# Discord の embed description は最大 4096 文字。安全側で 4000 で分割する。
EMBED_LIMIT = 4000


class DiscordNotifier:
    def __init__(self, webhook_url: str, username: str = "long-hold-news"):
        self.webhook_url = webhook_url
        self.username = username

    def _post(self, payload: dict) -> bool:
        payload.setdefault("username", self.username)
        try:
            res = requests.post(self.webhook_url, json=payload, timeout=10)
            if res.status_code == 429:  # レート制限
                retry = res.json().get("retry_after", 1)
                time.sleep(retry)
                res = requests.post(self.webhook_url, json=payload, timeout=10)
            res.raise_for_status()
            time.sleep(0.5)
            return True
        except Exception as e:
            logger.error(f"Discord通知失敗: {e}")
            return False

    def send(self, message: str, color: int | None = None) -> bool:
        """短文を投稿。color 指定で Embed（色帯付き）、未指定でプレーン。"""
        if color is None:
            return self._post({"content": message})
        return self._post({"embeds": [{"description": message, "color": color}]})

    def send_digest(self, title: str, body: str, color: int = COLOR_DEFAULT) -> bool:
        """長文ダイジェストを Embed で投稿。本文が長い場合は段落境界で分割する。"""
        chunks = _chunk(body, EMBED_LIMIT)
        ok = True
        for i, ch in enumerate(chunks):
            embed = {"description": ch, "color": color}
            if i == 0 and title:
                embed["title"] = title
            ok = self._post({"embeds": [embed]}) and ok
        return ok


def _chunk(text: str, size: int) -> list[str]:
    """改行（段落）境界を優先して size 文字以下に分割する。"""
    if len(text) <= size:
        return [text] if text else [""]
    out: list[str] = []
    cur = ""
    for line in text.splitlines(keepends=True):
        if len(cur) + len(line) > size:
            if cur:
                out.append(cur)
                cur = ""
            while len(line) > size:  # 1行が長すぎる場合は強制分割
                out.append(line[:size])
                line = line[size:]
        cur += line
    if cur:
        out.append(cur)
    return out
