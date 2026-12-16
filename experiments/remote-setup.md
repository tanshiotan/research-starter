# 計算サーバーの使い方(Tailscale + SSH)

重い計算を、研究室の Mac Studio などの計算機で回すための手順である。
自分のパソコンを閉じても計算が続き、学外からでも様子を見られる。

| 道具 | 役割 |
|---|---|
| Tailscale | 離れた場所にあるパソコンどうしを、安全な専用の通信路でつなぐ |
| SSH | つないだ先の計算機で、コマンドを実行する |

**このファイルには、計算機の名前、IP アドレス、ユーザー名、パスワードを書かない。**
接続先は各自の `~/.ssh/config` に書き、ここでは接続名の `studio` だけを使う。

## 0. 始める前に確かめること

- [ ] 計算機の管理者から、使う許可をもらった
- [ ] 計算機に**自分専用のアカウント**を作ってもらった。他の人のアカウントは借りない
- [ ] 渡してはいけないデータがないかを確かめた。計算機の管理者は、置いたファイルを見られる

## 1. 計算機の設定(管理者が1回だけ行う)

macOS の場合の手順である。

1. https://tailscale.com/download から Tailscale を入れてログインする。
   macOS では、公式が勧める Standalone 版を選ぶ
2. 「システム設定 → 一般 → 共有」で「リモートログイン」を入れる。
   アクセスを許可するのは、使う人のアカウントだけにする
3. 「システム設定 → ユーザとグループ」で、使う人ごとに「通常」のアカウントを作る
4. スリープしないように設定する
5. Tailscale の管理画面の Machines で、この計算機の「Disable Key Expiry」を選ぶ。
   初期設定では、180日でログインの期限が切れ、つながらなくなる
6. 使う人に、この計算機だけを共有する。Machines で計算機の Share を選び、招待を送る。
   自分の Tailscale のアカウントを渡さない

**気をつけること**

- macOS のアプリ版の Tailscale は、ログインするまで動かない。再起動した後は、その場でログインが必要である。
  席を離れるときは、ログアウトせずに画面をロックする
- macOS のアプリ版は「Tailscale SSH」の接続先になれない。そのため、2 の「リモートログイン」を使う

## 2. 自分のパソコンの設定(使う人が行う)

1. https://tailscale.com/download から Tailscale を入れ、**自分のアカウントで**ログインする
2. 管理者からの招待を受ける。共有された計算機が、自分の Tailscale の一覧に出る
3. SSH の鍵を作る。既に `~/.ssh/id_ed25519` があれば、作らずにそれを使う

   ```bash
   ssh-keygen -t ed25519
   ```

   鍵は2つできる。`.pub` が付いた方だけを計算機に登録する。**付いていない方は、だれにも渡さない**
4. `~/.ssh/config` に次を足す。`HostName` には、Tailscale に出る `.ts.net` で終わる名前を最後まで書く。
   共有された計算機には、短い名前ではつながらない

   ```
   Host studio
       HostName (計算機の名前).(tailnet の名前).ts.net
       User (計算機での自分のユーザー名)
       IdentityFile ~/.ssh/id_ed25519
   ```

5. 鍵を登録する。計算機のパスワードを1回だけ聞かれる

   ```bash
   ssh-copy-id -i ~/.ssh/id_ed25519.pub studio
   ```

   Windows にはこのコマンドがない。`id_ed25519.pub` の中身を、計算機の `~/.ssh/authorized_keys` に1行足す
6. つながることを確かめる。計算機の名前が出れば成功である

   ```bash
   ssh studio hostname
   ```

## 3. 計算機に Python の環境を作る(使う人が1回だけ行う)

```bash
ssh studio 'python3 -m venv ~/venvs/research && ~/venvs/research/bin/pip install numpy scipy matplotlib'
```

使ったパッケージのバージョンは、`pip freeze` の結果を実験のフォルダに残しておく。

## 4. 実験を回す

リポジトリの一番上のフォルダで実行する。`NAME` は実験のフォルダ名に変える。
手元から送る形なので、計算機で GitHub にログインする必要はない。

1. 手元で小さい条件を試し、コードをコミットする
2. 計算機の空きを確かめる。`load averages` の数字がコア数に近ければ、混んでいる

   ```bash
   ssh studio 'uptime; sysctl -n hw.ncpu'
   ```

3. コードを送る

   ```bash
   NAME=2026-04-01-baseline
   ssh studio "mkdir -p research/$NAME/results"
   rsync -av --exclude results/ "experiments/$NAME/" "studio:research/$NAME/"
   ```

4. 計算を始める。接続を切っても続く。`JOBS` は、ほかの人の分を残して決める

   ```bash
   ssh studio "cd research/$NAME || exit 1; COMMIT=$(git rev-parse --short HEAD) JOBS=8 PYTHON=~/venvs/research/bin/python nohup caffeinate -i ./run.sh >> results/run_log.txt 2>&1 < /dev/null &"
   ```

   `caffeinate` は、計算中のスリープを防ぐ macOS のコマンドである。Linux では `caffeinate -i` を消し、
   手順2の `sysctl -n hw.ncpu` は `nproc` に変える
5. 様子を見る。ログの最後に `finish` が出れば終わりである

   ```bash
   ssh studio "tail -n 5 research/$NAME/results/run_log.txt"
   ```

6. 結果を手元に戻す

   ```bash
   rsync -av "studio:research/$NAME/results/" "experiments/$NAME/results/"
   ```

7. 実験の `README.md` と、実験の一覧に結果を書き、コミットする

途中で止まったときは、手順4をもう一度行う。`_template/` の `run.py` は、終わった条件を飛ばす。

## みんなで使うときの約束

- 始める前に空きを確かめ、全部のコアを使わない。長い計算は、ほかの人に伝えてから回す
- 止めてよいのは、自分が始めた計算だけである
- 結果は手元に戻す。計算機に置いたままのファイルは、消えてもよいものだけにする
- 卒業するときは、自分のファイルを片づけ、管理者にアカウントと共有を止めてもらう

## 困ったとき

| 起きたこと | 確かめること |
|---|---|
| つながらない | 両方の Tailscale が動いているか。計算機が再起動して、ログイン待ちになっていないか |
| 名前が見つからない | `.ts.net` まで書いたか。Tailscale の MagicDNS が有効か |
| `Permission denied` と出る | ユーザー名と鍵が合っているか。「リモートログイン」で自分のアカウントが許可されているか |
| 計算が途中で消えた | 計算機が再起動していないか。`run_log.txt` の最後に何が出ているか |
| 思ったより遅い | `uptime` で混み具合を見る。`JOBS` がコア数を超えていないか |
