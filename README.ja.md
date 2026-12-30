# RAW Cleanup：JPG に書き出していない RAW を検出、JPG の名前が変わっていても対応

![写真フィルムと、その後ろの RAW Cleanup の文字](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · **日本語** · [한국어](README.ko.md) · [Română](README.ro.md)

RAW Cleanup は、一度も JPG に書き出していない RAW ファイルを探して別のフォルダーに移します。確認してから空き容量を増やせます。カメラの機種と撮影時刻で照合するので、Lightroom で JPG の名前を変えていても使えます。ファイルを削除することはありません。

<p align="center">
<a href="../../releases/latest/download/RawCleanup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-5B3FA8?style=for-the-badge&logoColor=white" alt="Windows 版をダウンロード (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="チップを送る" height="46"></a>
</p>

**選ぶ理由**

- **名前を変えた写真も見つける**：ファイル名だけでなく、カメラと撮影時刻も照合します
- **慎重**：判断できないときは RAW を残します
- **無料で、元に戻せる**：ファイルは移動するだけで削除せず、コマンド 1 つで戻せます

> [!NOTE]
> **初期バージョン (0.1) です。** 削除する前に、移動したファイルに目を通してください。JPG のない RAW にも、残したい写真があるかもしれません。

![デモ: RAW Cleanup](images/demo.gif)

## テスト状況

| 環境 | 結果 |
| --- | --- |
| 1 つのイベント、Nikon の NEF 832 個と名前を変えた JPG 288 個 | シミュレーションで、書き出し済み 285 個、未書き出し 547 個（16.6 GB）を検出 |
| 同じイベントの NEF 21 個のコピーで移動と取り消し | 15 個を XMP ファイルと一緒に移動し、その後すべて元どおりに戻りました |
| CR2、CR3、ARW、DNG、RW2、RAF、ORF などの形式 | 拡張子で認識します。実際の写真では未テストです |

## できること

- すべての RAW と JPG から、カメラの機種と秒未満までの撮影時刻を読み取ります。
- カメラと時刻、またはファイル名が同じ JPG があれば、その RAW を残します。
- 判断できないときは RAW を残します。たとえば連写で、JPG に秒未満の時刻がない場合です。
- XMP ファイルを、対応する RAW と一緒に移動します。

## 必要なもの

| 項目 | 必須 | 入手方法 |
| --- | --- | --- |
| Windows 10 / 11 | はい | Windows 11 でテスト済み |
| ExifTool | はい | `winget install OliverBetz.ExifTool` |
| Python 3.11+ | いいえ | コードを直接実行する場合のみ、Python 3.11 以降が必要です。ZIP 版では不要です。 |

## クイックスタート

![4 つの手順：選択、シミュレーション、移動、元に戻す](images/steps.png)

1. 上のコマンドで ExifTool をインストールします。
2. ZIP をダウンロードして展開し、**raw_cleanup.exe** を開きます。
3. RAW のフォルダー、続いて書き出した JPG のフォルダーをドラッグします。
4. 集計結果を確認し、`YES` と入力するとファイルを移動します。
5. `_not_exported` フォルダーを確認し、問題がなければご自身で削除してください。

## データを守る仕組み

- ファイルは同じドライブの `<フォルダー>_not_exported` に移動します。`--undo` で元に戻せます。
- JPG が見つからない場合、1 つも一致しない場合、日付も一致する名前もない JPG がある場合は停止します。
- ファイルを上書きすることはありません。
- 外部には何も送信しません。

## コマンドライン

```powershell
git clone https://github.com/johhhnny-sins/raw-cleanup
cd raw-cleanup
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export" --run
py raw_cleanup.py "D:\Wedding\RAW" --undo
```

`--jpg` は複数回指定できます。たとえば、アルバム用と SNS 用の書き出しフォルダーです。

## Claude Code、Codex などの AI ツールで使う

[`AGENTS.md`](AGENTS.md) に、AI が安全に作業するための手順があります。クローンしたフォルダーでツールを開き、次の文を貼り付けてください。

> AGENTS.md を読んで、まずシミュレーションを実行し、結果を説明してください。変更する前に必ず確認してください。

## ほかのツールとの比較

| ツール | 価格 | 名前を変えた JPG の RAW を見つけられる？ |
|---|---|---|
| **Raw Cleanup** | **無料** | **はい。カメラと撮影時刻で照合し、実際のテストでは 288 枚中 285 枚** |
| [RAW and JPEG Pair Cleaner](https://flaviocopes.com/apps/raw-and-jpeg-pair-cleaner/) | $19 | いいえ（公式ページの説明による） |
| [dRAW](https://foxp.github.io/dRAW) | 無料 | いいえ、ファイル名で照合する |

2026 年 12 月 30 日に確認。Pair Cleaner にはウィンドウがあり、Mac でも動きます。Raw Cleanup はコマンドラインで使います。

別の実際のイベントでは、RAW 1,932 ファイル（56 GB）の確認に 37 秒かかりました。納品した JPG 45 枚に RAW と同名のものはありませんでしたが、Raw Cleanup は 41 枚を照合し、同じ秒に撮った RAW 70 ファイルをすべて残しました。残り 4 枚は撮影日時がなく、ツールは停止して知らせました。

## よくある質問

**日付のない JPG があると停止するのはなぜですか？** 対応する RAW を特定できず、使っていないように見えてしまうためです。メタデータ付きで書き出すか、この撮影のものでなければ `--allow-undated` を付けてください。

**Lightroom のカタログは変わりますか？** いいえ。移動した写真は Lightroom で見つからないと表示されますが、`--undo` で戻せます。

**星やカラーラベルは考慮されますか？** いいえ。書き出した JPG があるかどうかだけで判断します。

## その他の無料ツール

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ja.md): SD カードを 2 台のドライブにコピーし、全ファイルを検証
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ja.md): Lightroom Classic で露出とホワイトバランスを一括調整。自分の編集から学習
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ja.md): 納品済みの JPG 写真を約 3 分の 1 に縮小。元に戻せます
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ja.md): Android スマホの写真を USB で PC にコピーして検証
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ja.md): ADB で Android の不要アプリを無効化。root 不要、元に戻せます
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ja.md): root 化した LG webOS テレビのメモリを解放
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ja.md): 海外ラジオを PC で文字起こし。Claude 用 MCP サーバー付き
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ja.md): WordPress の固定ページと投稿の履歴を Git に保存

## 協力する

カメラの機種、RAW の形式、表示されたメッセージを [issue](../../issues) でお知らせください。お客様の写真や、ファイルの一覧が入った `_raw_cleanup.csv` は投稿しないでください。

質問やアイデアは [Discussions](../../discussions) へどうぞ。

## ライセンス

[PolyForm Noncommercial 1.0.0](LICENSE)。 ご自身が有償で請け負う写真や動画の仕事も含め、無料で使えます。販売、サービスとしての提供、商用製品への組み込みを希望する場合は、事前に [issue](../../issues) でお問い合わせください。 Adobe, Nikon, Canon, Sony, ExifTool とは関係のない独立したプロジェクトです。自己責任でご使用ください。

バナーの写真 2 点（[メイン写真](https://pixabay.com/photos/analog-background-black-camera-214500/)、[親指を立てた手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)）は Pixabay のもので、[Pixabay コンテンツライセンス](https://pixabay.com/service/license-summary/)が適用されます。
