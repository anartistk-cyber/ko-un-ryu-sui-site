#!/usr/bin/env python3
"""美容師タイプ診断：診断ページ（client/public/type-shindan/index.html）に埋め込む 8人の絵（const IMG={...}）を作り直す。
入力 ：autopost/type-shindan-art/<key>.svg（動く版。gen_characters.py の出力）
出力 ：index.html の「const IMG={...};」と、その直後の「動きを減らす」設定の人向けの2行を置き換える
        （ほかの部分は触らない。TYPES のタイプ記号→キャラクター名の対応は index.html の TYPES から読む）
使い方：python3 autopost/type-shindan-art/gen_inline_imgs.py   （キャラクターを作り直したあとに実行）
メモ ：<img> の中の SVG は CSS の「prefers-reduced-motion」を読まないので、動きを減らす設定の人には
        ページ側の JS が <style> を取り除いて止まり絵にする（RM／STY）。シェア画像（canvas）も <style> を除いた止まり絵で描く。
"""
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ART = os.path.join(ROOT, "autopost", "type-shindan-art")
PAGE = os.path.join(ROOT, "client", "public", "type-shindan", "index.html")
SVG = {"クリエイター": "creator", "イノベーター": "innovator", "アーティスト": "artist", "マイスター": "meister",
       "エンターテイナー": "entertainer", "プロデューサー": "producer", "パートナー": "partner", "アドバイザー": "advisor"}

src = open(PAGE, encoding="utf-8").read()
TYPES = json.loads(re.search(r"const TYPES=(\{.*?\});\n", src, re.S).group(1))


def enc(svg):
    svg = re.sub(r'(<svg\b[^>]*?)\swidth="\d+"\s+height="\d+"', r"\1", svg, count=1)  # 大きさは表示側で決める（viewBox だけにする）
    svg = svg.replace("\n", "").replace("%", "%25").replace("<", "%3C").replace(">", "%3E").replace('"', "%22").replace("#", "%23")
    return "data:image/svg+xml," + svg


parts = []
for code, t in TYPES.items():
    parts.append(f'"{code}": "{enc(open(os.path.join(ART, SVG[t["key"]] + ".svg"), encoding="utf-8").read())}"')
block = "const IMG={" + ", ".join(parts) + "};\n" \
    "const RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,STY=/%3Cstyle%3E[\\s\\S]*?%3C\\/style%3E/;\n" \
    "if(RM)for(const k in IMG)IMG[k]=IMG[k].replace(STY,'');\n"
new, n = re.subn(r"const IMG=\{.*?\};\n(?:const RM=[^\n]*\n)?(?:if\(RM\)[^\n]*\n)?(?=const TYPES=)", lambda m: block, src, count=1, flags=re.S)
assert n == 1, "const IMG={...}; が見つかりません"
open(PAGE, "w", encoding="utf-8").write(new)
print("ok", len(block), "bytes;", len(TYPES), "types")
