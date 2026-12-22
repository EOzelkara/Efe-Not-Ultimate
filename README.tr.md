<h1 align="center">not. Jarvis</h1>

<p align="center">Not, kanban, ajanda, alışkanlık ve finans takibi tek pencerede.</p>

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

not. Jarvis (Efe-Not-Ultimate), Python ve CustomTkinter ile yazılmış bir masaüstü üretkenlik uygulamasıdır. Verilerin bilgisayarındaki SQLite veritabanında kalır.

## Özellikler

- **Notlar:** klasörler, arama, kalın ve italik vurgu, `.txt` olarak dışa aktarma.
- **Kanban:** Yapılacak, Yapılıyor ve Bitti sütunları.
- **Ajanda:** aylık takvim ve güne bağlı etkinlikler.
- **Alışkanlık ve finans:** günlük alışkanlık takibi, gelir, gider ve bakiye.
- **Grafikler:** grafik kütüphanesi olmadan çizilen sütun, pasta, halka ve çizgi grafikler.
- **Odak ve ses:** 25 dakikalık Pomodoro sayacı ve notları sesli okuma.
- **Yedek ve tema:** veritabanını seçtiğin klasöre kopyalar; koyu ve açık tema.

## Kurulum

Python 3 gerekir.

```bash
git clone https://github.com/EOzelkara/Efe-Not-Ultimate.git
cd Efe-Not-Ultimate
python -m pip install -r requirements.txt
```

## Kullanım

Uygulamayı başlat. Veritabanı `jarvis_os_v8.db`, uygulamayı çalıştırdığın klasörde oluşturulur.

```bash
python app.py
```

Grafik çizmek için not ekranında **Jarvis Render** düğmesine bas ve her satıra bir `isim, değer` çifti yaz. **Gizli Kasa** klasörü yalnızca uygulamayı başlatmadan önce şifre tanımlarsan açılır. PowerShell örneği: `$env:JARVIS_KASA_SIFRESI = "..."`.

## Proje yapısı

```text
app.py
requirements.txt
docs/
```

## Bilinen sınırlar

- **Gizli Kasa şifreleme yapmaz:** şifresi yalnızca arayüzde erişimi sınırlar. Parola veya başka hassas bilgileri burada tutma.
- Arayüz Türkçedir.
- Henüz otomatik test yok.

## Katkılar ve kaynaklar

Efe tarafından yapıldı. Projenin ve belgelerin hazırlanmasında yapay zekâ araçlarından yararlanıldı.

## Lisans

Bu proje [MIT Lisansı](LICENSE) ile yayınlanır.
