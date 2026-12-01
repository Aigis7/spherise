/* オンライン対戦（Firebase）の設定
   Firebase のコンソールで「Webアプリを追加」したときに出る firebaseConfig の中身を、下の "" に書きこむ。
   ここに書くのは、ブラウザに配る前提の設定（パスワードではない）。守りは Realtime Database のルールで決める。
   databaseURL は Realtime Database の画面のいちばん上に出る https://〜.firebasedatabase.app の住所。
   全部空のままなら、オンライン対戦のボタンは「準備中」になる。 */
window.SPHERISE_FIREBASE = {
  apiKey: "",
  authDomain: "",
  databaseURL: "",
  projectId: "",
  appId: ""
};
