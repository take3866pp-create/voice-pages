# 声の道具
- `tategaki/`：話した短い日本語を、大きな縦書きで表示し、同じ読みの漢字の候補を出します。「続けて聞き取る」を押すと、止めるまでブラウザの音声認識で聞き続けます（音声は端末のメーカーのサーバーに送られることがあります）。
- `eigo/`：iPhoneのショートカットで訳した英文を受け取り（`#t=英文`）、またはページの欄に入れた英文を、何度でも読み上げます。
- `news/`：日本と世界のニュースの見出しを並べます。毎朝、GitHub Actions（`.github/workflows/news.yml`）が Yahoo!ニュースと BBC News のRSSから見出しを集めます。

話した内容や英文は、使っている端末の中だけに保存されます。

`tategaki/homophones.json` は [JMdict](https://www.edrdg.org/jmdict/j_jmdict.html)（EDRDG）と
[wordfreq](https://github.com/rspeer/wordfreq) のデータから作成したもので、CC BY-SA 4.0 です。
