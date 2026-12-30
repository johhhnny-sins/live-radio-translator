# Live Radio Translator：海外ラジオを PC でリアルタイムに文字起こし、Claude 用 MCP サーバー付き

![携帯トランジスタラジオと、その後ろの Live Radio Translator の文字](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · **日本語** · [한국어](README.ko.md) · [Română](README.ro.md)

Live Radio Translator は、インターネットラジオを聞き取り、お使いのパソコン上の Whisper で文字にします。英語への翻訳は単体でできます。Claude と組み合わせると、直近の数分間に何が話されたかを自分の言語で質問できます。

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-17695D?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="チップを送る" height="46"></a>
</p>

**選ぶ理由**

- **ライブラジオ専用**：ストリームのアドレスを渡すだけで始まります
- **Claude に質問できる**：直前の数分間に何が話されたかを聞けます
- **自分の PC で動く**：音声はその場で文字にし、音は保存しません

> [!NOTE]
> **初期バージョン (0.1) です。** 音声認識には誤りがあります。特に人名、数字、音楽が流れている場面は苦手です。緊急情報や公式情報の確認には使わないでください。

![デモ: Live Radio Translator](images/demo.gif)

## テスト状況

| 環境 | 結果 |
| --- | --- |
| フランス語のニュース局、`small` モデル、CPU のみ | フランス語の文字起こしと、意味の通る英訳が得られました |
| MCP サーバー（テスト用クライアント） | 文字起こしを取得できました |
| Claude Desktop、サウンドカードからの音声入力、ほかの言語 | 未テスト |

## できること

- mp3、aac、m3u8 の配信に接続し、途切れたらつなぎ直します。
- 言語を自動で判別します。`--language` で指定することもできます。
- 15 秒ごとに、時刻付きで文字を表示します。
- 直近の数分間の文字を返す `radio_transcript` というツールを Claude に提供します。

## 必要なもの

| 項目 | 必須 | 入手方法 |
| --- | --- | --- |
| Windows, macOS, Linux | はい | Windows 11 でテスト済み |
| uv | はい | `winget install astral-sh.uv`。Python と必要なパッケージも用意されます。 |
| Git | はい | `winget install Git.Git` |
| Whisper モデル | はい | 初回起動時にダウンロード。`small` は約 0.5 GB |
| インターネット接続 | はい | ラジオの受信に使用 |
| Claude Code または Claude Desktop | 任意 | 質問や、英語以外への翻訳に使用 |

## クイックスタート

![3 つの手順：配信、聞き取り、翻訳](images/steps.png)

1. 上のコマンドで uv をインストールし、新しいターミナルを開きます。
2. ウェブページではなく**配信**のアドレスを探します。多くは `.mp3`、`.aac`、`.m3u8` で終わります。
3. 下の最初のコマンドを実行し、モデルのダウンロードを待ちます。
4. 英語に翻訳するには `--english` を付けます。ほかの言語の場合は、最後のコマンドで Claude Code に接続し、「直近 10 分間にラジオで何が話された？」と質問してください。

## データを守る仕組み

- 音声はお使いのパソコンで処理され、保存されません。
- 文字はメモリ上にだけ残り、プログラムを閉じると消えます。
- Claude を使う場合、Claude が求めた文字は Claude に送信されます。
- 利用を許可された放送や音声だけを聞き、内容を転載しないでください。

## コマンドライン

```powershell
git clone https://github.com/johhhnny-sins/live-radio-translator
cd live-radio-translator
uv run radio.py --url https://example.com/live.mp3
uv run radio.py --url https://example.com/live.mp3 --english
uv run radio.py --url https://example.com/live.mp3 --language bg --model medium
uv run radio.py --devices
claude mcp add live-radio -- uv run "C:\path\to\radio.py" --url https://example.com/live.mp3 --mcp
```

モデルは速い順に `tiny`、`base`、`small`、`medium`、`large-v3` で、後のものほど正確です。文字は少なくとも 15 秒遅れて表示されます。

## Claude Code、Codex などの AI ツールで使う

[`AGENTS.md`](AGENTS.md) に、AI が安全に作業するための手順があります。クローンしたフォルダーでツールを開き、次の文を貼り付けてください。

> AGENTS.md を読んで、次のアドレスのラジオを開始してください。最初の数行が出たら、何について話しているか私の言語で教えてください：

## ほかのツールとの比較

| ツール | Windows での容量 |
|---|---|
| **Live Radio Translator** | **約 0.8 GB（パッケージとモデルを含む）** |
| [Buzz 1.4.5](https://github.com/chidiwilliams/buzz) | ダウンロード 2.7 GB、モデルは別 |
| [LocalVocal 0.6.2](https://github.com/locaal-ai/obs-localvocal) | ダウンロード 100 MB、OBS は別 |

2026 年 12 月 30 日に確認。Buzz にはウィンドウがあり、ファイルやマイクにも対応します。LocalVocal は OBS の字幕用です。このツールはライブラジオ専用で、Claude と接続できます。

ラジオ局から最初のテキストを得るまで、このツールは 6 手順、Buzz は 11～14 手順です（両方の公式ガイドで数えた結果）。

## よくある質問

**ラジオに追いつきません。** 小さいモデルを使ってください：`--model base`。

**文字が間違っています。** `--language` で言語を指定し、`--model medium` を試してください。

**自分の言語に翻訳できますか？** Whisper が翻訳できるのは英語だけです。ほかの言語へは Claude が翻訳できます。

**グラフィックボードは必要ですか？** いいえ、CPU で動きます。

## その他の無料ツール

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ja.md): SD カードを 2 台のドライブにコピーし、全ファイルを検証
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ja.md): Lightroom Classic で露出とホワイトバランスを一括調整。自分の編集から学習
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ja.md): 書き出していない RAW 写真を見つけて別フォルダーへ移動
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ja.md): 納品済みの JPG 写真を約 3 分の 1 に縮小。元に戻せます
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ja.md): Android スマホの写真を USB で PC にコピーして検証
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ja.md): ADB で Android の不要アプリを無効化。root 不要、元に戻せます
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ja.md): root 化した LG webOS テレビのメモリを解放
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ja.md): WordPress の固定ページと投稿の履歴を Git に保存

## 協力する

配信のアドレス、言語、表示されたメッセージを [issue](../../issues) でお知らせください。

質問やアイデアは [Discussions](../../discussions) へどうぞ。

## ライセンス

[PolyForm Noncommercial 1.0.0](LICENSE)。 非商用利用は無料です。商用利用は事前に [issue](../../issues) でご連絡ください。 OpenAI, Anthropic, RFI とは関係のない独立したプロジェクトです。自己責任でご使用ください。

バナーの写真 2 点（[メイン写真](https://pixabay.com/photos/transistor-radio-receiver-portable-2666935/)、[親指を立てた手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)）は Pixabay のもので、[Pixabay コンテンツライセンス](https://pixabay.com/service/license-summary/)が適用されます。
