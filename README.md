# not. Jarvis (Efe-Not-Ultimate): Python ile masaüstü not ve üretkenlik uygulaması

not. Jarvis; not alma, kanban panosu, ajanda, alışkanlık takibi ve gelir-gider kaydını tek pencerede toplayan Türkçe bir masaüstü uygulamasıdır. Python ve CustomTkinter ile yazılmıştır, verileri bilgisayarınızdaki SQLite veritabanında saklar.

> **English:** A Turkish-language desktop productivity app built with Python, CustomTkinter and SQLite. It combines notes, kanban, calendar, habits and personal finance.

![Not listesi ve not düzenleyici](docs/notlar.png)

## Özellikler

- **Notlar:** Klasörler, arama, kalın ve italik vurgu, `.txt` olarak dışa aktarma
- **Kanban:** Yapılacak, Yapılıyor ve Bitti sütunları; görevler ok düğmeleriyle taşınır
- **Ajanda:** Aylık takvim ve güne bağlı etkinlikler
- **Alışkanlık takibi:** Günlük işaretleme
- **Finans:** Gelir ve gider kaydı, güncel bakiye
- **Grafikler:** Harici grafik kütüphanesi olmadan çizilen sütun, pasta, halka ve çizgi grafikler
- **Sesli okuma:** Notları `pyttsx3` ile seslendirme
- **Odak modu:** 25 dakikalık Pomodoro sayacı
- **Yedekleme:** Veritabanını seçtiğiniz klasöre kopyalama
- **Tema:** Koyu ve açık görünüm

![Kanban panosu](docs/kanban.png)

## Kurulum

Python 3 gerekir.

```bash
git clone https://github.com/EOzelkara/Efe-Not-Ultimate.git
cd Efe-Not-Ultimate
pip install -r requirements.txt
python app.py
```

Veritabanı (`jarvis_os_v8.db`) ilk açılışta, uygulamayı çalıştırdığınız klasörde otomatik oluşturulur.

## Grafik oluşturma

Not ekranındaki **Jarvis Render** düğmesine basın ve her satıra bir `isim, değer` çifti yazın:

```text
Ocak, 120
Şubat, 95
Mart, 140
```

## Güvenlik notu

**Gizli Kasa** klasörünün şifresi `JARVIS_KASA_SIFRESI` ortam değişkeninden okunur. Değişken tanımlı değilse klasör açılmaz. PowerShell örneği:

```powershell
$env:JARVIS_KASA_SIFRESI = "kendi-sifreniz"
python app.py
```

Bu şifre yalnızca arayüzde erişimi sınırlar. Notlar veritabanında şifrelenmeden saklanır. Parola veya başka hassas bilgileri burada tutmayın.

## Kullanılan teknolojiler

Python, CustomTkinter, SQLite, pyttsx3
