# Live Radio Translator: विदेशी रेडियो को अपने PC पर टेक्स्ट में बदलें, Claude के लिए MCP सर्वर के साथ

![Live Radio Translator शब्दों के सामने एक पोर्टेबल ट्रांज़िस्टर रेडियो](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · **हिन्दी** · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Live Radio Translator इंटरनेट रेडियो सुनता है और आपके अपने कंप्यूटर पर Whisper की मदद से बोली गई बातें लिखता है। अंग्रेज़ी में अनुवाद यह खुद कर सकता है। Claude के साथ आप अपनी भाषा में पूछ सकते हैं कि पिछले कुछ मिनटों में क्या कहा गया।

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-17695D?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="टिप देकर सहयोग करें" height="46"></a>
</p>

**यही क्यों**

- **लाइव रेडियो के लिए बना**: स्ट्रीम का पता दें और यह शुरू हो जाता है
- **Claude से पूछें**: कनेक्टर से पूछ सकते हैं कि पिछले मिनटों में क्या कहा गया
- **आपके PC पर**: आवाज़ वहीं टेक्स्ट बनती है और सेव नहीं होती

> [!NOTE]
> **शुरुआती संस्करण (0.1)।** आवाज़ पहचानने में गलतियाँ होती हैं, खासकर नामों, संख्याओं और पीछे बजते संगीत में। ज़रूरी या आधिकारिक जानकारी के लिए इस पर भरोसा न करें।

![डेमो: Live Radio Translator](images/demo.gif)

## क्या-क्या जाँचा गया

| सेटअप | नतीजा |
| --- | --- |
| एक फ़्रेंच न्यूज़ स्टेशन, `small` मॉडल, सिर्फ़ प्रोसेसर | फ़्रेंच टेक्स्ट और काम चलाने लायक अंग्रेज़ी अनुवाद मिला |
| MCP सर्वर, एक टेस्ट क्लाइंट के साथ | ट्रांसक्रिप्ट मिल गई |
| Claude Desktop, साउंड कार्ड से ऑडियो इनपुट, दूसरी भाषाएँ | जाँच नहीं हुई |

## यह क्या करता है

- mp3, aac और m3u8 स्ट्रीम से जुड़ता है और स्ट्रीम रुकने पर दोबारा जुड़ता है।
- भाषा खुद पहचानता है, या `--language` से दी गई भाषा इस्तेमाल करता है।
- हर 15 सेकंड में समय के साथ टेक्स्ट लिखता है।
- Claude को एक टूल देता है, `radio_transcript`, जिसमें पिछले कुछ मिनटों का टेक्स्ट होता है।

## ज़रूरी चीज़ें

| क्या | ज़रूरी? | कहाँ से मिलेगा |
| --- | --- | --- |
| Windows, macOS, Linux | हाँ | Windows 11 पर जाँचा गया |
| uv | हाँ | `winget install astral-sh.uv`। Python और पैकेज भी यही लाता है। |
| Git | हाँ | `winget install Git.Git` |
| Whisper मॉडल | हाँ | पहली बार चलाने पर डाउनलोड होता है, `small` लगभग 0.5 GB |
| इंटरनेट कनेक्शन | हाँ | रेडियो स्ट्रीम के लिए |
| Claude Code या Claude Desktop | वैकल्पिक | सवाल पूछने और दूसरी भाषाओं में अनुवाद के लिए |

## जल्दी शुरू करें

![तीन कदम: स्ट्रीम, सुनना, अनुवाद](images/steps.png)

1. ऊपर दिए कमांड से uv इंस्टॉल करें और नया टर्मिनल खोलें।
2. वेब पेज का नहीं, **स्ट्रीम** का पता ढूँढें। यह अक्सर `.mp3`, `.aac` या `.m3u8` पर खत्म होता है।
3. नीचे दिया पहला कमांड चलाएँ और मॉडल डाउनलोड होने तक रुकें।
4. अंग्रेज़ी के लिए `--english` जोड़ें। किसी और भाषा के लिए आखिरी कमांड से इसे Claude Code से जोड़ें और पूछें: “पिछले 10 मिनट में रेडियो पर क्या कहा गया?”

## आपका डेटा कैसे सुरक्षित रहता है

- आवाज़ आपके कंप्यूटर पर ही प्रोसेस होती है और सेव नहीं होती।
- टेक्स्ट सिर्फ़ मेमोरी में रहता है और प्रोग्राम बंद करने पर मिट जाता है।
- Claude इस्तेमाल करने पर उसका माँगा हुआ टेक्स्ट Claude को भेजा जाता है।
- सिर्फ़ वही स्टेशन और ऑडियो सुनें जिनकी आपको अनुमति है, और उनकी सामग्री दोबारा प्रकाशित न करें।

## कमांड लाइन

```powershell
git clone https://github.com/johhhnny-sins/live-radio-translator
cd live-radio-translator
uv run radio.py --url https://example.com/live.mp3
uv run radio.py --url https://example.com/live.mp3 --english
uv run radio.py --url https://example.com/live.mp3 --language bg --model medium
uv run radio.py --devices
claude mcp add live-radio -- uv run "C:\path\to\radio.py" --url https://example.com/live.mp3 --mcp
```

मॉडल, तेज़ से सटीक के क्रम में: `tiny`, `base`, `small`, `medium`, `large-v3`। टेक्स्ट कम से कम 15 सेकंड की देरी से आता है।

## Claude Code, Codex या किसी और AI CLI के साथ इस्तेमाल

[`AGENTS.md`](AGENTS.md) AI एजेंट को बताता है कि सुरक्षित तरीके से काम कैसे करना है। क्लोन किए गए फ़ोल्डर में अपना टूल खोलें और यह पेस्ट करें:

> AGENTS.md पढ़ो। इस पते वाला रेडियो शुरू करो, पहली कुछ पंक्तियाँ आने दो, फिर मेरी भाषा में बताओ कि वे किस बारे में बात कर रहे हैं:

## दूसरे टूल से तुलना

| टूल | Windows पर जगह |
|---|---|
| **Live Radio Translator** | **करीब 0.8 GB, पैकेज और मॉडल समेत** |
| [Buzz 1.4.5](https://github.com/chidiwilliams/buzz) | 2.7 GB डाउनलोड, मॉडल अलग |
| [LocalVocal 0.6.2](https://github.com/locaal-ai/obs-localvocal) | 100 MB डाउनलोड, OBS अलग |

30 दिसंबर 2026 को जाँचा गया। Buzz में विंडो है और यह फ़ाइलें और माइक्रोफ़ोन भी सँभालता है। LocalVocal, OBS में कैप्शन के लिए है। यह टूल लाइव रेडियो के लिए है और Claude से जुड़ सकता है।

रेडियो स्टेशन से पहला टेक्स्ट: यहाँ 6 कदम, Buzz में 11 से 14, दोनों की आधिकारिक गाइड के हिसाब से।

## अक्सर पूछे जाने वाले सवाल

**यह रेडियो से पीछे रह जाता है।** छोटा मॉडल इस्तेमाल करें: `--model base`।

**टेक्स्ट गलत है।** `--language` से भाषा बताएँ और `--model medium` आज़माएँ।

**क्या यह मेरी भाषा में अनुवाद कर सकता है?** Whisper सिर्फ़ अंग्रेज़ी में अनुवाद करता है। दूसरी भाषाओं में अनुवाद Claude कर सकता है।

**क्या ग्राफ़िक्स कार्ड चाहिए?** नहीं, यह प्रोसेसर पर चलता है।

## और मुफ़्त टूल

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.hi.md): SD कार्ड को दो ड्राइव पर कॉपी करता है और हर फ़ाइल जाँचता है
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.hi.md): Lightroom Classic में एक साथ कई फ़ोटो का एक्सपोज़र और व्हाइट बैलेंस, आपकी अपनी एडिटिंग से सीखकर
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.hi.md): वे RAW फ़ोटो ढूँढता है जिन्हें आपने कभी एक्सपोर्ट नहीं किया और उन्हें अलग रखता है
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.hi.md): डिलीवर की गई JPG फ़ोटो को लगभग एक तिहाई आकार का बनाता है, वापस लाने की सुविधा के साथ
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.hi.md): Android फ़ोन की फ़ोटो USB से PC पर कॉपी करता है और जाँचता है
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.hi.md): ADB से Android के बेकार ऐप बंद करता है, बिना रूट, वापस चालू किए जा सकते हैं
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.hi.md): रूट किए हुए LG webOS टीवी की मेमोरी खाली करता है
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.hi.md): WordPress के पेज और पोस्ट का इतिहास Git में रखता है

## योगदान दें

[issue](../../issues) में स्ट्रीम का पता, भाषा और दिखा हुआ संदेश लिखें।

कोई सवाल या सुझाव है? [Discussions](../../discussions) में लिखें।

## लाइसेंस

[PolyForm Noncommercial 1.0.0](LICENSE)। गैर-व्यावसायिक उपयोग के लिए मुफ़्त। व्यावसायिक उपयोग के लिए पहले [issue](../../issues) में पूछें। यह स्वतंत्र प्रोजेक्ट है, OpenAI, Anthropic, RFI से इसका कोई संबंध नहीं। इस्तेमाल की ज़िम्मेदारी आपकी अपनी है।

बैनर की दोनों फ़ोटो ([मुख्य फ़ोटो](https://pixabay.com/photos/transistor-radio-receiver-portable-2666935/), [अंगूठा दिखाता हाथ](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) Pixabay से ली गई हैं और उन पर [Pixabay का कंटेंट लाइसेंस](https://pixabay.com/service/license-summary/) लागू रहता है।
