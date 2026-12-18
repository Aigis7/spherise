# オンライン対戦の準備（Firebase）

だいたい10〜15分。Googleアカウントがいる。設定の文字列は、チャットに貼らないで、自分で GitHub のファイルに書きこむ。

## 1. プロジェクトを作る
1. https://console.firebase.google.com/ を開いて、Googleアカウントでログイン
2. 「プロジェクトを作成」
3. 名前は `spherise` など、好きなもの
4. Google アナリティクスは「オフ」でいい
5. 「プロジェクトを作成」→ できたら「続行」

## 2. Webアプリを登録する
1. プロジェクトのトップで「</>」（ウェブ）のアイコンを押す
2. アプリの名前は `spherise-web` など
3. 「Firebase Hosting も設定する」はチェックしない
4. 「アプリを登録」→ `firebaseConfig = { ... }` が出る。この画面は開いたままにしておく（あとでまた見られる：歯車 →「プロジェクトの設定」→ 下の「マイアプリ」）

## 3. 匿名ログインをオンにする
1. 左のメニュー「構築」→「Authentication」→「始める」
2. 「ログイン方法」タブ →「匿名」→「有効にする」→「保存」

## 4. Realtime Database を作る
1. 左のメニュー「構築」→「Realtime Database」→「データベースを作成」
2. 場所は **シンガポール（asia-southeast1）**
3. 「ロックモードで開始」→「有効にする」
4. 「ルール」タブを開いて、中身を全部消して、下をそのまま貼る →「公開」

```json
{
  "rules": {
    ".read": false,
    ".write": false,
    "rooms": {
      "$room": {
        ".read": "auth != null",
        ".write": "auth != null",
        ".validate": "$room.length <= 40"
      }
    }
  }
}
```

5. 「データ」タブのいちばん上に出る `https://〜.asia-southeast1.firebasedatabase.app` が databaseURL

## 5. 設定を GitHub に書きこむ
1. GitHub でリポジトリを開いて、ブランチを `claude/zen-shannon-flxn57` にする
2. `online-config.js` を開いて、えんぴつ（Edit）を押す
3. 2 で出た `firebaseConfig` から、`apiKey`・`authDomain`・`projectId`・`appId` を同じ名前の "" の中に、
   4 の databaseURL を `databaseURL` の "" の中に書く
4. 「Commit changes」
5. 終わったら「書いた」とだけ Claude に言う（中身は貼らない）

## 6. ルールを新しくする（IDと引き継ぎ・お知らせを使うとき）
Realtime Database →「ルール」タブで、中身を全部消して `docs/FIREBASE_RULES.json` の中身をそのまま貼る →「公開」。
（対戦の部屋のルールも入っているので、前のルールは消していい）
お知らせとプレゼントの送り方は `docs/ADMIN.md`。
