<h1 align="center">not. Jarvis</h1>

<p align="center">الملاحظات وكانبان والتقويم والعادات والمالية في نافذة واحدة.</p>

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

<div dir="rtl">

‏not. Jarvis ‏(Efe-Not-Ultimate) تطبيق إنتاجية لسطح المكتب مبني بلغة Python ومكتبة CustomTkinter. تبقى بياناتك على حاسوبك في قاعدة بيانات SQLite.

## الميزات

- **الملاحظات:** مجلدات وبحث وخط عريض ومائل وتصدير إلى <code dir="ltr">.txt</code>.
- **كانبان:** أعمدة للمهام المطلوبة والجارية والمنتهية.
- **التقويم:** عرض شهري مع أحداث لكل يوم.
- **العادات والمالية:** متابعة يومية للعادات والدخل والمصروفات والرصيد.
- **الرسوم البيانية:** أعمدة ودائرة وحلقة وخطوط دون مكتبة رسوم.
- **التركيز والصوت:** مؤقت بومودورو لمدة 25 دقيقة وقراءة الملاحظات بصوت عالٍ.
- **النسخ الاحتياطي والمظهر:** نسخ قاعدة البيانات إلى مجلد تختاره، ومظهر داكن وفاتح.

## التثبيت

يتطلب Python 3.

</div>

```bash
git clone https://github.com/EOzelkara/Efe-Not-Ultimate.git
cd Efe-Not-Ultimate
python -m pip install -r requirements.txt
```

<div dir="rtl">

## الاستخدام

شغّل التطبيق. تُنشأ قاعدة البيانات <code dir="ltr">jarvis_os_v8.db</code> في المجلد الذي تشغّله منه.

</div>

```bash
python app.py
```

<div dir="rtl">

لرسم مخطط، اضغط **Jarvis Render** في شاشة الملاحظات واكتب في كل سطر زوجًا بالشكل <code dir="ltr">name, value</code>. لا يُفتح مجلد **Gizli Kasa** (الخزنة) إلا إذا حددت كلمة مرور قبل التشغيل، مثال في PowerShell: <code dir="ltr">$env:JARVIS_KASA_SIFRESI = "..."</code>.

</div>

<div dir="rtl">

## بنية المشروع

</div>

```text
app.py
requirements.txt
docs/
```

<div dir="rtl">

## القيود المعروفة

- **الخزنة لا تشفّر شيئًا:** كلمة المرور تقيّد الوصول في الواجهة فقط. لا تحفظ فيها كلمات مرور أو بيانات حساسة.
- الواجهة باللغة التركية.
- لا توجد اختبارات آلية بعد.

## المساهمات والمصادر

من إعداد Efe. استُخدمت أدوات الذكاء الاصطناعي في إعداد المشروع ووثائقه.

## الترخيص

منشور بموجب [ترخيص MIT](LICENSE).

---

<sub>هذه الترجمة آلية.</sub>

</div>
