/* オンライン対戦（Firebase）の設定
   Firebase のコンソールで「Webアプリを追加」したときに出る firebaseConfig の中身を、下の "" に書きこむ。
   ここに書くのは、ブラウザに配る前提の設定（パスワードではない）。守りは Realtime Database のルールで決める。
   databaseURL は Realtime Database の画面のいちばん上に出る https://〜.firebasedatabase.app の住所。
   全部空のままなら、オンライン対戦のボタンは「準備中」になる。 */
window.SPHERISE_FIREBASE = {
  apiKey: "AIzaSyBqEwjV36aJQ5tK5x3k1o601ZnE0ruhFGE",
  authDomain: "spherise.firebaseapp.com",
  databaseURL: "https://spherise-default-rtdb.asia-southeast1.firebasedatabase.app",
  projectId: "spherise",
  storageBucket: "spherise.firebasestorage.app",
  messagingSenderId: "989745424752",
  appId: "1:989745424752:web:b3cf312fb8a53669e147b5"
};
