import customtkinter as ctk
import sqlite3
from datetime import datetime
import calendar
import tkinter.messagebox as messagebox
import tkinter.filedialog as filedialog
import tkinter.simpledialog as simpledialog
import math
import os
import shutil
import subprocess
import sys

# --- SESLİ OKUMA MOTORU KONTROLÜ --
try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False

# Okuma ayrı bir süreçte yapılır; "Durdur" süreci kapatınca ses hemen kesilir
SES_KODU = (
    "import sys, pyttsx3\n"
    "motor = pyttsx3.init()\n"
    "motor.setProperty('rate', 160)\n"
    "motor.say(sys.stdin.buffer.read().decode('utf-8'))\n"
    "motor.runAndWait()\n"
)

# ==============================================================================
# 1. DİL, SİSTEM DEĞİŞKENLERİ VE RENK PALETLERİ
# ==============================================================================
DIL_PAKETI = {
    "Türkçe": {
        "app_name": "not. Jarvis v8",
        "btn_notes": "📝 Notlar",
        "btn_kanban": "📋 Kanban",
        "btn_habits": "📈 Alışkanlık",
        "btn_calendar": "📅 Ajanda",
        "btn_finance": "💸 Finans",
        "folders": "📁 Klasörler",
        "f_all": "Tüm Notlar",
        "f_work": "İş Projeleri",
        "f_personal": "Kişisel",
        "f_ideas": "Fikir Çöplüğü",
        "f_secret": "🔒 Gizli Kasa",
        "search_ph": "🔍 Notlarda ara...",
        "title_ph": "Başlık Girin...",
        "settings": "⚙️ Ayarlar",
        "pomodoro": "🍅 Odak Modu",
        "start": "Başla",
        "stop": "Dur",
        "break": "Mola"
    }
}

# Arayüz renkleri: (açık tema, koyu tema). Dolgu renkleri açık renk düğme yazısıyla,
# "_metin" renkleri tema zeminlerinde en az 4.5:1 kontrast verir.
RENK = {
    "ana": ("#1b6397", "#1b6397"), "ana_uzeri": ("#154e78", "#154e78"),
    "basari": ("#156f3d", "#156f3d"), "basari_uzeri": ("#105730", "#105730"),
    "tehlike": ("#b03124", "#b03124"), "tehlike_uzeri": ("#8c271d", "#8c271d"),
    "uyari": ("#8a5300", "#8a5300"), "uyari_uzeri": ("#6e4200", "#6e4200"),
    "notr": ("#546364", "#546364"), "notr_uzeri": ("#424f50", "#424f50"),
    "vurgu": ("#7d3c98", "#7d3c98"), "vurgu_uzeri": ("#62307a", "#62307a"),
    "turuncu": ("#9c4a0a", "#9c4a0a"), "turuncu_uzeri": ("#7d3b08", "#7d3b08"),
    "ana_metin": ("#1b6397", "#5dade2"), "basari_metin": ("#156f3d", "#2ecc71"),
    "tehlike_metin": ("#b03124", "#ff7b6e"), "uyari_metin": ("#8a5300", "#f5a623"),
    "turuncu_metin": ("#9c4a0a", "#f0914a"), "soluk_metin": ("#555555", "#a8a8a8"),
    "gun": ("#ecf0f1", "#2c3e50"), "gun_uzeri": ("#cfd8dc", "#3b5268"), "gun_metin": ("#1a1a1a", "#DCE4EE"),
    "zemin_sol": ("#e0e0e0", "#181818"), "zemin_editor": ("#f9f9f9", "#242424"),
    "zemin_liste": ("#f0f0f0", "#1e1e1e"), "zemin_panel": ("#e8e8e8", "#212121"),
    "zemin_durum": ("#dcdcdc", "#111111"), "zemin_arac": ("#e5e5e5", "#333333"),
    "kart": ("#ffffff", "#282828"), "kart_ic": ("#ffffff", "#333333"),
    "secili": ("#cccccc", "#333333"), "uzerinde": ("#cccccc", "#2a2a2a"),
}

def dugme(renk, yukseklik=36):
    """Bir palet renginin düğme ayarları: dolgu, üzerine gelince dolgu ve yükseklik."""
    return {"fg_color": RENK[renk], "hover_color": RENK[renk + "_uzeri"], "height": yukseklik}

def secim_kutusu():
    return {"fg_color": RENK["ana"], "button_color": RENK["ana_uzeri"], "button_hover_color": RENK["ana_uzeri"], "height": 36}

KLASOR_RENKLERI = {
    "f_work": "#e74c3c", "f_personal": "#2ecc71", "f_ideas": "#f39c12", 
    "f_secret": "#8e44ad", "f_all": "#3498db"
}

GRAFIK_RENKLERI = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6", "#1abc9c", "#e67e22", "#34495e"]

# ==============================================================================
# 2. VERİTABANI MOTORU (5 FARKLI TABLO İLE DEVASA YAPI)
# ==============================================================================
def db_baslat():
    conn = sqlite3.connect("jarvis_os_v8.db")
    c = conn.cursor()
    # 1. Notlar Tablosu
    c.execute('''CREATE TABLE IF NOT EXISTS yazilar 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, baslik TEXT, icerik TEXT, klasor TEXT, tarih TEXT)''')
    # 2. Kanban Tablosu
    c.execute('''CREATE TABLE IF NOT EXISTS kanban_gorevler 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, baslik TEXT, durum TEXT)''')
    # 3. Alışkanlıklar Tablosu
    c.execute('''CREATE TABLE IF NOT EXISTS aliskanliklar 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, ad TEXT, gunler TEXT)''')
    # 4. Takvim (Ajanda) Tablosu
    c.execute('''CREATE TABLE IF NOT EXISTS takvim_etkinlikleri 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, tarih TEXT, icerik TEXT)''')
    # 5. Finans Tablosu
    c.execute('''CREATE TABLE IF NOT EXISTS finans_kayitlari 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, tur TEXT, baslik TEXT, miktar REAL, tarih TEXT)''')
    conn.commit()
    conn.close()

db_baslat()

