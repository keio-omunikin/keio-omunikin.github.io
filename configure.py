# -*- coding: utf-8 -*-
"""サイトの URL と Instagram のリンクを一括で差し替える。

index.html / sitemap.xml の中には SITE_URL・INSTAGRAM_URL という目印が
埋めてある。公開先が決まったら、ここを書き換えて実行する。

    python3 configure.py

すでに差し替え済みの値も検出して上書きするので、何度実行してもよい。
"""
import re
from pathlib import Path

# ====== ここだけ書き換える ==========================================
SITE_URL = "https://keio-omunikin.github.io"   # 末尾のスラッシュは付けない
INSTAGRAM = "https://www.instagram.com/omnikin_circle/"
# ===================================================================

HERE = Path(__file__).resolve().parent

SITE_PAT = re.compile(r"https://(?:SITE_URL|[A-Za-z0-9.\-]*github\.io(?:/[A-Za-z0-9._\-]+)?)")
INSTA_PAT = re.compile(r"INSTAGRAM_URL|https://www\.instagram\.com/[A-Za-z0-9._]+/?")


def main():
    site = SITE_URL.rstrip("/")
    insta = INSTAGRAM

    for name in ("index.html", "sitemap.xml", "robots.txt"):
        path = HERE / name
        if not path.exists():
            continue
        before = path.read_text(encoding="utf-8")
        after = INSTA_PAT.sub(insta, SITE_PAT.sub(site, before))
        if after != before:
            path.write_text(after, encoding="utf-8")
            print(f"[ok] {name} を更新した")
        else:
            print(f"[--] {name} は変更なし")

    print(f"\nサイト   : {site}/")
    print(f"Instagram: {insta}")


if __name__ == "__main__":
    main()
