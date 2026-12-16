# Z Process Community

[中文](README.md) · [English](EN.md)

## Z Process とは

**Z Process は、パソコンにインストールして使うモジュール式の写真編集ソフトです。** マスク、階調、トーンカーブ、色調整、書き出しは本体に備わっています。野鳥を撮る方は被写体の検出や羽毛の細部を引き出すモジュールを、星空を撮る方は複数の写真を位置合わせして重ねるモジュールを追加できます。

**ここは Z Process Community です。** 写真を撮る人と開発者が編集方法を共有し、モジュールを一緒に作る場所です。ノイズ低減、色調整、書き出しなどの手順を順番に保存したものがワークフローです。自分の写真に合わせて変更できます。

| やりたいこと | 入口 |
| --- | --- |
| 写真を編集する | [本体の使い方](#use) · [現行版の機能](#version) |
| レシピを探す | [高感度ノイズ低減](workflows/high-iso-clean.json) · [柔らかなフィルム調](workflows/soft-film.json) · [実行方法](#recipes) |
| ツールを開発する | [モジュール一覧](#modules) · [API](API.md) · [サンプル](hello_pack) |

**[Windows 版をダウンロード](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/ZProcess-1.7.0-win.3-x64.zip)**　·　**[macOS 版をダウンロード](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/ZProcess-1.7.0-macOS-arm64.zip)**

新しいモジュールは現行版で動作を確認してからベータ版を提案します。同じ版を作者以外の一人が使って成功を報告すると、正式採用の審査に進めます。標準画面への追加は採用後に検討します。

## Z Process を作る理由

名前の由来は *The Process* です。シャッターを切ってから、最後の一枚を選ぶまで。その過程には、撮った人にしか決められないことがいくつもあります。

複雑な操作が表現の妨げになるとき、同じような場面でほかの人がどう仕上げたかがヒントになります。写真を撮る人同士で手順を共有し、それぞれの一枚に合わせて調整できるようにしたいと考えています。

<a id="use"></a>

## Z Process の使い方

| **[Windows 版をダウンロード](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/ZProcess-1.7.0-win.3-x64.zip)** | **[macOS 版をダウンロード](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/ZProcess-1.7.0-macOS-arm64.zip)** |
| --- | --- |
| x64 · win.3 | Apple Silicon · macOS 14+ |
| ポートレート・野鳥の静止画・モデル2種 | ポートレート・風景・野鳥・星空・AI モデル |
| `安装全部模块.cmd` → `Z Process 工作站.exe` | `安装全部模块.command` → `Z Process Workstation 预览.app` |

ZIP をすべて展開し、初回はインストーラーをダブルクリックしてから本体を開きます。どちらも Python 同梱で、GitHub へのログインや開発環境の準備は不要です。

Windows 版は実機検証前です。[WebView2](https://developer.microsoft.com/en-us/microsoft-edge/webview2/#download) がない場合は既定のブラウザーで開きます。Mac 版は未公証のため、起動がブロックされる場合があります。 [SHA256SUMS](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/SHA256SUMS)

写真を読み込み、撮影ジャンルまたは基本ツールを選びます。階調、色、マスクを調整し、原画と比較して JPEG または 16 ビット TIFF で書き出します。

- **個別導入と更新**　本体を導入し、モジュール画面から対応する .zpm ファイルを選びます。再起動後にバージョンを確認し、旧版は保管してください。
- **ローカル AI への依頼**　SHA256SUMS と互換性を確認し、選んだパックのみ導入します。ダウングレードや写真の送信はせず、再起動後に有効な版を確認します。

<a id="recipes"></a>

### レシピの利用

<details>
<summary>開発者向け · コマンドでレシピを実行する場合は別途 Python 3 が必要です</summary>

[コミュニティの ZIP](https://github.com/ryugen1221/z-process-community/archive/refs/heads/main.zip) を解凍して本体を起動します。解凍先でレシピを検証し、別のファイルに書き出します。photo.jpg は手元の写真のパスに置き換えてください。

```sh
python3 run.py workflows/soft-film.json
python3 run.py workflows/soft-film.json --out exports photo.jpg
```

Windows では `python3` の代わりに `py` を使えます。

[レシピ](workflows)のダウンロードや手元での変更に申請は不要です。実行には別途対応するワークステーションが必要です。起動後に `python3 clients/zp_client.py tools` で機能を確認できます。[API の例](API.md) · [サンプルモジュール](hello_pack)

</details>

<a id="version"></a>

## 現行版 · Z Process 1.7.0

**Mac**　本体、撮影用パック 4 種、追加モデルパック 1 種。ポートレート 1.1.0 はほくろの軽減と眼鏡の色かぶり補正に対応。風景、野鳥、星空は 1.0.1 です。

**Windows x64 · win.3**　本体、ポートレート、野鳥の静止画、モデルパック 2 種。風景と星空は含まれません。クロスチェック済みで、Windows 実機での確認はこれからです。

画面左上の署名をクリックすると言語を切り替えられます。見出しにカーソルを合わせるか、キーボードでフォーカスすると説明が表示されます。

| 構成要素 | 既存の機能を見る | 1.7.0 の新機能 | 今後の開発項目 |
|---|---|---|---|
| 本体 | [マスク、トーンカーブ、色調整、ノイズ低減、プレビュー、書き出し](roadmap/ja/platform.md) | 撮影用パックがなくても本体だけで編集・書き出しが可能に | 自動翻訳とツールの共通化 |
| ポートレート | [顔の検出、唇の色の調整](roadmap/ja/portrait.md) | 人物向けワークフローを単独で導入可能に | その場の光を生かした人物写真 |
| 風景 | [モノクロプリセット、グレースケール出力](roadmap/ja/landscape.md) | モノクロ処理を独立したステップとして追加可能に | 路面の映り込みと車のライトの分離 |
| 野鳥 | [検出・超解像モデル、本体のノイズ低減](roadmap/ja/birds.md) | 野鳥パックを単独で導入し、本体のノイズ低減を利用可能に | 背景のノイズを抑えながら羽毛の細部を残す方法 |
| 星空 | [解析、スタッキング、16 ビット出力、処理記録](roadmap/ja/astro.md) | 野鳥パックなしで星空の解析と合成が可能に | 淡い星と地上の風景の両立 |
| AI モデル | [SCUNet によるノイズ低減、SwinIR による超解像](roadmap/ja/models.md) | ノイズ低減・超解像モデルを本体から分離し、必要に応じて導入可能に | 場面ごとの細部の残り方の比較 |

<a id="modules"></a>

## 開発目次

各項目から実装済みの機能、開発状況、目標と具体的な活用例を確認できます。

1. [ワークステーション](roadmap/ja/platform.md) · UI、アニメーション、パック管理と連携
   - [シンプルモード · ワンクリック補正](roadmap/ja/simple.md) · 開発予定
2. [AI モデルとアルゴリズム](roadmap/ja/models.md) · ノイズ低減、超解像、マスクと部分補正
3. [色づくりと共通の調整パネル](roadmap/ja/color.md) · 開発予定
4. **撮影ジャンル**
   - [ポートレート](roadmap/ja/portrait.md) · 周囲の風景を生かした人物写真、室内、顔のアップ
   - [風景](roadmap/ja/landscape.md) · 都市夜景、極地の雪景色、山岳の遠景
   - [野鳥](roadmap/ja/birds.md) · 止まり木の鳥、林の中の望遠撮影
   - [星空](roadmap/ja/astro.md) · 広角の星野写真、星景写真

### クレジットと制作のルール

- 色調整レシピの公開には作者名が必須です。ハンドルネームも使えます。改変時は原作者と出典を残し、改変者名を添えてください。
- 大分類の趣旨文は最初の開発者だけが執筆し、確定後は原文を変更しません。新しい手順は署名を添えて追記できます。
- 各撮影シーンの開発者はひと言を添え、メニューを設計できます。戻る・取り消し・書き出しを共通にしたシーン別の画面設計は、現在提案段階です。

## シャッターを切った、あの瞬間

とても気に入っているのに、ずっとハードディスクに眠ったままの一枚はありませんか。雨の夜にともる明かりかもしれませんし、家の近くで過ごした、なんでもない午後かもしれません。

あの日、あなたの目に世界はどう映っていたのでしょうか。

## どんな形で参加してみたいですか

その日の気分で選んでください。元の写真を添えずに、[いつもの言葉でひと言](https://github.com/ryugen1221/z-process-community/issues/new?template=blank)いただくだけでも助かります。

- **写真を撮る方**　残したかったものや、仕上げで迷ったところを聞かせてください。
- **試すのが好きな方**　レシピを変えてみて、どの調整で記憶の中の光に近づいたか教えてください。
- **開発に携わる方**　[hello_pack](https://github.com/ryugen1221/z-process-community/tree/main/hello_pack) に処理を一つ加えて別の写真で試すほか、不具合の再現や翻訳の見直しも歓迎します。
- **新しい表現を探す方**　「路面の反射だけ調整したい」という声をきっかけに、街を撮る仲間と雨の夜の仕上げ方を考えてみませんか。

## テストと公開

新機能と従来の操作を実機で確認したら、手順、結果、元に戻す方法を添えてベータ版を提案できます。同じ版を作者以外の一人が実際に使い、成功を報告した後、担当者が正式採用を審査します。標準画面への追加はその後です。写真の提出は不要です。[提案と検証](https://github.com/ryugen1221/z-process-community/issues)。
