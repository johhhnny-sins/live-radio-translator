<div dir="rtl">

# أداة Live Radio Translator: تحويل الإذاعات الأجنبية إلى نص على حاسوبك مع خادم MCP لـ Claude

![مذياع ترانزستور محمول أمام عبارة Live Radio Translator](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · **العربية** · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

تستمع أداة Live Radio Translator إلى إذاعة على الإنترنت وتكتب ما يُقال باستخدام Whisper على حاسوبك. يمكنها الترجمة إلى الإنجليزية وحدها. ومع Claude يمكنك أن تسأل بلغتك عمّا قيل في الدقائق الأخيرة.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-17695D?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="اترك إكرامية" height="46"></a>
</p>

**لماذا هذه الأداة**

- **مصممة للراديو المباشر**: أعطها عنوان البث فتبدأ
- **اسأل Claude عنه**: يتيح لك موصل أن تسأل عما قيل في الدقائق الأخيرة
- **على حاسوبك**: يتحول الكلام إلى نص محليًا ولا يُحفظ الصوت

> **إصدار مبكر (0.1).** يخطئ التعرف على الكلام أحيانًا، خصوصًا في الأسماء والأرقام وعند وجود موسيقى في الخلفية. لا تعتمد عليه في المعلومات العاجلة أو الرسمية.

![عرض توضيحي: Live Radio Translator](images/demo.gif)

## ما الذي جرى اختباره

| البيئة | النتيجة |
| --- | --- |
| إذاعة إخبارية فرنسية، نموذج `small`، بالمعالج فقط | نص بالفرنسية وترجمة إنجليزية مفهومة |
| خادم MCP مع برنامج عميل للاختبار | أعاد النص المكتوب |
| تطبيق Claude Desktop ومدخل الصوت من بطاقة الصوت واللغات الأخرى | لم تُختبر |

## ماذا تفعل الأداة

- تتصل ببث mp3 وaac وm3u8، وتعيد الاتصال إذا انقطع البث.
- تتعرف على اللغة تلقائيًا أو تستخدم اللغة التي تحددها بالخيار `--language`.
- تكتب النص كل 15 ثانية مع الوقت.
- توفّر لـ Claude أداة واحدة هي `radio_transcript` تعيد نص الدقائق الأخيرة.

## المتطلبات والاعتماديات

| العنصر | ضروري؟ | كيف تحصل عليه |
| --- | --- | --- |
| Windows, macOS, Linux | نعم | جرى الاختبار على Windows 11 |
| أداة uv | نعم | `winget install astral-sh.uv`. وهي تجلب Python والحزم أيضًا. |
| أداة Git | نعم | `winget install Git.Git` |
| نموذج Whisper | نعم | يُنزَّل عند أول تشغيل، نحو 0.5 غيغابايت لنموذج `small` |
| اتصال بالإنترنت | نعم | لاستقبال البث |
| تطبيق Claude Code أو Claude Desktop | اختياري | لطرح الأسئلة والترجمة إلى لغات أخرى |

## البدء السريع

![ثلاث خطوات: البث ثم الاستماع ثم الترجمة](images/steps.png)

1. ثبّت uv بالأمر أعلاه وافتح نافذة أوامر جديدة.
2. ابحث عن عنوان **البث** لا عنوان صفحة الويب. غالبًا ما ينتهي بـ `.mp3` أو `.aac` أو `.m3u8`.
3. شغّل الأمر الأول أدناه وانتظر تنزيل النموذج.
4. أضف `--english` للترجمة إلى الإنجليزية. وللغة أخرى اربط الأداة بـ Claude Code بالأمر الأخير ثم اسأل: «ماذا قيل في الإذاعة خلال آخر 10 دقائق؟»

## كيف تُحمى بياناتك

- يُعالَج الصوت على حاسوبك ولا يُحفظ.
- يبقى النص في الذاكرة فقط ويختفي عند إغلاق البرنامج.
- إذا استخدمت Claude فإن النص الذي يطلبه يُرسل إلى Claude.
- استمع فقط إلى الإذاعات والمصادر المسموح لك باستخدامها، ولا تُعد نشر محتواها.

## سطر الأوامر

<div dir="ltr">

```powershell
git clone https://github.com/johhhnny-sins/live-radio-translator
cd live-radio-translator
uv run radio.py --url https://example.com/live.mp3
uv run radio.py --url https://example.com/live.mp3 --english
uv run radio.py --url https://example.com/live.mp3 --language bg --model medium
uv run radio.py --devices
claude mcp add live-radio -- uv run "C:\path\to\radio.py" --url https://example.com/live.mp3 --mcp
```

</div>

النماذج من الأسرع إلى الأدق: `tiny` ثم `base` ثم `small` ثم `medium` ثم `large-v3`. يصل النص متأخرًا 15 ثانية على الأقل.

## الاستخدام مع Claude Code أو Codex أو أداة ذكاء اصطناعي أخرى

يشرح الملف [`AGENTS.md`](AGENTS.md) للوكيل كيف يعمل بأمان. افتح أداتك داخل المجلد المستنسخ والصق ما يلي:

> اقرأ الملف AGENTS.md. شغّل الإذاعة من هذا العنوان وانتظر الأسطر الأولى، ثم أخبرني بلغتي عمّا يتحدثون:

## مقارنة بأدوات أخرى

| الأداة | المساحة على Windows |
|---|---|
| **Live Radio Translator** | **نحو 0.8 GB مع الحزم والنموذج** |
| [Buzz 1.4.5](https://github.com/chidiwilliams/buzz) | تنزيل 2.7 GB إضافةً إلى النموذج |
| [LocalVocal 0.6.2](https://github.com/locaal-ai/obs-localvocal) | تنزيل 100 MB إضافةً إلى OBS |

جرى التحقق في 30 ديسمبر 2026. توفر Buzz نافذة وتتعامل أيضًا مع الملفات والميكروفون. أداة LocalVocal مخصصة للترجمة النصية داخل OBS. صُممت هذه الأداة للراديو المباشر ويمكنها الاتصال بـ Claude.

أول نص من محطة راديو: 6 خطوات هنا، ومن 11 إلى 14 في Buzz، وفق الدليلين الرسميين.

## الأسئلة الشائعة

**ماذا أفعل إذا تأخرت عن البث؟** استخدم نموذجًا أصغر: `--model base`.

**ماذا أفعل إذا كان النص خاطئًا؟** حدّد اللغة بالخيار `--language` وجرّب `--model medium`.

**هل يمكنها الترجمة إلى لغتي؟** نموذج Whisper يترجم إلى الإنجليزية فقط، ويستطيع Claude ترجمة النص إلى لغات أخرى.

**هل تحتاج إلى بطاقة رسومات؟** لا، تعمل على المعالج.

## المزيد من الأدوات المجانية

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ar.md): نسخ بطاقات SD إلى قرصين والتحقق من كل ملف
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ar.md): ضبط التعريض وتوازن اللون الأبيض دفعة واحدة في Lightroom Classic، بالتعلّم من تعديلاتك
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ar.md): العثور على صور RAW التي لم تصدّرها ونقلها إلى مجلد منفصل
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ar.md): تصغير صور JPG المسلَّمة إلى نحو الثلث، مع إمكانية التراجع
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ar.md): نسخ الصور من هاتف Android إلى الحاسوب عبر USB مع التحقق منها
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ar.md): تعطيل تطبيقات Android غير الضرورية عبر ADB، دون روت وقابل للتراجع
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ar.md): تحرير الذاكرة على تلفاز LG webOS يعمل بصلاحيات الروت
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ar.md): حفظ سجل صفحات ومقالات WordPress في Git

## المساهمة

افتح [issue](../../issues) واذكر عنوان البث واللغة والرسالة التي ظهرت.

لديك سؤال أو فكرة؟ اكتب في [Discussions](../../discussions).

## الترخيص

رخصة [PolyForm Noncommercial 1.0.0](LICENSE). مجاني للاستخدام غير التجاري. للاستخدام التجاري، اسأل أولًا عبر [issue](../../issues). مشروع مستقل لا علاقة له بـ OpenAI, Anthropic, RFI. الاستخدام على مسؤوليتك.

صورتا اللافتة ([الصورة الرئيسية](https://pixabay.com/photos/transistor-radio-receiver-portable-2666935/) و[يد بإبهام مرفوع](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) من Pixabay، وتبقيان خاضعتين لـ[رخصة محتوى Pixabay](https://pixabay.com/service/license-summary/).

</div>