# ==============================================================================
# 3. JARVIS NATIVE GRAFİK MOTORU (RESPONSIVE & BUG-FREE)
# ==============================================================================
class JarvisGraphEngine(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("📊 Jarvis Native Rendering Engine")
        self.geometry("1000x750")
        self.minsize(850, 650)
        self.attributes("-topmost", True)
        
        self.ust_panel = ctk.CTkFrame(self, fg_color="transparent")
        self.ust_panel.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(self.ust_panel, text="Jarvis Akıllı Render (v8)", font=("Segoe UI", 26, "bold"), text_color=RENK["basari_metin"]).pack(anchor="w")
        ctk.CTkLabel(self.ust_panel, text="Pencere boyutunu değiştirdiğinde grafikler otomatik olarak yeniden çizilir (Responsive).", font=("Arial", 12), text_color=RENK["soluk_metin"]).pack(anchor="w")

        self.kontrol = ctk.CTkFrame(self, fg_color="transparent")
        self.kontrol.pack(fill="x", padx=20, pady=5)
        
        ctk.CTkLabel(self.kontrol, text="Grafik Tipi:", font=("Arial", 14, "bold")).pack(side="left", padx=(0,10))
        self.grafik_tipi = ctk.CTkOptionMenu(self.kontrol, values=["Sütun (Bar)", "Pasta (Pie)", "Çizgi (Line)", "Halka (Doughnut)"], **secim_kutusu(), command=lambda e: self.verileri_al_ve_ciz())
        self.grafik_tipi.pack(side="left")

        self.veri_kutusu = ctk.CTkTextbox(self, height=100, font=("Consolas", 14))
        self.veri_kutusu.pack(fill="x", padx=20, pady=10)
        self.veri_kutusu.insert("1.0", "Ocak, 1500\nŞubat, 2300\nMart, 1800\nNisan, 3200\nMayıs, 2800")
        self.veri_kutusu.bind("<KeyRelease>", lambda e: self.verileri_al_ve_ciz()) # Yazarken anında çizme

        self.canvas_bg = "#1e1e1e" if ctk.get_appearance_mode() == "Dark" else "#ffffff"
        self.text_color = "#ffffff" if ctk.get_appearance_mode() == "Dark" else "#000000"
        
        self.canvas = ctk.CTkCanvas(self, bg=self.canvas_bg, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=20, pady=5)
        self.canvas.bind("<Configure>", self.pencere_boyut_degisti) # YENİ BUG FIX: Responsive özellik!

        self.alt_panel = ctk.CTkFrame(self, fg_color="transparent")
        self.alt_panel.pack(fill="x", padx=20, pady=15)
        ctk.CTkButton(self.alt_panel, text="🚀 Sistemi Çizdir", font=("Arial", 16, "bold"), **dugme("basari", 45), command=self.verileri_al_ve_ciz).pack(side="right")
        
        self.isimler = []
        self.degerler = []
        self.after(200, self.verileri_al_ve_ciz) # Açılış gecikmesi ile canvasın tam oturmasını sağla

    def pencere_boyut_degisti(self, event):
        # Ekran her esnediğinde yeniden çizim tetiklenir (Bug Fix)
        if hasattr(self, 'isimler') and len(self.isimler) > 0:
            self.verileri_al_ve_ciz()

    def verileri_al_ve_ciz(self):
        self.canvas.delete("all") 
        icerik = self.veri_kutusu.get("1.0", "end-1c")
        
        self.isimler.clear()
        self.degerler.clear()
        
        for satir in icerik.split("\n"):
            if "," in satir:
                parcalar = satir.split(",")
                try: deger = float(parcalar[1].strip())
                except ValueError: continue
                if not math.isfinite(deger): continue
                self.isimler.append(parcalar[0].strip())
                self.degerler.append(deger)

        if not self.isimler: return

        self.w = self.canvas.winfo_width()
        self.h = self.canvas.winfo_height()
        if self.w < 50 or self.h < 50: return # Güvenlik önlemi

        tip = self.grafik_tipi.get()
        if tip in ("Pasta (Pie)", "Halka (Doughnut)") and min(self.degerler) < 0:
            self.canvas.create_text(self.w / 2, self.h / 2, text="Pasta ve halka grafik eksi değerle çizilemez.\nSütun veya çizgi grafiğini seçin.",
                                    fill=self.text_color, font=("Arial", 14, "bold"), justify="center", width=self.w - 40)
            return
        if tip == "Sütun (Bar)": self.ciz_bar()
        elif tip == "Pasta (Pie)": self.ciz_pie()
        elif tip == "Çizgi (Line)": self.ciz_line()
        elif tip == "Halka (Doughnut)": self.ciz_doughnut()

    def _dikey_konum(self, pad):
        """Bir değeri, eksi değerler de tuvalde kalacak şekilde y koordinatına çeviren işlev döndürür."""
        alt = min(0, min(self.degerler))
        ust = max(0, max(self.degerler))
        olcek = max(-alt, ust) or 1
        aralik = (ust - alt) / olcek or 1
        k_h = self.h - (pad * 2)
        return lambda v: pad + ((ust / olcek - v / olcek) / aralik) * k_h

    def ciz_bar(self):
        n = len(self.degerler)
        pad = 60
        k_w = self.w - (pad * 2)
        konum = self._dikey_konum(pad)
        sifir = konum(0)
        bar_w = min(k_w / (n * 1.5), 100) # Sütunları çok genişletme
        
        self.canvas.create_line(pad, sifir, self.w - pad, sifir, fill=self.text_color, width=2)
        self.canvas.create_line(pad, pad, pad, self.h - pad, fill=self.text_color, width=2)
        # Eksi sütunların değeri, alttaki isimlerle çakışmasın
        isim_y = self.h - pad + (30 if min(self.degerler) < 0 else 15)

        for i in range(n):
            deg, isim = self.degerler[i], self.isimler[i]
            renk = GRAFIK_RENKLERI[i % len(GRAFIK_RENKLERI)]
            x0 = pad + (i * bar_w * 1.5) + (bar_w * 0.25) + 20
            y0 = sifir
            x1 = x0 + bar_w
            y1 = konum(deg)
            
            self.canvas.create_rectangle(x0, y0, x1, y1, fill=renk, outline="")
            self.canvas.create_text(x0 + bar_w/2, isim_y, text=isim, fill=self.text_color, font=("Arial", 11, "bold"))
            self.canvas.create_text(x0 + bar_w/2, y1 + 10 if deg < 0 else y1 - 10, text=f"{deg:g}", fill=self.text_color, font=("Arial", 11))

    def ciz_pie(self):
        total = sum(self.degerler)
        if total == 0: return
        cx, cy = self.w / 2, self.h / 2
        r = min(self.w, self.h) * 0.35
        start = 0
        for i in range(len(self.degerler)):
            deg, isim = self.degerler[i], self.isimler[i]
            renk = GRAFIK_RENKLERI[i % len(GRAFIK_RENKLERI)]
            extent = (deg / total) * 360
            
            self.canvas.create_arc(cx-r, cy-r, cx+r, cy+r, start=start, extent=extent, fill=renk, outline=self.canvas_bg, width=3)
            
            mid = math.radians(start + extent/2)
            lx, ly = cx + math.cos(mid) * (r * 1.3), cy - math.sin(mid) * (r * 1.3)
            self.canvas.create_text(lx, ly, text=f"{isim}\n%{((deg/total)*100):.1f}", fill=self.text_color, font=("Arial", 11, "bold"), justify="center")
            start += extent

    def ciz_doughnut(self):
        # Yenilik: Halka grafik (Ortası boş pasta)
        self.ciz_pie()
        cx, cy = self.w / 2, self.h / 2
        ic_r = min(self.w, self.h) * 0.20 # İç boşluğun yarıçapı
        self.canvas.create_oval(cx-ic_r, cy-ic_r, cx+ic_r, cy+ic_r, fill=self.canvas_bg, outline="")
        self.canvas.create_text(cx, cy, text="Toplam\n" + str(sum(self.degerler)), fill=self.text_color, font=("Arial", 14, "bold"), justify="center")

    def ciz_line(self):
        n = len(self.degerler)
        pad = 60
        k_w = self.w - (pad * 2)
        konum = self._dikey_konum(pad)
        step_x = k_w / (n - 1) if n > 1 else k_w
        
        self.canvas.create_line(pad, konum(0), self.w - pad, konum(0), fill=self.text_color, width=2)
        
        noktalar = []
        for i in range(n):
            deg, isim = self.degerler[i], self.isimler[i]
            x = pad + (i * step_x)
            y = konum(deg)
            noktalar.append((x, y))
            
            self.canvas.create_text(x, self.h - pad + 20, text=isim, fill=self.text_color, font=("Arial", 11, "bold"))
            self.canvas.create_text(x, y - 15, text=f"{deg:g}", fill="#3498db", font=("Arial", 11, "bold"))
            self.canvas.create_oval(x-6, y-6, x+6, y+6, fill="#e74c3c", outline=self.canvas_bg, width=2)

        for i in range(len(noktalar) - 1):
            self.canvas.create_line(noktalar[i][0], noktalar[i][1], noktalar[i+1][0], noktalar[i+1][1], fill="#e74c3c", width=3)

# ==============================================================================
# 4. ANA İŞLETİM SİSTEMİ (JARVIS OS V8)
# ==============================================================================
class NotJarvisApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("not. Jarvis v8 - The Infinity Update")
        self.geometry("1600x900")
        self.minsize(1350, 800)
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        # --- Durum Yönetimi ---
        self.secili_id = None
        self.aktif_dil = "Türkçe"
        self.aktif_klasor = "f_all"
        self.mevcut_gorunum = "notlar" 
        
        self.gizli_kasa_sifresi = os.environ.get("JARVIS_KASA_SIFRESI", "") # Ortam değişkeninden okunur
        self.kasa_kilidi_acik = False

        self.pomodoro_aktif = False
        self.kalan_sure = 25 * 60 
        self.pomodoro_id = None
        self.mesaj_id = None

        self.ses_sureci = None
        self.ses_takip_id = None

        # --- Arayüz Fonksiyonları ---
        self.arayuz_iskelet()
        self.arayuz_sol_panel()
        
        # --- Görünüm Panelleri (Hepsi ayrı çerçevelerde yaşar) ---
        self.panel_orta = ctk.CTkFrame(self, fg_color="transparent") # Not Listesi
        self.panel_sag = ctk.CTkFrame(self, fg_color=RENK["zemin_editor"]) # Editör
        self.panel_kanban = ctk.CTkFrame(self, fg_color="transparent")
        self.panel_aliskanlik = ctk.CTkFrame(self, fg_color="transparent")
        self.panel_takvim = ctk.CTkFrame(self, fg_color="transparent") # YENİ
        self.panel_finans = ctk.CTkFrame(self, fg_color="transparent") # YENİ

        # İçerik İnşası
        self._insa_notlar_panelleri()
        self._insa_kanban()
        self._insa_aliskanlik()
        self._insa_takvim()
        self._insa_finans()
        
        # Başlatıcılar
        self.saati_baslat()
        self.gorunum_degistir("notlar") # Default açılış ekranı
        self.notlari_getir()
        self.metin_etiketlerini_ayarla()

    # ==============================================================================
    # 5. KABA TASLAK VE SOL MENÜ
    # ==============================================================================
    def arayuz_iskelet(self):
        self.grid_columnconfigure(0, weight=0, minsize=280) # Sidebar
        self.grid_columnconfigure(1, weight=1, minsize=350) # Orta
        self.grid_columnconfigure(2, weight=3, minsize=650) # Sağ
        self.grid_rowconfigure(0, weight=1)                 

        self.status_bar = ctk.CTkFrame(self, height=35, corner_radius=0, fg_color=RENK["zemin_durum"])
        self.status_bar.grid(row=1, column=0, columnspan=3, sticky="ew")
        self.lbl_istatistik = ctk.CTkLabel(self.status_bar, text="Sistem v8 Beklemede...", font=("Consolas", 12))
        self.lbl_istatistik.pack(side="right", padx=20)
        self.lbl_sistem_mesaj = ctk.CTkLabel(self.status_bar, text="[SİSTEM]: Infinity Protokolü Devrede.", font=("Consolas", 12, "bold"), text_color=RENK["basari_metin"])
        self.lbl_sistem_mesaj.pack(side="left", padx=20)

    def arayuz_sol_panel(self):
        self.panel_sol = ctk.CTkFrame(self, corner_radius=0, fg_color=RENK["zemin_sol"])
        self.panel_sol.grid(row=0, column=0, sticky="nsew")
        
        ctk.CTkLabel(self.panel_sol, text="not. Jarvis", font=("Segoe UI", 36, "bold"), text_color=RENK["ana_metin"]).pack(pady=(30, 15))

        # Ana Menü Butonları (Scrollable yaptık çünkü modüller arttı)
        self.menu_scroll = ctk.CTkScrollableFrame(self.panel_sol, fg_color="transparent")
        self.menu_scroll.pack(fill="both", expand=True, padx=5, pady=5)

        # Mod Değiştiriciler Grid Halinde
        mod_frame = ctk.CTkFrame(self.menu_scroll, fg_color="transparent")
        mod_frame.pack(fill="x", pady=10)
        mod_frame.grid_columnconfigure((0,1), weight=1)

        t = DIL_PAKETI[self.aktif_dil]
        self.btn_m_notlar = ctk.CTkButton(mod_frame, text=t["btn_notes"], anchor="w", **dugme("ana"), command=lambda: self.gorunum_degistir("notlar"))
        self.btn_m_notlar.grid(row=0, column=0, padx=4, pady=4, sticky="ew")
        self.btn_m_kanban = ctk.CTkButton(mod_frame, text=t["btn_kanban"], anchor="w", **dugme("notr"), command=lambda: self.gorunum_degistir("kanban"))
        self.btn_m_kanban.grid(row=0, column=1, padx=4, pady=4, sticky="ew")
        self.btn_m_aliskanlik = ctk.CTkButton(mod_frame, text=t["btn_habits"], anchor="w", **dugme("notr"), command=lambda: self.gorunum_degistir("aliskanlik"))
        self.btn_m_aliskanlik.grid(row=1, column=0, padx=4, pady=4, sticky="ew")
        self.btn_m_takvim = ctk.CTkButton(mod_frame, text=t["btn_calendar"], anchor="w", **dugme("notr"), command=lambda: self.gorunum_degistir("takvim"))
        self.btn_m_takvim.grid(row=1, column=1, padx=4, pady=4, sticky="ew")
        self.btn_m_finans = ctk.CTkButton(mod_frame, text=t["btn_finance"], anchor="w", **dugme("notr"), command=lambda: self.gorunum_degistir("finans"))
        self.btn_m_finans.grid(row=2, column=0, columnspan=2, padx=4, pady=4, sticky="ew")

        # Klasörler
        ctk.CTkLabel(self.menu_scroll, text="Klasörler", font=("Arial", 14, "bold"), anchor="w").pack(pady=(20,5), fill="x", padx=10)
        self.klasor_butonlari = {}
        for k in ["f_all", "f_work", "f_personal", "f_ideas", "f_secret"]:
            t = DIL_PAKETI[self.aktif_dil]
            btn = ctk.CTkButton(self.menu_scroll, text="  " + t[k], fg_color="transparent", text_color=("black", "gray75"),
                                hover_color=RENK["uzerinde"], anchor="w", font=("Arial", 15), height=36,
                                command=lambda isim=k: self.klasor_sec_guvenlikli(isim))
            btn.pack(padx=10, pady=2, fill="x")
            self.klasor_butonlari[k] = btn

        # Alt Araçlar (Pomodoro & Ayarlar)
        alt_frame = ctk.CTkFrame(self.panel_sol, fg_color="transparent")
        alt_frame.pack(side="bottom", fill="x", padx=15, pady=15)

        self.lbl_pomo_sure = ctk.CTkLabel(alt_frame, text="25:00", font=("Consolas", 32, "bold"), text_color=RENK["tehlike_metin"])
        self.lbl_pomo_sure.pack()
        pf = ctk.CTkFrame(alt_frame, fg_color="transparent")
        pf.pack(pady=5)
        self.btn_pomo_basla = ctk.CTkButton(pf, text="Başla", width=70, **dugme("basari"), command=self.pomodoro_baslat_durdur)
        self.btn_pomo_basla.pack(side="left", padx=5)
        self.btn_pomo_mola = ctk.CTkButton(pf, text="Mola", width=70, **dugme("uyari"), command=self.pomodoro_mola)
        self.btn_pomo_mola.pack(side="left", padx=5)

        ctk.CTkButton(alt_frame, text="⚙️ Sistem Menüsü", **dugme("vurgu"), command=self.ayarlar_penceresi_ac).pack(pady=(15,0), fill="x")

    # ==============================================================================
    # 6. GÖRÜNÜM (MOD) YÖNETİCİSİ (BUG FIX UYGULANDI)
    # ==============================================================================
    def gorunum_degistir(self, mod):
        # Tüm panelleri gizle
        self.panel_orta.grid_forget()
        self.panel_sag.grid_forget()
        self.panel_kanban.grid_forget()
        self.panel_aliskanlik.grid_forget()
        self.panel_takvim.grid_forget()
        self.panel_finans.grid_forget()

        # Tüm buton renklerini sıfırla
        for b in (self.btn_m_notlar, self.btn_m_kanban, self.btn_m_aliskanlik, self.btn_m_takvim, self.btn_m_finans):
            b.configure(**dugme("notr"))

        aktif_renk = dugme("ana")
        self.mevcut_gorunum = mod

        if mod == "notlar":
            self.btn_m_notlar.configure(**aktif_renk)
            self.panel_orta.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
            self.panel_sag.grid(row=0, column=2, padx=(0,10), pady=10, sticky="nsew")
        
        elif mod == "kanban":
            self.btn_m_kanban.configure(**aktif_renk)
            self.panel_kanban.grid(row=0, column=1, columnspan=2, sticky="nsew", padx=10, pady=10)
            self.kanban_yukle()
            
        elif mod == "aliskanlik":
            self.btn_m_aliskanlik.configure(**aktif_renk)
            self.panel_aliskanlik.grid(row=0, column=1, columnspan=2, sticky="nsew", padx=10, pady=10)
            self.aliskanlik_yukle()
            
        elif mod == "takvim":
            self.btn_m_takvim.configure(**aktif_renk)
            self.panel_takvim.grid(row=0, column=1, columnspan=2, sticky="nsew", padx=10, pady=10)
            self.takvim_ciz()
            
        elif mod == "finans":
            self.btn_m_finans.configure(**aktif_renk)
            self.panel_finans.grid(row=0, column=1, columnspan=2, sticky="nsew", padx=10, pady=10)
            self.finans_yukle()

    # ==============================================================================
    # 7. İÇERİK: NOTLAR (ORTA VE SAĞ PANEL)
    # ==============================================================================
    def _insa_notlar_panelleri(self):
        # Orta: Arama ve Liste
        self.entry_arama = ctk.CTkEntry(self.panel_orta, placeholder_text="Arama...", placeholder_text_color=RENK["soluk_metin"], font=("Arial", 15), height=45)
        self.entry_arama.pack(fill="x", pady=(0, 15))
        self.entry_arama.bind("<KeyRelease>", lambda e: self.notlari_getir(self.entry_arama.get()))
        self.scroll_liste = ctk.CTkScrollableFrame(self.panel_orta, fg_color=RENK["zemin_liste"])
        self.scroll_liste.pack(fill="both", expand=True)

        # Sağ: Editör ve Araçlar
        ub = ctk.CTkFrame(self.panel_sag, fg_color="transparent")
        ub.pack(fill="x", padx=20, pady=(10, 0))
        self.lbl_klasor_etiket = ctk.CTkLabel(ub, text="Tüm Notlar", font=("Arial", 14, "bold"), text_color=RENK["soluk_metin"])
        self.lbl_klasor_etiket.pack(side="left")
        self.lbl_saat = ctk.CTkLabel(ub, text="00:00:00", font=("Consolas", 18, "bold"), text_color=RENK["ana_metin"])
        self.lbl_saat.pack(side="right")

        bf = ctk.CTkFrame(self.panel_sag, fg_color="transparent")
        bf.pack(fill="x", padx=20, pady=10)
        self.entry_baslik = ctk.CTkEntry(bf, font=("Arial", 32, "bold"), border_width=0, fg_color="transparent")
        self.entry_baslik.pack(side="left", fill="x", expand=True)
        self.secim_klasor = ctk.CTkOptionMenu(bf, values=["f_work", "f_personal", "f_ideas", "f_secret"], **secim_kutusu(), width=140)
        self.secim_klasor.pack(side="right")

        self.toolbar = ctk.CTkFrame(self.panel_sag, height=50, fg_color=RENK["zemin_arac"], corner_radius=8)
        self.toolbar.pack(fill="x", padx=20, pady=5)

        # Düzenleme Araçları
        for txt, st, w in [("B", "bold", 35), ("I", "italic", 35), ("🧹 Temizle", "clear", 80)]:
            f = ("Arial", 16, "bold") if txt=="B" else ("Arial", 16, "italic") if txt=="I" else ("Arial", 12)
            ctk.CTkButton(self.toolbar, text=txt, font=f, width=w, fg_color="transparent", hover_color=RENK["uzerinde"], text_color=("black", "white"), height=36,
                          command=lambda s=st: self.metin_formatla(s)).pack(side="left", padx=2)

        self.btn_tts = ctk.CTkButton(self.toolbar, text="🗣️ Sesli Oku", width=100, **dugme("vurgu"), command=self.sesli_oku_tetikle)
        self.btn_tts.pack(side="left", padx=10)
        ctk.CTkButton(self.toolbar, text="📊 Jarvis Render", width=110, **dugme("turuncu"), command=lambda: JarvisGraphEngine(self)).pack(side="left", padx=5)

        ctk.CTkButton(self.toolbar, text="📤 Aktar", width=70, **dugme("vurgu"), command=self.notu_disa_aktar).pack(side="right", padx=5)
        
        self.text_icerik = ctk.CTkTextbox(self.panel_sag, font=("Arial", 16), undo=True, border_width=2, border_color="#333333")
        self.text_icerik.pack(padx=20, pady=10, fill="both", expand=True)
        self.text_icerik.bind("<KeyRelease>", self.istatistik_guncelle)

        pb = ctk.CTkFrame(self.panel_sag, fg_color="transparent")
        pb.pack(fill="x", padx=20, pady=(0, 20))
        ctk.CTkButton(pb, text="➕ Yeni", font=("Arial", 15, "bold"), **dugme("ana", 45), command=self.not_temizle).pack(side="left", padx=5)
        ctk.CTkButton(pb, text="Sil", font=("Arial", 15, "bold"), **dugme("tehlike", 45), command=self.not_sil).pack(side="left", padx=5)
        ctk.CTkButton(pb, text="💾 Sisteme Kaydet", font=("Arial", 16, "bold"), **dugme("basari", 45), command=self.not_kaydet).pack(side="right", padx=5)

    # ==============================================================================
    # 8. YENİ: TAKVİM & AJANDA SİSTEMİ (NATIVE CUSTOMTKINTER GRID)
    # ==============================================================================
    def _insa_takvim(self):
        self.takvim_tarih = datetime.now()
        
        ust_f = ctk.CTkFrame(self.panel_takvim, fg_color="transparent")
        ust_f.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(ust_f, text="🗓️ Dinamik Takvim ve Planlayıcı", font=("Segoe UI", 28, "bold"), text_color=RENK["ana_metin"]).pack(side="left")
        
        # Ay Değiştirme Butonları
        ay_f = ctk.CTkFrame(ust_f, fg_color="transparent")
        ay_f.pack(side="right")
        ctk.CTkButton(ay_f, text="◀ Önceki", width=60, **dugme("notr"), command=lambda: self.takvim_ay_degistir(-1)).pack(side="left", padx=5)
        self.lbl_takvim_ay = ctk.CTkLabel(ay_f, text="Aylar", font=("Arial", 18, "bold"), width=150)
        self.lbl_takvim_ay.pack(side="left", padx=5)
        ctk.CTkButton(ay_f, text="Sonraki ▶", width=60, **dugme("notr"), command=lambda: self.takvim_ay_degistir(1)).pack(side="left", padx=5)

        # Grid Alanı
        self.takvim_grid = ctk.CTkFrame(self.panel_takvim, fg_color=RENK["zemin_panel"], corner_radius=15)
        self.takvim_grid.pack(fill="both", expand=True, padx=20, pady=10)
        
        for i in range(7): self.takvim_grid.grid_columnconfigure(i, weight=1, uniform="day")
        for i in range(7): self.takvim_grid.grid_rowconfigure(i, weight=1, uniform="row")

        gunler = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]
        for i, gun in enumerate(gunler):
            ctk.CTkLabel(self.takvim_grid, text=gun, font=("Arial", 16, "bold"), text_color=RENK["turuncu_metin"]).grid(row=0, column=i, pady=10)

    def takvim_ay_degistir(self, delta):
        ay = self.takvim_tarih.month + delta
        yil = self.takvim_tarih.year
        if ay > 12: ay = 1; yil += 1
        elif ay < 1: ay = 12; yil -= 1
        self.takvim_tarih = self.takvim_tarih.replace(year=yil, month=ay, day=1)
        self.takvim_ciz()

    def takvim_ciz(self):
        # Önceki günleri temizle (Sadece 0. satır yani günler kalacak)
        for w in self.takvim_grid.winfo_children():
            info = w.grid_info()
            if int(info.get("row", 0)) > 0: w.destroy()

        yil = self.takvim_tarih.year
        ay = self.takvim_tarih.month
        ay_isimleri = ["", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
        self.lbl_takvim_ay.configure(text=f"{ay_isimleri[ay]} {yil}")

        cal = calendar.monthcalendar(yil, ay)
        
        # Etkinlikleri Veritabanından Çek
        conn = sqlite3.connect("jarvis_os_v8.db")
        c = conn.cursor()
        c.execute("SELECT tarih, icerik FROM takvim_etkinlikleri WHERE tarih LIKE ?", (f"{yil}-{ay:02d}-%",))
        etkinlikler = {row[0]: row[1] for row in c.fetchall()}
        conn.close()

        bugun = datetime.now()

        for satir_idx, hafta in enumerate(cal):
            for sutun_idx, gun in enumerate(hafta):
                if gun == 0: continue # Boş gün
                
                tarih_str = f"{yil}-{ay:02d}-{gun:02d}"
                stil = dict(dugme("gun"), text_color=RENK["gun_metin"])
                yazi = str(gun)
                border = 0
                
                # Bugünün vurgulanması
                if yil == bugun.year and ay == bugun.month and gun == bugun.day:
                    stil = dugme("ana")
                    border = 2
                
                # Eğer etkinlik varsa rengi değiştir
                if tarih_str in etkinlikler:
                    stil = dugme("basari")
                    yazi += " •" # Etkinlik yalnızca renkle belirtilmesin

                btn = ctk.CTkButton(self.takvim_grid, text=yazi, font=("Arial", 20, "bold"), **stil,
                                    border_width=border, border_color=RENK["tehlike_metin"], corner_radius=10,
                                    command=lambda t=tarih_str: self.takvim_gun_sec(t))
                btn.grid(row=satir_idx+1, column=sutun_idx, padx=5, pady=5, sticky="nsew")

    def takvim_gun_sec(self, tarih):
        conn = sqlite3.connect("jarvis_os_v8.db")
        c = conn.cursor()
        c.execute("SELECT icerik FROM takvim_etkinlikleri WHERE tarih=?", (tarih,))
        sonuc = c.fetchone()
        
        eski_icerik = sonuc[0] if sonuc else ""
        yeni_icerik = simpledialog.askstring(f"Ajanda: {tarih}", "Bu gün için plan/etkinlik yazın:\n(Silmek için boş bırakın)", initialvalue=eski_icerik)
        
        if yeni_icerik is not None:
            if yeni_icerik.strip() == "":
                c.execute("DELETE FROM takvim_etkinlikleri WHERE tarih=?", (tarih,))
            elif sonuc:
                c.execute("UPDATE takvim_etkinlikleri SET icerik=? WHERE tarih=?", (yeni_icerik, tarih))
            else:
                c.execute("INSERT INTO takvim_etkinlikleri (tarih, icerik) VALUES (?, ?)", (tarih, yeni_icerik))
            conn.commit()
            self.takvim_ciz() # Değişiklik sonrası kırmızı/yeşil renkleri güncelle
        conn.close()


    # ==============================================================================
    # 9. YENİ: FİNANS VE BÜTÇE YÖNETİCİSİ (NATIVE DOUGHNUT GRAFİK ENTEGRELİ)
    # ==============================================================================
    def _insa_finans(self):
        ust_f = ctk.CTkFrame(self.panel_finans, fg_color="transparent")
        ust_f.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(ust_f, text="💸 Kişisel Finans Yönetimi", font=("Segoe UI", 28, "bold"), text_color=RENK["basari_metin"]).pack(side="left")

        # Özet Panelleri
        ozet_f = ctk.CTkFrame(self.panel_finans, fg_color="transparent")
        ozet_f.pack(fill="x", padx=20, pady=10)
        ozet_f.grid_columnconfigure((0,1,2), weight=1, uniform="c")

        self.lbl_gelir = self._finans_kutu_olustur(ozet_f, 0, "Toplam Gelir", RENK["basari_metin"])
        self.lbl_gider = self._finans_kutu_olustur(ozet_f, 1, "Toplam Gider", RENK["tehlike_metin"])
        self.lbl_bakiye = self._finans_kutu_olustur(ozet_f, 2, "Net Bakiye", RENK["ana_metin"])

        # Alt Kısım: Form ve Liste Yan Yana
        alt_f = ctk.CTkFrame(self.panel_finans, fg_color="transparent")
        alt_f.pack(fill="both", expand=True, padx=20, pady=10)
        alt_f.grid_columnconfigure(0, weight=1)
        alt_f.grid_columnconfigure(1, weight=2)

        # Veri Girişi Formu
        form_f = ctk.CTkFrame(alt_f, fg_color=RENK["zemin_panel"], corner_radius=15)
        form_f.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        ctk.CTkLabel(form_f, text="Yeni İşlem Ekle", font=("Arial", 18, "bold")).pack(pady=20)
        
        def etiket(metin):
            ctk.CTkLabel(form_f, text=metin, font=("Arial", 13), anchor="w").pack(padx=20, fill="x")

        etiket("İşlem türü")
        self.f_tur = ctk.CTkOptionMenu(form_f, values=["Gelir (+)", "Gider (-)"], **secim_kutusu())
        self.f_tur.pack(pady=(0, 10), padx=20, fill="x")
        
        etiket("Açıklama")
        self.f_baslik = ctk.CTkEntry(form_f, placeholder_text="Örn: Maaş, Kira", placeholder_text_color=RENK["soluk_metin"], height=36)
        self.f_baslik.pack(pady=(0, 10), padx=20, fill="x")
        
        etiket("Miktar (₺)")
        self.f_miktar = ctk.CTkEntry(form_f, placeholder_text="Örn: 5000", placeholder_text_color=RENK["soluk_metin"], height=36)
        self.f_miktar.pack(pady=(0, 10), padx=20, fill="x")

        ctk.CTkButton(form_f, text="İşlemi Kaydet", font=("Arial", 16, "bold"), **dugme("basari", 45), command=self.finans_ekle).pack(pady=20, padx=20, fill="x")

        # İşlem Listesi
        liste_f = ctk.CTkFrame(alt_f, fg_color=RENK["zemin_panel"], corner_radius=15)
        liste_f.grid(row=0, column=1, sticky="nsew")
        
        ctk.CTkLabel(liste_f, text="Son İşlemler", font=("Arial", 18, "bold")).pack(pady=15)
        self.scroll_finans = ctk.CTkScrollableFrame(liste_f, fg_color="transparent")
        self.scroll_finans.pack(fill="both", expand=True, padx=10, pady=5)

    def _finans_kutu_olustur(self, parent, col, baslik, renk):
        f = ctk.CTkFrame(parent, fg_color=RENK["kart"], border_width=2, border_color=renk, corner_radius=10)
        f.grid(row=0, column=col, padx=10, sticky="nsew", ipady=10)
        ctk.CTkLabel(f, text=baslik, font=("Arial", 14), text_color=RENK["soluk_metin"]).pack(pady=(10, 0))
        lbl = ctk.CTkLabel(f, text="0.00 ₺", font=("Consolas", 24, "bold"), text_color=renk)
        lbl.pack(pady=(5, 10))
        return lbl

    def finans_ekle(self):
        tur_sec = self.f_tur.get()
        baslik = self.f_baslik.get()
        miktar_str = self.f_miktar.get()
        
        if not baslik or not miktar_str:
            self.sistem_mesaj_gonder("Tüm alanları doldurun!", hata=True)
            return
            
        try: miktar = float(miktar_str.replace(',', '.'))
        except ValueError: self.sistem_mesaj_gonder("Geçersiz miktar! Sayı yazın (örn: 250,50).", hata=True); return
        if not math.isfinite(miktar) or miktar <= 0:
            self.sistem_mesaj_gonder("Miktar sıfırdan büyük bir sayı olmalı!", hata=True); return

        tur = "gelir" if "Gelir" in tur_sec else "gider"
        tarih = datetime.now().strftime("%Y-%m-%d %H:%M")

        conn = sqlite3.connect("jarvis_os_v8.db")
        c = conn.cursor()
        c.execute("INSERT INTO finans_kayitlari (tur, baslik, miktar, tarih) VALUES (?, ?, ?, ?)", (tur, baslik, miktar, tarih))
        conn.commit()
        conn.close()
        
        self.f_baslik.delete(0, 'end')
        self.f_miktar.delete(0, 'end')
        self.finans_yukle()

    def finans_yukle(self):
        for w in self.scroll_finans.winfo_children(): w.destroy()
        
        conn = sqlite3.connect("jarvis_os_v8.db")
        c = conn.cursor()
        c.execute("SELECT * FROM finans_kayitlari ORDER BY id DESC")
        kayitlar = c.fetchall()
        
        toplam_g, toplam_c = 0.0, 0.0

        for kayit in kayitlar:
            k_id, tur, baslik, miktar, tarih = kayit
            
            is_gelir = (tur == "gelir")
            # Eski sürümden kalan boş veya sonsuz tutarlar toplama katılmaz ama silinebilir
            gecerli = miktar is not None and math.isfinite(miktar)
            if gecerli:
                if is_gelir: toplam_g += miktar
                else: toplam_c += miktar
            
            renk = RENK["basari_metin"] if is_gelir else RENK["tehlike_metin"]
            sembol = "+" if is_gelir else "-"
            
            satir = ctk.CTkFrame(self.scroll_finans, fg_color=RENK["kart_ic"], corner_radius=8)
            satir.pack(fill="x", pady=4)
            
            ctk.CTkLabel(satir, text=f"{tarih.split()[0]} | {baslik}", font=("Arial", 14, "bold"), anchor="w").pack(side="left", padx=15, pady=10)
            ctk.CTkButton(satir, text="🗑", width=36, **dugme("tehlike"), command=lambda i=k_id: self.finans_sil(i)).pack(side="right", padx=10)
            ctk.CTkLabel(satir, text=f"{sembol}{miktar:g} ₺" if gecerli else "geçersiz tutar", font=("Consolas", 16, "bold"), text_color=renk).pack(side="right", padx=20)

        conn.close()
        if not kayitlar:
            self.bos_durum(self.scroll_finans, "Henüz işlem yok.\nSoldaki formdan gelir veya gider ekleyin.")
        
        self.lbl_gelir.configure(text=f"{toplam_g:g} ₺")
        self.lbl_gider.configure(text=f"{toplam_c:g} ₺")
        net = toplam_g - toplam_c
        n_renk = RENK["basari_metin"] if net >= 0 else RENK["tehlike_metin"]
        self.lbl_bakiye.configure(text=f"{net:g} ₺", text_color=n_renk)

    def finans_sil(self, k_id):
        conn = sqlite3.connect("jarvis_os_v8.db")
        c = conn.cursor()
        c.execute("DELETE FROM finans_kayitlari WHERE id=?", (k_id,))
        conn.commit()
        conn.close()
        self.finans_yukle()

    # ==============================================================================
    # 10. DİĞER MODÜLLERİN İNŞASI (KANBAN, ALIŞKANLIK)
    # ==============================================================================
    def _insa_kanban(self):
        uf = ctk.CTkFrame(self.panel_kanban, fg_color="transparent")
        uf.pack(fill="x", padx=10, pady=10)
        ctk.CTkLabel(uf, text="📋 Kanban Proje Yönetimi", font=("Segoe UI", 28, "bold"), text_color=RENK["ana_metin"]).pack(side="left")
        ctk.CTkButton(uf, text="+ Yeni Görev", font=("Arial", 14, "bold"), **dugme("basari"), command=self.kanban_ekle).pack(side="right")

        self.k_sutunlar = ctk.CTkFrame(self.panel_kanban, fg_color="transparent")
        self.k_sutunlar.pack(fill="both", expand=True, padx=10, pady=10)
        self.k_sutunlar.grid_columnconfigure((0,1,2), weight=1, uniform="col")
        self.k_sutunlar.grid_rowconfigure(0, weight=1)

        def s_olustur(col, txt, rnk):
            f = ctk.CTkFrame(self.k_sutunlar, fg_color=RENK["zemin_panel"], corner_radius=15)
            f.grid(row=0, column=col, padx=10, sticky="nsew")
            ctk.CTkLabel(f, text=txt, font=("Arial", 18, "bold"), text_color=rnk).pack(pady=15)
            sf = ctk.CTkScrollableFrame(f, fg_color="transparent")
            sf.pack(fill="both", expand=True, padx=5, pady=5)
            return sf

        self.sc_todo = s_olustur(0, "📌 Yapılacak", RENK["tehlike_metin"])
        self.sc_doing = s_olustur(1, "⏳ Yapılıyor", RENK["uyari_metin"])
        self.sc_done = s_olustur(2, "✅ Bitti", RENK["basari_metin"])

    def kanban_ekle(self):
        g = simpledialog.askstring("Yeni Görev", "Görev yazın:")
        if g:
            conn = sqlite3.connect("jarvis_os_v8.db")
            conn.cursor().execute("INSERT INTO kanban_gorevler (baslik, durum) VALUES (?, ?)", (g, "todo"))
            conn.commit(); conn.close()
            self.kanban_yukle()

    def kanban_yukle(self):
        for s in [self.sc_todo, self.sc_doing, self.sc_done]:
            for w in s.winfo_children(): w.destroy()
        
        conn = sqlite3.connect("jarvis_os_v8.db")
        c = conn.cursor()
        c.execute("SELECT * FROM kanban_gorevler")
        for g_id, baslik, durum in c.fetchall():
            hedef, rnk = (self.sc_todo, RENK["tehlike_metin"]) if durum == "todo" else ((self.sc_doing, RENK["uyari_metin"]) if durum == "doing" else (self.sc_done, RENK["basari_metin"]))
            k = ctk.CTkFrame(hedef, fg_color=RENK["kart_ic"], border_width=2, border_color=rnk)
            k.pack(fill="x", pady=6, padx=5)
            ctk.CTkLabel(k, text=baslik, font=("Arial", 14, "bold"), wraplength=180, justify="left").pack(pady=10, padx=10, anchor="w")
            bf = ctk.CTkFrame(k, fg_color="transparent")
            bf.pack(fill="x", padx=10, pady=5)
            if durum != "todo": ctk.CTkButton(bf, text="◀", width=36, **dugme("notr"), command=lambda i=g_id, d=durum: self.kanban_tasi(i, d, "geri")).pack(side="left")
            ctk.CTkButton(bf, text="🗑", width=36, **dugme("tehlike"), command=lambda i=g_id: self.kanban_sil(i)).pack(side="left", padx=10)
            if durum != "done": ctk.CTkButton(bf, text="▶", width=36, **dugme("ana"), command=lambda i=g_id, d=durum: self.kanban_tasi(i, d, "ileri")).pack(side="right")
        conn.close()
        for sutun, metin in [(self.sc_todo, "Yapılacak görev yok.\n+ Yeni Görev ile ekleyin."),
                             (self.sc_doing, "Devam eden görev yok.\n▶ ile bir görevi buraya taşıyın."),
                             (self.sc_done, "Biten görev yok.\n▶ ile tamamlananları buraya taşıyın.")]:
            if not sutun.winfo_children(): self.bos_durum(sutun, metin, 200)

    def kanban_tasi(self, i, m, y):
        yeni = "todo"
        if m == "todo" and y == "ileri": yeni = "doing"
        elif m == "doing" and y == "ileri": yeni = "done"
        elif m == "done" and y == "geri": yeni = "doing"
        elif m == "doing" and y == "geri": yeni = "todo"
        conn = sqlite3.connect("jarvis_os_v8.db")
        conn.cursor().execute("UPDATE kanban_gorevler SET durum=? WHERE id=?", (yeni, i))
        conn.commit(); conn.close()
        self.kanban_yukle()

    def kanban_sil(self, i):
        conn = sqlite3.connect("jarvis_os_v8.db")
        conn.cursor().execute("DELETE FROM kanban_gorevler WHERE id=?", (i,))
        conn.commit(); conn.close()
        self.kanban_yukle()

    def _insa_aliskanlik(self):
        uf = ctk.CTkFrame(self.panel_aliskanlik, fg_color="transparent")
        uf.pack(fill="x", padx=10, pady=10)
        ctk.CTkLabel(uf, text="📈 Alışkanlık Zinciri", font=("Segoe UI", 28, "bold"), text_color=RENK["ana_metin"]).pack(side="left")
        ctk.CTkButton(uf, text="+ Yeni Zincir", **dugme("basari"), command=self.aliskanlik_ekle).pack(side="right")
        self.sc_habits = ctk.CTkScrollableFrame(self.panel_aliskanlik, fg_color="transparent")
        self.sc_habits.pack(fill="both", expand=True, padx=10, pady=10)

    def aliskanlik_ekle(self):
        isim = simpledialog.askstring("Yeni Zincir", "Örn: Su İç")
        if isim:
            conn = sqlite3.connect("jarvis_os_v8.db")
            conn.cursor().execute("INSERT INTO aliskanliklar (ad, gunler) VALUES (?, ?)", (isim, "0,0,0,0,0,0,0"))
            conn.commit(); conn.close()
            self.aliskanlik_yukle()

    def aliskanlik_yukle(self):
        for w in self.sc_habits.winfo_children(): w.destroy()
        conn = sqlite3.connect("jarvis_os_v8.db")
        for h_id, ad, gs in conn.cursor().execute("SELECT * FROM aliskanliklar").fetchall():
            durumlar = [int(x) for x in gs.split(',')]
            satir = ctk.CTkFrame(self.sc_habits, fg_color=RENK["kart"])
            satir.pack(fill="x", pady=5)
            ctk.CTkLabel(satir, text=ad, font=("Arial", 18, "bold"), width=200, anchor="w").pack(side="left", padx=15, pady=15)
            ctk.CTkButton(satir, text="🗑", width=36, **dugme("tehlike"), command=lambda i=h_id: self.aliskanlik_sil(i)).pack(side="right", padx=15)
            gf = ctk.CTkFrame(satir, fg_color="transparent")
            gf.pack(side="right", padx=20)
            for i, gn in enumerate(["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]):
                tamam = durumlar[i] == 1 # Yapılan gün renkle birlikte ✓ ile de belirtilir
                ctk.CTkButton(gf, text=f"✓ {gn}" if tamam else gn, width=52, **dugme("basari" if tamam else "notr"), command=lambda hi=h_id, idx=i, val=durumlar[i]: self.aliskanlik_tikla(hi, idx, val)).pack(side="left", padx=3)
        conn.close()
        if not self.sc_habits.winfo_children():
            self.bos_durum(self.sc_habits, "Henüz alışkanlık yok.\n+ Yeni Zincir ile ilk alışkanlığınızı ekleyin.", 400)

    def aliskanlik_tikla(self, h_id, idx, m_val):
        conn = sqlite3.connect("jarvis_os_v8.db")
        c = conn.cursor()
        ds = [int(x) for x in c.execute("SELECT gunler FROM aliskanliklar WHERE id=?", (h_id,)).fetchone()[0].split(',')]
        ds[idx] = 0 if m_val == 1 else 1
        c.execute("UPDATE aliskanliklar SET gunler=? WHERE id=?", (",".join(map(str, ds)), h_id))
        conn.commit(); conn.close()
        self.aliskanlik_yukle()

    def aliskanlik_sil(self, h_id):
        conn = sqlite3.connect("jarvis_os_v8.db")
        conn.cursor().execute("DELETE FROM aliskanliklar WHERE id=?", (h_id,))
        conn.commit(); conn.close()
        self.aliskanlik_yukle()

    # ==============================================================================
    # 11. NOTLAR (CRUD) VE METİN FONKSİYONLARI
    # ==============================================================================
    def not_temizle(self):
        if self.mevcut_gorunum != "notlar": self.gorunum_degistir("notlar")
        self.secili_id = None
        self.entry_baslik.delete(0, 'end')
        self.text_icerik.delete('1.0', 'end')
        self.istatistik_guncelle()

    def notlari_getir(self, filtre=""):
        for w in self.scroll_liste.winfo_children(): w.destroy()
        conn = sqlite3.connect("jarvis_os_v8.db")
        c = conn.cursor()
        sorgu = "SELECT * FROM yazilar WHERE (baslik LIKE ? OR icerik LIKE ?)"
        param = [f"%{filtre}%", f"%{filtre}%"]
        
        if self.aktif_klasor != "f_all":
            sorgu += " AND klasor = ?"
            param.append(self.aktif_klasor)
        elif not self.kasa_kilidi_acik:
            sorgu += " AND klasor != 'f_secret'"
            
        notlar = c.execute(sorgu + " ORDER BY id DESC", param).fetchall()
        for n in notlar: self.not_karti_olustur(n)
        conn.close()
        if notlar: return
        if filtre: self.bos_durum(self.scroll_liste, f"“{filtre}” için sonuç yok.\nBaşka bir kelime deneyin.")
        elif self.aktif_klasor == "f_secret": self.bos_durum(self.scroll_liste, "Kasada not yok.\nYazıp klasörü Gizli Kasa seçerek kaydedin.")
        else: self.bos_durum(self.scroll_liste, "Bu klasörde not yok.\n➕ Yeni ile yazıp 💾 Sisteme Kaydet'e basın.")

    def bos_durum(self, alan, metin, genislik=260):
        """Boş listede ne yapılacağını anlatan kısa yönlendirme."""
        ctk.CTkLabel(alan, text=metin, font=("Arial", 14), text_color=RENK["soluk_metin"], wraplength=genislik, justify="center").pack(pady=30, padx=10)

    def not_karti_olustur(self, data):
        n_id, n_baslik, n_icerik, n_klasor, n_tarih = data
        renk = KLASOR_RENKLERI.get(n_klasor, "#3498db")
        kart = ctk.CTkFrame(self.scroll_liste, fg_color=RENK["kart"], cursor="hand2")
        kart.pack(fill="x", pady=6, padx=5)
        ctk.CTkFrame(kart, width=7, height=1, fg_color=renk, corner_radius=0).pack(side="left", fill="y")
        inf = ctk.CTkFrame(kart, fg_color="transparent")
        inf.pack(side="left", fill="both", expand=True, padx=12, pady=10)
        bl = ctk.CTkLabel(inf, text=n_baslik, font=("Arial", 16, "bold"), anchor="w")
        bl.pack(fill="x")
        oz = n_icerik[:40] + "..." if len(n_icerik) > 40 else n_icerik
        ol = ctk.CTkLabel(inf, text=oz.replace('\n', ' '), text_color=RENK["soluk_metin"], anchor="w")
        ol.pack(fill="x")

        for w in [kart, bl, ol]: w.bind("<Button-1>", lambda e, i=n_id: self.not_yukle(i))

    def not_yukle(self, n_id):
        conn = sqlite3.connect("jarvis_os_v8.db")
        kayit = conn.cursor().execute("SELECT * FROM yazilar WHERE id=?", (n_id,)).fetchone()
        conn.close()
        if kayit:
            self.secili_id = kayit[0]
            self.entry_baslik.delete(0, 'end'); self.entry_baslik.insert(0, kayit[1])
            self.text_icerik.delete('1.0', 'end'); self.text_icerik.insert('1.0', kayit[2])
            
            # Gizli kasa açılmışsa comboboxa ekle
            if kayit[3] == "f_secret" and "🔒 Gizli Kasa" not in self.secim_klasor._values:
                m = self.secim_klasor._values; m.append("🔒 Gizli Kasa"); self.secim_klasor.configure(values=m)
            
            # Klasör adını bul ve set et
            for key, val in DIL_PAKETI[self.aktif_dil].items():
                if key == kayit[3]: self.secim_klasor.set(val); break
            self.istatistik_guncelle()

    def not_kaydet(self):
        baslik = self.entry_baslik.get()
        icerik = self.text_icerik.get("1.0", "end-1c")
        s_k = "f_work"
        for key, val in DIL_PAKETI[self.aktif_dil].items():
            if val == self.secim_klasor.get(): s_k = key; break

        if not baslik: self.sistem_mesaj_gonder("Başlık boş!", True); return

        conn = sqlite3.connect("jarvis_os_v8.db")
        c = conn.cursor()
        t = datetime.now().strftime("%d %b %Y, %H:%M")
        
        if self.secili_id: c.execute("UPDATE yazilar SET baslik=?, icerik=?, klasor=?, tarih=? WHERE id=?", (baslik, icerik, s_k, t, self.secili_id))
        else:
            c.execute("INSERT INTO yazilar (baslik, icerik, klasor, tarih) VALUES (?, ?, ?, ?)", (baslik, icerik, s_k, t))
            self.secili_id = c.lastrowid # Aynı not tekrar kaydedilince çoğalmasın
        conn.commit(); conn.close()
        self.notlari_getir(); self.sistem_mesaj_gonder("Sisteme kaydedildi.")

    def not_sil(self):
        if self.secili_id and messagebox.askyesno("Uyarı", "Tamamen silinsin mi?"):
            conn = sqlite3.connect("jarvis_os_v8.db")
            conn.cursor().execute("DELETE FROM yazilar WHERE id=?", (self.secili_id,))
            conn.commit(); conn.close()
            self.notlari_getir(); self.not_temizle()

    def metin_etiketlerini_ayarla(self):
        try:
            t = self.text_icerik._textbox
            t.tag_config("bold", font=("Arial", 16, "bold"))
            t.tag_config("italic", font=("Arial", 16, "italic"))
        except: pass

    def metin_formatla(self, stil):
        try:
            ilk, son = self.text_icerik.index("sel.first"), self.text_icerik.index("sel.last")
            if stil == "clear":
                for s in ["bold", "italic"]: self.text_icerik._textbox.tag_remove(s, ilk, son)
            else: self.text_icerik._textbox.tag_add(stil, ilk, son)
        except: self.sistem_mesaj_gonder("Metin seçiniz!", True)

    def sesli_oku_tetikle(self):
        if not TTS_AVAILABLE: self.sistem_mesaj_gonder("pyttsx3 kurulu değil.", True); return
        if self.ses_sureci is not None:
            self.sesli_okumayi_durdur()
            return
        m = self.text_icerik.get("1.0", "end-1c")
        if not m.strip(): return
        try:
            self.ses_sureci = subprocess.Popen([sys.executable, "-c", SES_KODU], stdin=subprocess.PIPE,
                                               creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            self.ses_sureci.stdin.write(m.encode("utf-8"))
            self.ses_sureci.stdin.close()
        except OSError as e:
            self.sesli_okumayi_durdur()
            self.sistem_mesaj_gonder(f"Sesli okuma başlatılamadı: {e}", True)
            return
        self.btn_tts.configure(text="🛑 Durdur", **dugme("tehlike"))
        self._sesli_okumayi_izle()

    def _sesli_okumayi_izle(self):
        kod = self.ses_sureci.poll()
        if kod is None:
            self.ses_takip_id = self.after(200, self._sesli_okumayi_izle)
            return
        self.ses_takip_id = None
        self.sesli_okumayi_durdur()
        if kod != 0:
            self.sistem_mesaj_gonder("Sesli okuma yapılamadı. Windows ses ayarlarını kontrol edin.", True)

    def sesli_okumayi_durdur(self):
        if self.ses_takip_id:
            self.after_cancel(self.ses_takip_id)
            self.ses_takip_id = None
        if self.ses_sureci is not None:
            self.ses_sureci.kill()
            self.ses_sureci.wait()
            self.ses_sureci = None
        self.btn_tts.configure(text="🗣️ Sesli Oku", **dugme("vurgu"))

    def destroy(self):
        # Pencere kapanınca okuma arkada devam etmesin
        self.sesli_okumayi_durdur()
        super().destroy()

    def notu_disa_aktar(self):
        yol = filedialog.asksaveasfilename(defaultextension=".txt", initialfile=f"{self.entry_baslik.get()}.txt")
        if yol:
            with open(yol, "w", encoding="utf-8") as f: f.write(self.text_icerik.get("1.0", "end-1c"))
            self.sistem_mesaj_gonder("Dışa aktarıldı.")

    # ==============================================================================
    # 12. SİSTEM GÜVENLİĞİ VE YEDEKLEME (YENİ)
    # ==============================================================================
    def klasor_sec_guvenlikli(self, k_anahtari):
        if k_anahtari == "f_secret" and not self.kasa_kilidi_acik:
            s = simpledialog.askstring("Güvenlik Duvarı", "Kasa Şifresi:", show="*")
            if self.gizli_kasa_sifresi and s == self.gizli_kasa_sifresi:
                self.kasa_kilidi_acik = True; self.sistem_mesaj_gonder("Erişim Onaylandı.")
                self.klasor_sec(k_anahtari)
            else: self.sistem_mesaj_gonder("Erişim Reddedildi!", True); return
        elif k_anahtari != "f_secret" and self.kasa_kilidi_acik:
            if not self.kasa_notunu_kapat(): return
            self.kasa_kilidi_acik = False; self.sistem_mesaj_gonder("Kasa Kilitlendi.")
            self.klasor_sec(k_anahtari)
        else: self.klasor_sec(k_anahtari)

    def kasa_notunu_kapat(self):
        """Kasa kilitlenmeden önce kasa notunu editörden kaldırır. False dönerse kasa açık kalır."""
        t = DIL_PAKETI[self.aktif_dil]
        kayit = None
        if self.secili_id:
            conn = sqlite3.connect("jarvis_os_v8.db")
            kayit = conn.cursor().execute("SELECT baslik, icerik, klasor FROM yazilar WHERE id=?", (self.secili_id,)).fetchone()
            conn.close()

        secim = self.secim_klasor.get()
        baslik = self.entry_baslik.get()
        icerik = self.text_icerik.get("1.0", "end-1c")
        kasa_notu = kayit[2] == "f_secret" if kayit else secim == t["f_secret"]

        if kasa_notu:
            if kayit:
                degisti = (baslik, icerik) != (kayit[0], kayit[1]) or secim != t["f_secret"]
            else:
                degisti = bool(baslik or icerik)
            if degisti:
                cevap = messagebox.askyesnocancel("Kasa Kilitleniyor", "Kasa notunda kaydedilmemiş değişiklik var. Kaydedilsin mi?")
                if cevap is None: return False
                if cevap:
                    if not baslik: self.sistem_mesaj_gonder("Başlık boş! Kaydetmek için başlık yazın.", True); return False
                    self.not_kaydet()
            self.sesli_okumayi_durdur()
            self.not_temizle()

        if self.secim_klasor.get() == t["f_secret"]:
            self.secim_klasor.set(t.get(kayit[2], t["f_work"]) if kayit and not kasa_notu else t["f_work"])
        # Geri al (Ctrl+Z) silinen kasa metnini geri getirmesin
        self.text_icerik._textbox.edit_reset()
        return True

    def klasor_sec(self, k):
        if self.mevcut_gorunum != "notlar": self.gorunum_degistir("notlar")
        self.aktif_klasor = k
        for a, b in self.klasor_butonlari.items(): b.configure(fg_color=RENK["secili"] if a == k else "transparent")
        t = DIL_PAKETI[self.aktif_dil]
        self.lbl_klasor_etiket.configure(text=f"📂 {t[k]}")
        sec = [t["f_work"], t["f_personal"], t["f_ideas"]]
        if k == "f_secret": sec.append(t["f_secret"])
        self.secim_klasor.configure(values=sec)
        self.notlari_getir()

    def ayarlar_penceresi_ac(self):
        w = ctk.CTkToplevel(self)
        w.title("⚙️ Sistem Ayarları"); w.geometry("400x450")
        w.attributes("-topmost", True)
        
        ctk.CTkLabel(w, text="Tema:").pack(pady=10)
        ctk.CTkOptionMenu(w, values=["Dark", "Light"], **secim_kutusu(), command=ctk.set_appearance_mode).pack()
        
        ctk.CTkLabel(w, text="Sistem Verilerini Yedekle", font=("Arial", 16, "bold")).pack(pady=(40,10))
        ctk.CTkButton(w, text="Tüm Veritabanını Dışa Aktar", **dugme("ana"), command=self.sistem_yedekle).pack()

    def sistem_yedekle(self):
        hedef = filedialog.askdirectory(title="Yedek Klasörü Seç")
        if hedef:
            try:
                shutil.copy2("jarvis_os_v8.db", os.path.join(hedef, f"jarvis_yedek_{datetime.now().strftime('%Y%m%d_%H%M')}.db"))
                messagebox.showinfo("Başarılı", "Tüm sistem verileriniz güvenle yedeklendi.")
            except Exception as e: messagebox.showerror("Hata", str(e))

    # ==============================================================================
    # 13. POMODORO VE BACKGROUND GÖREVLERİ
    # ==============================================================================
    def pomodoro_baslat_durdur(self):
        if self.pomodoro_aktif:
            self.pomodoro_aktif = False
            self.btn_pomo_basla.configure(text="Başla", **dugme("basari"))
            if self.pomodoro_id: self.after_cancel(self.pomodoro_id)
        else:
            self.pomodoro_aktif = True
            self.btn_pomo_basla.configure(text="Dur", **dugme("tehlike"))
            self.pomodoro_sayac()

    def pomodoro_mola(self):
        self.pomodoro_aktif = False
        if self.pomodoro_id: self.after_cancel(self.pomodoro_id)
        self.kalan_sure = 5 * 60 
        self.lbl_pomo_sure.configure(text="05:00", text_color=RENK["uyari_metin"])
        self.btn_pomo_basla.configure(text="Başla", **dugme("basari"))

    def pomodoro_sayac(self):
        if self.pomodoro_aktif and self.kalan_sure > 0:
            d, s = divmod(self.kalan_sure, 60)
            self.lbl_pomo_sure.configure(text=f"{d:02d}:{s:02d}")
            self.kalan_sure -= 1
            self.pomodoro_id = self.after(1000, self.pomodoro_sayac)
        elif self.kalan_sure == 0:
            self.pomodoro_aktif = False
            self.lbl_pomo_sure.configure(text="00:00")
            messagebox.showinfo("Odak Bitti", "Zaman doldu. Mola verebilirsin.")
            self.kalan_sure = 25 * 60

    def saati_baslat(self):
        self.lbl_saat.configure(text=datetime.now().strftime("%H:%M:%S"))
        self.after(1000, self.saati_baslat)

    def sistem_mesaj_gonder(self, msg, hata=False):
        self.lbl_sistem_mesaj.configure(text=f"[SİSTEM]: {msg}", text_color=RENK["tehlike_metin"] if hata else RENK["basari_metin"])
        # Önceki mesajın zamanlayıcısı yeni mesajı erken silmesin
        if self.mesaj_id: self.after_cancel(self.mesaj_id)
        self.mesaj_id = self.after(3000, lambda: self.lbl_sistem_mesaj.configure(text="[SİSTEM]: Beklemede.", text_color=RENK["soluk_metin"]))

    def istatistik_guncelle(self, event=None):
        m = self.text_icerik.get("1.0", "end-1c")
        self.lbl_istatistik.configure(text=f"Karakter: {len(m)} | Kelime: {len(m.split())}")

    def dil_guncelle(self): pass # Varsayılan Türkçe (Satır tasarrufu)

if __name__ == "__main__":
    app = NotJarvisApp()
    app.mainloop()