<h1 align="center">not. Jarvis</h1>

<p align="center">Notas, kanban, calendario, hábitos y finanzas en una sola ventana.</p>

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

not. Jarvis (Efe-Not-Ultimate) es una aplicación de productividad para escritorio hecha con Python y CustomTkinter. Los datos se quedan en tu ordenador, en una base de datos SQLite.

## Funciones

- **Notas:** carpetas, búsqueda, negrita y cursiva, exportación a `.txt`.
- **Kanban:** columnas de pendiente, en curso y terminado.
- **Calendario:** vista mensual con eventos por día.
- **Hábitos y finanzas:** seguimiento diario, ingresos, gastos y saldo.
- **Gráficos:** barras, circular, anillo y líneas, sin biblioteca de gráficos.
- **Concentración y voz:** temporizador Pomodoro de 25 minutos y lectura de notas en voz alta.
- **Copia y temas:** copia la base de datos a la carpeta que elijas; tema oscuro y claro.

## Instalación

Requiere Python 3.

```bash
git clone https://github.com/EOzelkara/Efe-Not-Ultimate.git
cd Efe-Not-Ultimate
python -m pip install -r requirements.txt
```

## Uso

Inicia la aplicación. La base de datos `jarvis_os_v8.db` se crea en la carpeta desde la que la ejecutas.

```bash
python app.py
```

Para crear un gráfico, pulsa **Jarvis Render** en la pantalla de notas y escribe un par `nombre, valor` por línea. La carpeta **Gizli Kasa** (caja fuerte) solo se abre si defines una contraseña antes de iniciar la aplicación, por ejemplo en PowerShell: `$env:JARVIS_KASA_SIFRESI = "..."`.

## Estructura del proyecto

```text
app.py
requirements.txt
docs/
```

## Limitaciones conocidas

- **La caja fuerte no cifra nada:** la contraseña solo limita el acceso en la interfaz. No guardes ahí contraseñas ni otros datos sensibles.
- La interfaz está en turco.
- Todavía no hay pruebas automáticas.

## Créditos

Creado por Efe. Se usaron herramientas de IA al preparar el proyecto y su documentación.

## Licencia

Publicado bajo la [licencia MIT](LICENSE).

---

<sub>Esta traducción se hizo de forma automática.</sub>
