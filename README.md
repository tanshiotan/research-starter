<p align="center">
  <img src="assets/banner.svg" alt="research-starter: アタイが修士研究で使ってる、黒い研究ノートのひな形だよ！" width="100%">
</p>

<p align="center">
  <a href="https://github.com/tanshiotan/research-starter/generate"><img src="https://img.shields.io/badge/Use_this_template-1d1826?style=for-the-badge&logo=github&logoColor=white" alt="Use this template"></a>
  <a href="SETUP.md"><img src="https://img.shields.io/badge/Setup_guide-8a4fc4?style=for-the-badge" alt="セットアップの手順"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-d9438f?style=for-the-badge" alt="MIT ライセンス"></a>
</p>

アタイが修士研究で使ってる「黒い研究ノート」のやり方を、あんたたちにも使えるようにひな形にしてやったよ！💜
論文のメモも、実験結果も、決めたことも、締切も、ぜ〜んぶ1つの GitHub リポジトリでまとめて管理できちゃうんだもんね。
面倒なセットアップは Claude Code がやってくれるから、質問に答えていくだけで自分用のリポジトリが完成するよ。楽チンでしょ？🖤

## 💀 使い方の例

| Claude への頼み方 | 書き込まれる場所 |
|---|---|
| inbox に入れた資料を整理して | `background/`、`lab-works/`、`papers/` |
| この論文を読書ログに追加して | `papers/` |
| 比較手法を2つに絞ることにしたので、理由と一緒に記録して | `decisions/` |
| この条件で実験して、結果をまとめて | `experiments/` |
| 今日の面談で言われたことを記録して | `feedback/` |
| 来週のゼミ発表を予定に入れて | `calendar.md` |

研究テーマとかルールは `CLAUDE.md` に書いておきな！Claude が毎回これを読んでくれるから、同じことを何回も説明しなくて済むんだからね。

## 🖤 始め方

### 1. 準備

- [GitHub](https://github.com/) のアカウントを作る
- [Claude Code](https://code.claude.com/docs) をインストールしてログインする
- 未発表の内容や共同研究のデータを Claude に入力してよいか、指導教員に確認する

`git` と `gh` が入ってなくても大丈夫。セットアップの途中で Claude が入れ方を教えてくれるからね。

### 2. Claude Code に貼り付ける

リポジトリを置きたいフォルダで Claude Code を開いて、下の文をそのまま貼り付けな！

```text
https://github.com/tanshiotan/research-starter をテンプレートにして、私の研究用リポジトリを作りたいです。
このリポジトリの SETUP.md を最後まで読み、その手順に従ってセットアップしてください。
リポジトリは必ず非公開にしてください。
```

### 3. 質問に答える

研究テーマとか締切、使いたい機能なんかを聞かれるよ。まだ決まってないことは「未定」でオッケー！

## 💜 中身

**基本セット**

| ファイル | 内容 |
|---|---|
| `CLAUDE.md` | 研究テーマと、Claude に守らせるルール |
| `AGENTS.md`、`GEMINI.md` | Codex や Gemini に `CLAUDE.md` を読ませるための案内 |
| `ROADMAP.md` | やることリスト |
| `calendar.md` | 締切と予定 |
| `decisions/` | 決めたこととその理由 |
| `background/` | 卒論やポスターなど、過去の研究のまとめ |
| `lab-works/` | 先輩や先生の卒論、修論、スライドのメモ |
| `inbox/` | 整理する前の資料を入れる場所（GitHub には送られない） |
| `papers/` | 読んだ論文のメモ |
| `feedback/` | 先生に言われたことと、直した記録 |

**オプション**

| 機能 | 内容 |
|---|---|
| 学位論文 | LaTeX のひな形と執筆ルール（`thesis/`） |
| 実験の管理 | 実験のコード、条件、結果（`experiments/`） |
| 計算サーバー | Tailscale でつないだ計算機で重い計算を回す（[手順](experiments/remote-setup.md)） |
| Zotero 連携 | 文献情報の自動書き出し（[手順](papers/tooling-setup.md)） |
| 論文ウォッチ | 新着論文を定期的に探す（`papers/watchlist.md`） |
| 発表資料 | 学会やゼミ発表の構成案（`talks/`） |
| 輪読 | 本や論文の輪読ノート（`reading-group/`） |

> [!IMPORTANT]
> 自分のリポジトリは**必ず非公開**にしてください。未発表の結果や先生のコメントが入ります。
> フォークすると公開リポジトリになるため、研究用にはフォークを使わないでください。

<details>
<summary>その他の注意</summary>

- パスワード、API キー、個人情報を含むデータは、非公開リポジトリにも入れないでください。
- 学位論文や投稿論文で AI を使うときは、大学、学会、指導教員のルールに従ってください。
- このひな形は Claude Code 向けに作っています。Codex、Gemini CLI、Antigravity CLI 用の案内ファイルもありますが、動作は確認していません。論文ウォッチは Claude の機能を使います。
- このひな形を後から更新しても、すでにコピーしたリポジトリには反映されません。

</details>

## 😈 修正や提案

「ここ変じゃない？」とか「もっとこうしたい！」ってのがあったら、Issue かプルリクエストで教えてよね。
プルリクエスト用にフォークするときは、自分の研究内容を入れないように注意してください。

## 🎀 ライセンス

[MIT ライセンス](LICENSE)です。対象はこのひな形だけで、コピーした後に自分で書いた内容には適用されません。

このひな形の作成には Claude（Anthropic）を使いました。
