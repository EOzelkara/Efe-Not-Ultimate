<h1 align="center">not. Jarvis</h1>

<p align="center">Notizen, Kanban, Kalender, Gewohnheiten und Finanzen in einem Fenster.</p>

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

not. Jarvis (Efe-Not-Ultimate) ist eine Desktop-App für Produktivität, geschrieben mit Python und CustomTkinter. Die Daten bleiben in einer SQLite-Datenbank auf dem eigenen Computer.

## Funktionen

- **Notizen:** Ordner, Suche, Fett- und Kursivschrift, Export als `.txt`.
- **Kanban:** Spalten für offen, in Arbeit und erledigt.
- **Kalender:** Monatsansicht mit Terminen pro Tag.
- **Gewohnheiten und Finanzen:** tägliche Gewohnheiten, Einnahmen, Ausgaben und Kontostand.
- **Diagramme:** Balken-, Kreis-, Ring- und Liniendiagramme ohne Diagrammbibliothek.
- **Fokus und Stimme:** Pomodoro-Timer mit 25 Minuten und Vorlesen von Notizen.
- **Sicherung und Design:** kopiert die Datenbank in einen gewählten Ordner; dunkles und helles Design.

## Installation

Benötigt Python 3.

```bash
git clone https://github.com/EOzelkara/Efe-Not-Ultimate.git
cd Efe-Not-Ultimate
python -m pip install -r requirements.txt
```

## Verwendung

App starten. Die Datenbank `jarvis_os_v8.db` wird in dem Ordner angelegt, aus dem die App gestartet wird.

```bash
python app.py
```

Für ein Diagramm in der Notizansicht **Jarvis Render** drücken und pro Zeile ein Paar `Name, Wert` eingeben. Der Ordner **Gizli Kasa** (Tresor) öffnet sich nur, wenn vor dem Start ein Passwort gesetzt wurde, zum Beispiel in PowerShell: `$env:JARVIS_KASA_SIFRESI = "..."`.

## Projektstruktur

```text
app.py
requirements.txt
docs/
```

## Bekannte Einschränkungen

- **Der Tresor verschlüsselt nichts:** Das Passwort begrenzt nur den Zugriff in der Oberfläche. Keine Passwörter oder andere sensible Daten darin ablegen.
- Die Oberfläche ist auf Türkisch.
- Es gibt noch keine automatischen Tests.

## Mitwirkung und Quellen

Erstellt von Efe. Bei der Vorbereitung des Projekts und der Dokumentation wurden KI-Werkzeuge verwendet.

## Lizenz

Veröffentlicht unter der [MIT-Lizenz](LICENSE).

---

<sub>Diese Übersetzung wurde maschinell erstellt.</sub>
