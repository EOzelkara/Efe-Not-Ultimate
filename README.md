<h1 align="center">not. Jarvis</h1>

<p align="center">Notes, kanban, calendar, habits and finance in one desktop window.</p>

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

not. Jarvis (Efe-Not-Ultimate) is a desktop productivity app built with Python and CustomTkinter. Your data stays on your computer in a SQLite database.

## Features

- **Notes:** folders, search, bold and italic highlighting, export to `.txt`.
- **Kanban:** to do, in progress and done columns.
- **Calendar:** monthly view with events for each day.
- **Habits and finance:** daily habit tracking, income, expenses and balance.
- **Charts:** bar, pie, doughnut and line charts drawn without a chart library.
- **Focus and voice:** 25-minute Pomodoro timer and notes read aloud.
- **Backup and themes:** copies the database to a folder you choose, with dark and light themes.

## Installation

Requires Python 3.

```bash
git clone https://github.com/EOzelkara/Efe-Not-Ultimate.git
cd Efe-Not-Ultimate
python -m pip install -r requirements.txt
```

## Usage

Start the app. It creates its database, `jarvis_os_v8.db`, in the folder you run it from.

```bash
python app.py
```

To draw a chart, press **Jarvis Render** on the notes screen and write one `name, value` pair per line. The **Gizli Kasa** (vault) folder opens only if you set a password before starting the app, for example in PowerShell: `$env:JARVIS_KASA_SIFRESI = "..."`.

## Project structure

```text
app.py
requirements.txt
docs/
```

## Known limitations

- **The vault does not encrypt anything:** its password only limits access in the interface. Do not keep passwords or other sensitive data there.
- The interface is in Turkish.
- There are no automated tests yet.

## Credits

Made by Efe. AI tools were used while preparing the project and its documentation.

## License

Released under the [MIT License](LICENSE).
