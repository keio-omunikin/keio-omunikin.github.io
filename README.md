# 慶應オムニキンサークル ウェブサイト

静的サイト（HTML/CSS/JS のみ）。ビルド不要。GitHub Pages にそのまま置ける。

デザインは `pptx_omusa` スキルのブランドに合わせてある
（白背景 / サーモンピンク `#E8756B` → くすみ水色 `#8FBFC4` のグラデ /
アクセント `#E05C52` / Noto Sans JP / キンボールアイコン）。

## ファイル

| ファイル | 中身 |
|---|---|
| `index.html` | ページ本体。文章はすべてここ |
| `styles.css` | 見た目。色は先頭の `:root` にまとまっている |
| `script.js` | スマホメニュー、スクロールで出てくるアニメ |
| `configure.py` | サイトURLとInstagramリンクを一括で差し替える |
| `assets/make_images.py` | ファビコンとOGP画像を作り直す |
| `assets/ogp.png` | SNSでシェアされたときのカード画像（1200x630） |
| `robots.txt` / `sitemap.xml` | 検索エンジン向け |
| `.nojekyll` | GitHub Pages の Jekyll 処理を止める |

## 公開する（GitHub Pages・無料）

1. GitHub にログインして、新しいリポジトリを作る
   - 名前は `keio-omnikin.github.io` のように `<アカウント名>.github.io` にすると
     URL が `https://keio-omnikin.github.io/` になって短い
   - **Public** にする（Private だと無料プランで Pages が使えない）
2. このフォルダの中身を全部アップロードする（`.nojekyll` も忘れずに）
3. リポジトリの **Settings → Pages** を開く
   - Source: `Deploy from a branch`
   - Branch: `main` / フォルダは `/ (root)`
   - Save
4. 1〜2分待つと公開される

## URL と Instagram を差し替える

公開先が決まったら `configure.py` の先頭2行を書き換えて実行する。

```bash
cd ~/dev-projects/omusa-website && python3 configure.py
```

`index.html`・`sitemap.xml`・`robots.txt` の中のURLがまとめて書き換わる。

## 手元で確認する

```bash
cd ~/dev-projects/omusa-website && python3 -m http.server 8765
```

ブラウザで `http://localhost:8765/` を開く。

## 文章を直す

`index.html` を開いて、日本語をそのまま書き換えるだけ。
見出しやリストの形はコメントで区切ってあるので、該当のセクションを探す。

数字や条件が決まったら直すとよい箇所:

- 「活動について」の **費用** — 入会金・活動費の金額
- 「活動について」の **練習** — 曜日や場所（日吉／三田など）が固定なら具体的に
- 「よくある質問」の **他大学の学生** — インカレとして受けるかどうか

## 写真を足す

`assets/` に画像を置いて、`index.html` の該当箇所に `<img>` を足す。
練習風景の写真が1枚あるだけで説得力がかなり変わるので、撮れたら入れる。
