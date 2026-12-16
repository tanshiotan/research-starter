# Zotero と Obsidian の設定手順

| ツール | 役割 |
|---|---|
| Zotero | 論文の PDF と書誌情報を管理する |
| このリポジトリ | 読んで考えたことを書く |
| Obsidian | このリポジトリのファイルを読みやすく表示する |

**入れるなら Zotero を先にする。** 効果がすぐに出て、設定も少ない。Obsidian はなくても困らない。

## Zotero

1. https://www.zotero.org/ から Zotero 本体と、ブラウザ拡張の Zotero Connector を入れる。
   論文のページから、ワンクリックで取り込めるようになる
2. https://retorque.re/zotero-better-bibtex/ の案内に従い、Better BibTeX を入れる。
   `.xpi` ファイルを Zotero の「ツール → プラグイン」から追加し、Zotero を再起動する
3. Better BibTeX の設定で、引用キーを「著者の姓 + 年 + タイトルの語」の順にする。
   式の書き方はバージョンで違うので、設定画面のプレビューで確かめる。
   形が多少違っても、リポジトリの中でそろっていればよい
4. 書き出したいコレクションを右クリックし、書き出しを選ぶ。形式を Better BibTeX にし、
   「Keep updated」にチェックを入れて、`papers/references.bib` に上書きする

これ以降、Zotero に論文を足すと `references.bib` が自動で更新される。**手で編集しない**(次の書き出しで消える)。

## Obsidian

1. https://obsidian.md/ から入れて、「Open folder as vault」でこのリポジトリのフォルダを選ぶ
2. 設定の「ファイルとリンク」で、`[[Wikilink]]` を使わない設定にする。
   この形式のリンクは GitHub で表示されないためである

プラグインは、しばらく使って不便を感じてから入れる。
