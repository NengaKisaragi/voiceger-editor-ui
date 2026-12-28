# voiceger-editor-ui

[Voiceger Editor](https://github.com/sayosomi/voiceger-editor)（作者：sayosomi 氏）を同梱し，エンジンにして動く，**ブラウザ用の非公式UI** です。
セリフを入力して複数テイクを生成し，聴き比べて気に入ったものを保存できます。

> [!CAUTION]
> ## ⚠ ご利用の前に必ずお読みください（必読）
>
> このリポジトリに入っているのは **UIと，同梱の Voiceger Editor のコードだけ** です。Voiceger本体・モデル・参照音声・生成音声は含まれていません。
> 音声の生成には [Voiceger](https://github.com/zunzun999/voiceger_v2) が必要です。Voiceger と Voiceger Editor には，**それぞれのライセンス・利用規約がそのまま適用されます。**
>
> - **Voicegerで生成した音声には [Voicegerずんだもん音源利用規約](https://zunko.jp/con_ongen_kiyaku.html) が適用されます。**
>   利用前に必ず全文を読み，内容に同意できる場合のみ使用してください。
> - 生成音声を公開・利用する際は，規約に従い **所定のクレジット表記** を行ってください。
>   表記例（Voiceger Editor の README より）：`Voicegerずんだもん` / `Voiceger:Zundamon`
> - Voiceger本体が利用しているOSS（GPT-SoVITS など）やモデルのライセンスは，[Voicegerの README](https://github.com/zunzun999/voiceger_v2#license-information) を参照してください。
> - Voiceger Editor の注意事項は [Voiceger Editor の README](https://github.com/sayosomi/voiceger-editor) と [THIRD_PARTY_NOTICES.md](licenses/voiceger-editor/THIRD_PARTY_NOTICES.md) を参照してください。
> - **このUIと Voiceger Editor のライセンス（どちらもMIT）は，それぞれのコードにのみ適用されます。** 生成音声，Voiceger，モデル，参照音声，キャラクター・名称・商標など，第三者の権利について何の許諾も与えるものではありません。
> - このUIは非公式のものです。Voiceger・Voiceger Editor・東北ずん子・ずんだもんプロジェクトの公式とは関係ありません。
> - 規約への同意が自動で行われることはありません。初回セットアップ（下記）で，規約を読んだうえで **あなた自身が `agree` と入力した場合のみ** 同意が記録されます。

---

## 必要なもの

| もの | 備考 |
| --- | --- |
| [Voiceger (voiceger_v2)](https://github.com/zunzun999/voiceger_v2) | 公式の手順でインストール。Python 3.9 の仮想環境（`.venv`）を作っておく |

> [!NOTE]
> **Voiceger はこのリポジトリに含まれていません。** 公式の手順で各自インストールしてください。
> Voiceger Editor **0.2.0** は `voiceger_editor/` に同梱しているので，別に入れる必要はありません。Voicegerの仮想環境に別の版が入っていても，このUIは同梱の版を使います。

動作確認は **Linux（Ubuntu / CUDA）+ 同梱の Voiceger Editor 0.2.0** でのみ行っています。
Windows / macOS 用の起動ファイルも用意していますが，実機での確認はしていません。
macOS では CUDA が使えないため，合成は遅くなります（Voiceger側の制約です）。

## かんたんスタート

Voiceger のインストールが済んでいれば，あとはダブルクリックだけです。

| | 初回セットアップ（1回だけ） | 起動 |
| --- | --- | --- |
| **Windows** | `setup.bat` をダブルクリック | `start-ui.bat` をダブルクリック |
| **macOS** | `setup.command` をダブルクリック※ | `start-ui.command` をダブルクリック※ |
| **Linux** | `./setup.sh` | `./start-ui.sh` |

※ macOS で初めて開くときに「開発元を確認できません」と出た場合は，ファイルを右クリック →「開く」で実行できます。実行権限がないと言われたら，ターミナルで `chmod +x setup.command start-ui.command setup.sh start-ui.sh` を一度実行してください。

初回セットアップでは，次のことを自動で行います。

1. 必要なライブラリのインストール（`requirements.txt`，Voiceger の仮想環境へ）
2. 環境チェック
3. 利用規約の案内（規約を読んだうえで `agree` と入力した場合のみ同意を記録）

セットアップが終わったら，起動のファイルをダブルクリックすると，ブラウザでUIが開きます。
Voiceger が見つからないと言われた場合は，下の「2. このリポジトリを置く」を確認してください。

> macOS / Windows 用のスクリプトは，作者が実機で試せていません（Linux のみ確認済み）。動かなかったら Issue で教えてください。

---

## 手動でセットアップする場合

上のスクリプトを使わず，手でやる場合の手順です。

### 1. Voiceger をインストール

[Voiceger の README](https://github.com/zunzun999/voiceger_v2) に従ってインストールします。

### 2. このリポジトリを置く

どこに置いても構いません。Voicegerと同じ階層に置くと，自動でVoicegerを見つけます。

```
voiceger_v2/              ← Voiceger（各自インストール）
  └ .venv/                ← ここに必要なライブラリを入れる（手順3）
voiceger-editor-ui/       ← このリポジトリ
  └ voiceger_editor/      ← 同梱の Voiceger Editor
```

別の場所にある場合は，環境変数 `VOICEGER_ROOT` でVoicegerのフォルダを指定してください（未指定の場合は `../voiceger_v2` → `~/voiceger_v2` の順に探します）。

設定・ユーザー辞書・規約同意の記録は，Voiceger Editor の標準の保存場所（Linux：`~/.config/voiceger-editor/`，macOS：`~/Library/Application Support/voiceger-editor/`，Windows：ユーザーの AppData 内）がそのまま使われます。TUI版と共通なので，このUI用に別のフォルダを用意する必要はありません。

### 3. ライブラリを入れて確認する

このリポジトリのフォルダで実行します。

macOS / Linux：

```bash
export VOICEGER_ROOT="$HOME/voiceger_v2"
source "$VOICEGER_ROOT/.venv/bin/activate"
python -m pip install -r requirements.txt
python editor.py --check
```

Windows PowerShell：

```powershell
$env:VOICEGER_ROOT = "$HOME\voiceger_v2"
& "$env:VOICEGER_ROOT\.venv\Scripts\Activate.ps1"
python -m pip install -r requirements.txt
python editor.py --check
```

### 4. 利用規約を確認して同意する（初回のみ）

[Voicegerずんだもん音源利用規約](https://zunko.jp/con_ongen_kiyaku.html) を読み，同意する場合は次を実行します（または `python editor.py` を一度起動して画面の案内に従う）。

```bash
python editor.py --accept-voiceger-terms
```

同意が記録されていないと，このUIは音声を生成しません。

## 起動

| OS | 方法 |
| --- | --- |
| Windows | `start-ui.bat` をダブルクリック |
| macOS | `start-ui.command` をダブルクリック（またはターミナルで `./start-ui.sh`） |
| Linux | ターミナルで `./start-ui.sh` |

ブラウザで http://127.0.0.1:8610 が開きます。終了は，開いた黒い画面（ターミナル）を閉じるか `Ctrl+C`。

| オプション | 内容 |
| --- | --- |
| `--port 8700` | ポート番号を変更 |
| `--no-browser` | ブラウザを自動で開かない |
| `--output-dir フォルダ` | 保存先を変更（標準は `output/`） |
| `--host 0.0.0.0` | LAN内の他の端末からも開けるようにする（信頼できるネットワークでのみ） |

`VOICEGER_ROOT/env.sh` があれば起動時に読み込みます（GPU指定など，マシンごとの設定用。任意）。

## 使い方

1. セリフを入力 → スタイル・速さ・テイク数（最大20）を選ぶ → **▶ 生成**（`Ctrl+Enter`）
2. 候補テイクを `↑` `↓` / 数字キー / クリックで聴き比べ。`Space` で再生・停止
3. `Enter` か「保存」で保存（保存先は，このフォルダ直下の `output/`。保存するとフルパスが表示されます）
4. 読みがおかしいときは「読み・アクセント編集」→「読みを取得」で直してから生成（日本語の文のみ）

保存先は，このUIのフォルダ直下の `output/` です（`--output-dir` か環境変数 `VOICEGER_UI_OUTPUT_DIR` で変更できます）。
保存形式（wav / flac / mp3）やファイル名テンプレートは Voiceger Editor（TUI）の設定と共通で，TUI（Voicegerの仮想環境で `python editor.py`）の設定画面で変更できます。
初回の生成はモデルの読み込みのため時間がかかります。

## パラパラ漫画（おまけ）

右上のキャラクターは `frames/` フォルダの画像をファイル名順に1コマずつ表示します（png / gif / webp / jpg）。

```
frames/01.png
frames/02.png
frames/03.png ...
```

画像を追加したらブラウザを再読み込みしてください。「コマ速度」で速さを変えられ，音声の再生中は倍速になります。

## 構成

```
server.py        FastAPI サーバー（同梱の Voiceger Editor を import して合成）
editor.py        同梱の Voiceger Editor のコマンド（TUI・環境チェック・規約の同意）
voiceger_editor/ 同梱の Voiceger Editor 0.2.0（無改変）
licenses/        同梱物のライセンス
static/          画面（HTML / CSS / JS，ビルド不要）
frames/          パラパラ漫画のコマ画像
start-ui.sh / .command  macOS / Linux 用の起動（.command は macOS のダブルクリック用）
start-ui.bat     Windows 用の起動
setup.*          初回セットアップ（setup.py を各OS用に呼び出す）
```

Voiceger Editor の VOICEVOX互換API も `http://127.0.0.1:8610/engine/` 以下でそのまま使えます。

## 同梱の Voiceger Editor

`voiceger_editor/` は，sayosomi 氏の [Voiceger Editor](https://github.com/sayosomi/voiceger-editor) [v0.2.0](https://github.com/sayosomi/voiceger-editor/tree/v0.2.0) を，手を加えずに入れたものです。

新しい版にするときは，次の順で行います。

1. `voiceger_editor/` を，新しい版の同じフォルダと丸ごと入れ替える（中のコードは直接直さない）
2. `licenses/voiceger-editor/` の2つのファイルも，新しい版のものにする
3. `requirements.txt` を，新しい版の `pyproject.toml` に合わせる
4. この README の版番号を直し，読みの取得・生成・保存を確かめる

このUIは Voiceger Editor の内部モジュールを直接呼び出しているので，版が変わると動かなくなることがあります。

## ライセンス

- UIのコード：[MIT License](LICENSE)（Copyright (c) 2026 Nenga Kisaragi）
- `voiceger_editor/`：[MIT License](licenses/voiceger-editor/LICENSE)（Copyright (c) 2026 sayosomi）。依存ライブラリなどは [THIRD_PARTY_NOTICES.md](licenses/voiceger-editor/THIRD_PARTY_NOTICES.md) を参照

上記「ご利用の前に必ずお読みください」のとおり，生成音声や Voiceger・モデル等には各権利者のライセンス・利用規約が適用されます。
