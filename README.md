# 慶應オムニキンサークル ウェブサイト

静的サイト（HTML/CSS/JS のみ）。ビルド不要。GitHub Pages にそのまま置ける。

デザインは `pptx_omusa` スキルのブランドに合わせてある
（白背景 / サーモンピンク `#E8756B` → くすみ水色 `#8FBFC4` のグラデ /
アクセント `#E05C52` / Noto Sans JP / キンボールアイコン）。

## ファイル

| ファイル | 中身 |
|---|---|
| `index.html` | トップページ。文章はすべてここ |
| `kinball/index.html` | 「キンボールとは」（ルール・歴史）。検索から人を拾うためのページ |
| `styles.css` | 見た目。色は先頭の `:root` にまとまっている |
| `script.js` | スマホメニュー、スクロールで出てくるアニメ |
| `configure.py` | サイトURLとInstagramリンクを一括で差し替える |
| `make_images.py` | ファビコンとOGP画像を作り直す |
| `ogp.png` | SNSでシェアされたときのカード画像（1200x630） |
| `robots.txt` / `sitemap.xml` | 検索エンジン向け |
| `.nojekyll` | GitHub Pages の Jekyll 処理を止める |

## 公開先

**https://keio-omnikin.github.io/**

- リポジトリ: `keio-omnikin/keio-omnikin.github.io`（Public）
- GitHub Pages は `main` ブランチのルートから配信。`<アカウント名>.github.io`
  という名前のリポジトリなので、Pages は自動で有効になっている
- 認証はこのMacのSSH鍵 `~/.ssh/id_ed25519_omusa`。
  不要になったら GitHub の Settings → SSH and GPG keys から
  「omusa-website (Mac)」を削除する

## 更新する

`index.html` などを直したら、これだけ。1〜2分で反映される。

```bash
cd ~/dev-projects/omusa-website && git add -A && git commit -m "更新内容" && git push
```

ファイルを増やした場合も `git add -A` が拾う。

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

リポジトリ直下に画像を置いて、`index.html` の該当箇所に `<img>` を足す。
練習風景の写真が1枚あるだけで説得力がかなり変わるので、撮れたら入れる。

## 検索対策（SEO）のメモ

サイト側でやってあること:

- タイトル・説明文に「慶應」「キンボール」「マイナースポーツ」「サークル」を入れてある
- `kinball/` に競技解説ページを置き、「キンボール ルール」「オムニキン とは」などの
  調べもの系の検索から人を拾う
- FAQ を `FAQPage` の構造化データにしてある（検索結果に質問が並ぶことがある）
- `sitemap.xml` に2ページとも登録済み。Google Search Console（omunikin86@gmail.com）で
  所有権確認・インデックス登録リクエスト済み

**index.html の `google-site-verification` メタタグは消さないこと。**
消すと Search Console の所有権確認が外れる。

順位を上げるうえで残っているのは、ほぼ**外部リンク**。以下はサイト側では手が出せない。

- Instagram のプロフィールURL欄にこのサイトを入れる（最優先・無料・すぐできる）
- 塾生情報局のサークル紹介サイトへの掲載
- 公認団体になったら Circle Square（全塾協議会の公式サークル紹介）へ掲載
- 日本キンボールスポーツ連盟や、他大学のキンボールサークルからの相互リンク
- X（#春から慶應 など）からの導線

### 文章を足すときの方針

検索のためにキーワードを詰め込まない。
「新入生が実際に打ちそうな検索語に、正直に答える文を1つ足す」だけでいい。
嘘や盛った表現を書くと、来た人が離脱して逆効果になる。
