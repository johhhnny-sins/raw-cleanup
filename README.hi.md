# RAW Cleanup: बिना JPG वाली RAW फ़ोटो ढूँढें, JPG का नाम बदला हो तब भी

![RAW Cleanup शब्दों के सामने फ़ोटो फ़िल्म की एक रील](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · **हिन्दी** · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

RAW Cleanup वे RAW फ़ाइलें ढूँढता है जिन्हें आपने कभी JPG में एक्सपोर्ट नहीं किया, और उन्हें एक अलग फ़ोल्डर में ले जाता है, ताकि आप जाँचकर जगह खाली कर सकें। फ़ोटो का मिलान कैमरे और खींचने के समय से होता है, इसलिए Lightroom ने JPG के नाम बदल दिए हों तब भी यह काम करता है। यह कभी कुछ नहीं मिटाता।

<p align="center">
<a href="../../releases/latest/download/RawCleanup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-5B3FA8?style=for-the-badge&logoColor=white" alt="Windows के लिए डाउनलोड करें (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="टिप देकर सहयोग करें" height="46"></a>
</p>

**यही क्यों**

- **नाम बदली फ़ोटो भी ढूँढता है**: सिर्फ़ फ़ाइल का नाम नहीं, कैमरा और खींचने का समय भी मिलाता है
- **सावधान**: पक्का न हो तो RAW रख लेता है
- **मुफ़्त, undo के साथ**: फ़ाइलें हटाई नहीं, सिर्फ़ खिसकाई जाती हैं और एक कमांड से लौट आती हैं

> [!NOTE]
> **शुरुआती संस्करण (0.1)।** मिटाने से पहले हटाई गई फ़ाइलें देख लें। बिना JPG वाली RAW भी ऐसी फ़ोटो हो सकती है जो आपको चाहिए।

![डेमो: RAW Cleanup](images/demo.gif)

## क्या-क्या जाँचा गया

| सेटअप | नतीजा |
| --- | --- |
| एक इवेंट, 832 Nikon NEF फ़ाइलें और बदले हुए नाम वाली 288 JPG | सिमुलेशन में 285 एक्सपोर्ट की हुई और 547 बिना एक्सपोर्ट वाली मिलीं (16.6 GB) |
| उसी इवेंट की 21 NEF की कॉपियों पर हटाना और वापस लाना | 15 फ़ाइलें अपनी XMP के साथ हटीं, फिर सभी फ़ाइलें जस की तस लौट आईं |
| CR2, CR3, ARW, DNG, RW2, RAF, ORF और दूसरे फ़ॉर्मैट | फ़ाइल के नाम से पहचाने जाते हैं, असली फ़ोटो पर जाँच नहीं हुई |

## यह क्या करता है

- हर RAW और JPG से कैमरे का मॉडल और फ़ोटो का समय पढ़ता है, सेकंड के अंश तक।
- किसी JPG का कैमरा और समय, या फ़ाइल का नाम, एक जैसा हो तो RAW को रहने देता है।
- पक्का न हो तो RAW को रहने देता है, जैसे बर्स्ट में जब JPG में सेकंड का अंश न हो।
- XMP फ़ाइलों को उनकी RAW के साथ ले जाता है।

## ज़रूरी चीज़ें

| क्या | ज़रूरी? | कहाँ से मिलेगा |
| --- | --- | --- |
| Windows 10 / 11 | हाँ | Windows 11 पर जाँचा गया |
| ExifTool | हाँ | `winget install OliverBetz.ExifTool` |
| Python 3.11+ | नहीं | सिर्फ़ कोड सीधे चलाने के लिए: Python 3.11 या नया। ZIP के लिए इसकी ज़रूरत नहीं। |

## जल्दी शुरू करें

![चार कदम: चुनें, सिमुलेशन, हटाएँ, वापस लाएँ](images/steps.png)

1. ऊपर दिए कमांड से ExifTool इंस्टॉल करें।
2. ZIP डाउनलोड करके एक्सट्रैक्ट करें और **raw_cleanup.exe** खोलें।
3. पहले RAW वाला फ़ोल्डर, फिर एक्सपोर्ट की हुई JPG वाला फ़ोल्डर खींचकर लाएँ।
4. गिनती पढ़ें। फ़ाइलें हटाने के लिए `YES` लिखें।
5. `_not_exported` फ़ोल्डर जाँचें। पक्का होने पर उसे खुद मिटाएँ।

## आपका डेटा कैसे सुरक्षित रहता है

- फ़ाइलें उसी ड्राइव पर `<फ़ोल्डर>_not_exported` में जाती हैं। `--undo` उन्हें वापस ले आता है।
- कोई JPG न मिले, कुछ भी मेल न खाए, या ऐसी JPG हों जिनमें न तारीख हो और न मिलता-जुलता नाम, तो यह रुक जाता है।
- यह कभी कोई फ़ाइल ओवरराइट नहीं करता।
- कुछ भी अपलोड नहीं होता।

## कमांड लाइन

```powershell
git clone https://github.com/johhhnny-sins/raw-cleanup
cd raw-cleanup
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export" --run
py raw_cleanup.py "D:\Wedding\RAW" --undo
```

`--jpg` एक से ज़्यादा बार दे सकते हैं, जैसे एल्बम और सोशल मीडिया के एक्सपोर्ट के लिए।

## Claude Code, Codex या किसी और AI CLI के साथ इस्तेमाल

[`AGENTS.md`](AGENTS.md) AI एजेंट को बताता है कि सुरक्षित तरीके से काम कैसे करना है। क्लोन किए गए फ़ोल्डर में अपना टूल खोलें और यह पेस्ट करें:

> AGENTS.md पढ़ो। पहले सिमुलेशन चलाओ, नतीजा समझाओ और कुछ भी बदलने से पहले मुझसे पूछो।

## दूसरे टूल से तुलना

| टूल | कीमत | नाम बदली हुई JPG की RAW ढूँढता है? |
|---|---|---|
| **Raw Cleanup** | **मुफ़्त** | **हाँ, कैमरे और खींचने के समय से: असली टेस्ट में 288 में से 285** |
| [RAW and JPEG Pair Cleaner](https://flaviocopes.com/apps/raw-and-jpeg-pair-cleaner/) | $19 | नहीं, इसके अपने पेज के अनुसार |
| [dRAW](https://foxp.github.io/dRAW) | मुफ़्त | नहीं, यह फ़ाइल के नाम से मिलाता है |

30 दिसंबर 2026 को जाँचा गया। Pair Cleaner में विंडो है और यह Mac पर भी चलता है। Raw Cleanup कमांड लाइन से चलता है।

एक और असली इवेंट में 1,932 RAW फ़ाइलें (56 GB) जाँचने में 37 सेकंड लगे। दी गई 45 JPG में से किसी का नाम RAW जैसा नहीं था; Raw Cleanup ने 41 मिला लीं और उन्हीं सेकंडों की सभी 70 RAW रख लीं। बाकी 4 में खींचने की तारीख़ नहीं थी, इसलिए वह रुका और बता दिया।

## अक्सर पूछे जाने वाले सवाल

**बिना तारीख वाली JPG पर यह क्यों रुकता है?** क्योंकि उनकी RAW पहचानी नहीं जा सकतीं और बेकार दिखेंगी। मेटाडेटा के साथ एक्सपोर्ट करें, या वे फ़ाइलें इस शूट की न हों तो `--allow-undated` जोड़ें।

**क्या यह मेरा Lightroom कैटलॉग बदलता है?** नहीं। Lightroom हटाई गई फ़ोटो को गायब दिखाएगा। `--undo` उन्हें वापस ले आता है।

**क्या यह स्टार या रंग वाले लेबल देखता है?** नहीं। नियम एक ही है: एक्सपोर्ट की हुई JPG है या नहीं।

## और मुफ़्त टूल

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.hi.md): SD कार्ड को दो ड्राइव पर कॉपी करता है और हर फ़ाइल जाँचता है
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.hi.md): Lightroom Classic में एक साथ कई फ़ोटो का एक्सपोज़र और व्हाइट बैलेंस, आपकी अपनी एडिटिंग से सीखकर
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.hi.md): डिलीवर की गई JPG फ़ोटो को लगभग एक तिहाई आकार का बनाता है, वापस लाने की सुविधा के साथ
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.hi.md): Android फ़ोन की फ़ोटो USB से PC पर कॉपी करता है और जाँचता है
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.hi.md): ADB से Android के बेकार ऐप बंद करता है, बिना रूट, वापस चालू किए जा सकते हैं
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.hi.md): रूट किए हुए LG webOS टीवी की मेमोरी खाली करता है
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.hi.md): विदेशी रेडियो को आपके PC पर टेक्स्ट में बदलता है, Claude के लिए MCP सर्वर के साथ
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.hi.md): WordPress के पेज और पोस्ट का इतिहास Git में रखता है

