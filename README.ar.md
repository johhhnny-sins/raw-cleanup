<div dir="rtl">

# أداة RAW Cleanup: العثور على صور RAW التي لا يقابلها JPG حتى لو تغيّر اسمه

![شريط فيلم فوتوغرافي أمام عبارة RAW Cleanup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · **العربية** · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

تعثر أداة RAW Cleanup على ملفات RAW التي لم تصدّرها قط إلى JPG وتنقلها إلى مجلد منفصل، لتراجعها وتحرّر المساحة. تطابق الصور حسب الكاميرا ووقت الالتقاط، ولذلك تعمل حتى لو غيّر Lightroom أسماء ملفات JPG. ولا تحذف أي شيء أبدًا.

<p align="center">
<a href="../../releases/latest/download/RawCleanup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-5B3FA8?style=for-the-badge&logoColor=white" alt="تنزيل لنظام Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="اترك إكرامية" height="46"></a>
</p>

**لماذا هذه الأداة**

- **تجد الصور التي تغيّر اسمها**: تقارن الكاميرا ووقت الالتقاط، لا اسم الملف فقط
- **حذرة**: إذا لم تكن متأكدة، تُبقي ملف RAW
- **مجانية مع إمكانية التراجع**: تُنقل الملفات ولا تُحذف، ويعيدها أمر واحد

> **إصدار مبكر (0.1).** راجع الملفات المنقولة قبل حذفها. فقد يكون ملف RAW بلا JPG صورةً ما زلت تريدها.

![عرض توضيحي: RAW Cleanup](images/demo.gif)

## ما الذي جرى اختباره

| البيئة | النتيجة |
| --- | --- |
| مناسبة واحدة، 832 ملف NEF من Nikon و288 ملف JPG بأسماء مغيّرة | وجدت المحاكاة 285 ملفًا مصدَّرًا و547 غير مصدَّر (16.6 غيغابايت) |
| النقل والتراجع على نسخ من 21 ملف NEF من المناسبة نفسها | نُقل 15 ملفًا مع ملفات XMP الخاصة بها، ثم عادت كل الملفات مطابقة تمامًا |
| صيغ CR2 وCR3 وARW وDNG وRW2 وRAF وORF وغيرها | تُعرف من اسم الملف، ولم تُختبر بصور حقيقية |

## ماذا تفعل الأداة

- تقرأ من كل ملف RAW وJPG طراز الكاميرا ووقت الالتقاط بأجزاء الثانية.
- تُبقي ملف RAW إذا وُجد JPG بالكاميرا والوقت نفسيهما أو بالاسم نفسه.
- تُبقي ملف RAW عند الشك، مثل اللقطات المتتابعة حين لا يتضمن JPG أجزاء الثانية.
- تنقل ملفات XMP مع ملف RAW الخاص بها.

## المتطلبات والاعتماديات

| العنصر | ضروري؟ | كيف تحصل عليه |
| --- | --- | --- |
| Windows 10 / 11 | نعم | جرى الاختبار على Windows 11 |
| برنامج ExifTool | نعم | `winget install OliverBetz.ExifTool` |
| Python 3.11+ | لا | يلزم Python 3.11 أو أحدث لتشغيل الشيفرة مباشرةً فقط. نسخة ZIP لا تحتاج إليه. |

## البدء السريع

![أربع خطوات: الاختيار ثم المحاكاة ثم النقل ثم التراجع](images/steps.png)

1. ثبّت ExifTool بالأمر أعلاه.
2. نزّل ملف ZIP وفك ضغطه ثم افتح **raw_cleanup.exe**.
3. اسحب مجلد RAW ثم المجلد الذي يحتوي على ملفات JPG المصدَّرة.
4. اقرأ نتيجة العدّ. اكتب `YES` لنقل الملفات.
5. راجع مجلد `_not_exported` واحذفه بنفسك عندما تتأكد.

## كيف تُحمى بياناتك

- تُنقل الملفات إلى `<المجلد>_not_exported` على القرص نفسه، ويعيدها `--undo`.
- تتوقف الأداة إذا لم تجد أي JPG، أو إذا لم يتطابق شيء، أو إذا وُجدت ملفات JPG بلا تاريخ ولا اسم مطابق.
- لا تستبدل أي ملف أبدًا.
- لا يُرفع أي شيء إلى الإنترنت.

## سطر الأوامر

<div dir="ltr">

```powershell
git clone https://github.com/johhhnny-sins/raw-cleanup
cd raw-cleanup
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export" --run
py raw_cleanup.py "D:\Wedding\RAW" --undo
```

</div>

يمكنك استخدام `--jpg` أكثر من مرة، مثلًا لملفات الألبوم وملفات التواصل الاجتماعي.

## الاستخدام مع Claude Code أو Codex أو أداة ذكاء اصطناعي أخرى

يشرح الملف [`AGENTS.md`](AGENTS.md) للوكيل كيف يعمل بأمان. افتح أداتك داخل المجلد المستنسخ والصق ما يلي:

> اقرأ الملف AGENTS.md. شغّل المحاكاة واشرح لي النتيجة، واسألني قبل أن تغيّر أي شيء.

## مقارنة بأدوات أخرى

| الأداة | السعر | هل تجد ملف RAW لصورة JPG أُعيدت تسميتها؟ |
|---|---|---|
| **Raw Cleanup** | **مجاني** | **نعم، حسب الكاميرا ووقت الالتقاط: 285 من 288 في اختبار حقيقي** |
| [RAW and JPEG Pair Cleaner](https://flaviocopes.com/apps/raw-and-jpeg-pair-cleaner/) | $19 | لا، بحسب صفحتها |
| [dRAW](https://foxp.github.io/dRAW) | مجاني | لا، تطابق الملفات حسب الاسم |

جرى التحقق في 30 ديسمبر 2026. توفر Pair Cleaner نافذة وتعمل على Mac أيضًا. أما Raw Cleanup فتعمل من سطر الأوامر.

في مناسبة حقيقية أخرى استغرق فحص 1,932 ملف RAW (56 GB) 37 ثانية. لم يحمل أي من ملفات JPG المسلَّمة وعددها 45 اسم ملف RAW، ومع ذلك طابقت Raw Cleanup منها 41 وأبقت جميع ملفات RAW السبعين الملتقطة في الثواني نفسها. أما الأربعة الباقية فبلا تاريخ التقاط، فتوقفت الأداة ونبّهت إلى ذلك.

## الأسئلة الشائعة

**لماذا تتوقف عند ملفات JPG التي لا تحمل تاريخًا؟** لأنه لا يمكن التعرف على ملفات RAW الخاصة بها فتبدو غير مستخدمة. صدّر الصور مع البيانات الوصفية، أو أضف `--allow-undated` إذا لم تكن تلك الملفات من جلسة التصوير هذه.

**هل تغيّر كتالوج Lightroom؟** لا. سيعرض Lightroom الصور المنقولة على أنها مفقودة، ويعيدها `--undo`.

**هل تراعي النجوم أو ملصقات الألوان؟** لا. القاعدة الوحيدة هي وجود ملف JPG مصدَّر.

## المزيد من الأدوات المجانية

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ar.md): نسخ بطاقات SD إلى قرصين والتحقق من كل ملف
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ar.md): ضبط التعريض وتوازن اللون الأبيض دفعة واحدة في Lightroom Classic، بالتعلّم من تعديلاتك
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ar.md): تصغير صور JPG المسلَّمة إلى نحو الثلث، مع إمكانية التراجع
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ar.md): نسخ الصور من هاتف Android إلى الحاسوب عبر USB مع التحقق منها
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ar.md): تعطيل تطبيقات Android غير الضرورية عبر ADB، دون روت وقابل للتراجع
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ar.md): تحرير الذاكرة على تلفاز LG webOS يعمل بصلاحيات الروت
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ar.md): تحويل الإذاعات الأجنبية إلى نص على حاسوبك، مع خادم MCP لـ Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ar.md): حفظ سجل صفحات ومقالات WordPress في Git

## المساهمة

افتح [issue](../../issues) واذكر طراز الكاميرا وصيغة RAW والرسالة التي ظهرت. لا تنشر صور العملاء ولا `_raw_cleanup.csv` الذي يحتوي على قائمة ملفاتك.

لديك سؤال أو فكرة؟ اكتب في [Discussions](../../discussions).

## الترخيص

رخصة [PolyForm Noncommercial 1.0.0](LICENSE). مجاني، حتى في أعمال التصوير والفيديو المدفوعة التي تنفّذها بنفسك. إذا أردت بيعه أو تقديمه كخدمة أو دمجه في منتج تجاري، فاسأل أولًا عبر [issue](../../issues). مشروع مستقل لا علاقة له بـ Adobe, Nikon, Canon, Sony, ExifTool. الاستخدام على مسؤوليتك.

صورتا اللافتة ([الصورة الرئيسية](https://pixabay.com/photos/analog-background-black-camera-214500/) و[يد بإبهام مرفوع](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) من Pixabay، وتبقيان خاضعتين لـ[رخصة محتوى Pixabay](https://pixabay.com/service/license-summary/).

</div>
