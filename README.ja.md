<h1 align="center">not. Jarvis</h1>

<p align="center">メモ、カンバン、カレンダー、習慣、家計を一つの画面に。</p>

<p align="center">
  <a href="README.md">🇺🇸 English</a> |
  <a href="README.tr.md">🇹🇷 Türkçe</a> |
  <a href="README.de.md">🇩🇪 Deutsch</a> |
  <a href="README.es.md">🇪🇸 Español</a> |
  <a href="README.ja.md">🇯🇵 日本語</a> |
  <a href="README.ar.md">🇸🇦 العربية</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-yellow?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.x">
  <img src="https://img.shields.io/badge/CustomTkinter-desktop-blue?style=for-the-badge" alt="CustomTkinter desktop app">
  <img src="https://img.shields.io/badge/SQLite-local%20data-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="Local SQLite data">
  <img src="https://img.shields.io/badge/interface-Turkish-purple?style=for-the-badge" alt="Interface language: Turkish">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="MIT License"></a>
</p>

<p align="center">
  <img src="docs/notlar.png" alt="not. Jarvis notes screen" width="800">
  <img src="docs/kanban.png" alt="not. Jarvis kanban board" width="800">
</p>

not. Jarvis（Efe-Not-Ultimate）は、Python と CustomTkinter で作られたデスクトップ向け生産性アプリです。データは自分のパソコンの SQLite データベースに保存されます。

## 機能

- **メモ：** フォルダー、検索、太字と斜体、`.txt` への書き出し。
- **カンバン：** 未着手、進行中、完了の列。
- **カレンダー：** 月表示と日ごとの予定。
- **習慣と家計：** 毎日の習慣記録、収入、支出、残高。
- **グラフ：** グラフ用ライブラリを使わずに描く棒、円、ドーナツ、折れ線グラフ。
- **集中と音声：** 25 分のポモドーロタイマーとメモの読み上げ。
- **バックアップとテーマ：** 選んだフォルダーにデータベースをコピー。ダークとライトのテーマ。

## インストール

Python 3 が必要です。

```bash
git clone https://github.com/EOzelkara/Efe-Not-Ultimate.git
cd Efe-Not-Ultimate
python -m pip install -r requirements.txt
```

## 使い方

アプリを起動します。データベース `jarvis_os_v8.db` は、起動したフォルダーに作成されます。

```bash
python app.py
```

グラフを描くには、メモ画面で **Jarvis Render** を押し、1 行に 1 組ずつ `名前, 値` を入力します。**Gizli Kasa**（金庫）フォルダーは、起動前にパスワードを設定した場合のみ開きます。PowerShell の例：`$env:JARVIS_KASA_SIFRESI = "..."`

## プロジェクト構成

```text
app.py
requirements.txt
docs/
```

## 既知の制限

- **金庫は暗号化されません：** パスワードは画面上のアクセスを制限するだけです。パスワードなどの機密情報を保存しないでください。
- 画面はトルコ語です。
- 自動テストはまだありません。

## クレジット

制作：Efe。プロジェクトとドキュメントの準備に AI ツールを使用しました。

## ライセンス

[MIT ライセンス](LICENSE)で公開しています。

---

<sub>この翻訳は機械翻訳です。</sub>