## योगदान दें

[issue](../../issues) में कैमरे का मॉडल, RAW फ़ॉर्मैट और दिखा हुआ संदेश लिखें। ग्राहकों की फ़ोटो या `_raw_cleanup.csv` पोस्ट न करें, उसमें आपकी फ़ाइलों की सूची होती है।

कोई सवाल या सुझाव है? [Discussions](../../discussions) में लिखें।

## लाइसेंस

[PolyForm Noncommercial 1.0.0](LICENSE)। मुफ़्त, आपके अपने पैसे लेकर किए गए फ़ोटो और वीडियो काम के लिए भी। इसे बेचने, सेवा के रूप में देने या किसी व्यावसायिक उत्पाद में शामिल करने से पहले [issue](../../issues) में पूछें। यह स्वतंत्र प्रोजेक्ट है, Adobe, Nikon, Canon, Sony, ExifTool से इसका कोई संबंध नहीं। इस्तेमाल की ज़िम्मेदारी आपकी अपनी है।

बैनर की दोनों फ़ोटो ([मुख्य फ़ोटो](https://pixabay.com/photos/analog-background-black-camera-214500/), [अंगूठा दिखाता हाथ](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) Pixabay से ली गई हैं और उन पर [Pixabay का कंटेंट लाइसेंस](https://pixabay.com/service/license-summary/) लागू रहता है।
