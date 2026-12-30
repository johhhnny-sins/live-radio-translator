# Live Radio Translator: radio străin transformat în text pe PC, cu server MCP pentru Claude

![Un radio portabil cu tranzistori, în fața cuvintelor Live Radio Translator](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Română**

Live Radio Translator ascultă un post de radio online și scrie ce se spune, cu Whisper, pe calculatorul tău. Poate traduce singur în engleză. Cu Claude, poți întreba în limba ta ce s-a spus în ultimele minute.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-17695D?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Lasă un bacșiș" height="46"></a>
</p>

**De ce asta**

- **Făcut pentru radio în direct**: îi dai adresa postului și pornește
- **Îl întrebi pe Claude**: printr-un conector afli ce s-a spus în ultimele minute
- **Pe PC-ul tău**: vorbirea devine text local, iar sunetul nu se salvează

> [!NOTE]
> **Versiune timpurie (0.1).** Recunoașterea vocii greșește, mai ales la nume, la cifre și când e muzică pe fundal. Nu te baza pe ea pentru informații urgente sau oficiale.

![Demo: Live Radio Translator](images/demo.gif)

## Ce s-a testat

| Configurație | Rezultat |
| --- | --- |
| Un post de știri în franceză, modelul `small`, doar pe procesor | Text în franceză și o traducere în engleză utilizabilă |
| Serverul MCP, cu un client de test | A returnat transcrierea |
| Claude Desktop, intrare audio de pe placa de sunet, alte limbi | Netestate |

## Ce face

- Se conectează la fluxuri mp3, aac și m3u8 și se reconectează dacă fluxul se oprește.
- Recunoaște limba sau o folosește pe cea aleasă cu `--language`.
- Scrie textul la fiecare 15 secunde, cu ora.
- Îi dă lui Claude o singură unealtă, `radio_transcript`, cu textul din ultimele minute.

## Cerințe și dependențe

| Ce | Obligatoriu? | De unde îl iei |
| --- | --- | --- |
| Windows, macOS, Linux | Da | Testat pe Windows 11 |
| uv | Da | `winget install astral-sh.uv`. Aduce și Python, și pachetele. |
| Git | Da | `winget install Git.Git` |
| Modelul Whisper | Da | Se descarcă la prima rulare, cam 0,5 GB pentru `small` |
| Conexiune la internet | Da | Pentru fluxul radio |
| Claude Code sau Claude Desktop | Opțional | Pentru întrebări și traducere în alte limbi |

## Pornire rapidă

![Trei pași: flux, ascultare, traducere](images/steps.png)

1. Instalează uv cu comanda de mai sus și deschide un terminal nou.
2. Găsește adresa **fluxului**, nu a paginii web. De multe ori se termină în `.mp3`, `.aac` sau `.m3u8`.
3. Rulează prima comandă de mai jos și așteaptă să se descarce modelul.
4. Pentru engleză, adaugă `--english`. Pentru altă limbă, leagă conectorul la Claude Code cu ultima comandă, apoi întreabă: „Ce s-a spus la radio în ultimele 10 minute?”

## Ce îți protejează datele

- Sunetul e prelucrat pe calculatorul tău și nu se salvează.
- Textul stă în memorie și dispare când închizi programul.
- Dacă folosești Claude, textul pe care îl cere ajunge la Claude.
- Ascultă doar posturi și surse audio pe care ai voie să le folosești și nu le republica conținutul.

## Linia de comandă

```powershell
git clone https://github.com/johhhnny-sins/live-radio-translator
cd live-radio-translator
uv run radio.py --url https://example.com/live.mp3
uv run radio.py --url https://example.com/live.mp3 --english
uv run radio.py --url https://example.com/live.mp3 --language bg --model medium
uv run radio.py --devices
claude mcp add live-radio -- uv run "C:\path\to\radio.py" --url https://example.com/live.mp3 --mcp
```

Modelele, de la rapid la precis: `tiny`, `base`, `small`, `medium`, `large-v3`. Textul apare cu o întârziere de cel puțin 15 secunde.

## Folosire cu Claude Code, Codex sau alt AI din terminal

[`AGENTS.md`](AGENTS.md) îi spune agentului cum să lucreze în siguranță. Deschide unealta în folderul clonat și lipește:

> Citește AGENTS.md. Pornește radioul de la adresa asta, așteaptă primele rânduri, apoi spune-mi în limba mea despre ce vorbesc:

## Față de alte programe

| Unealtă | Spațiu pe Windows |
|---|---|
| **Live Radio Translator** | **Cam 0,8 GB, cu pachete și model** |
| [Buzz 1.4.5](https://github.com/chidiwilliams/buzz) | Descărcare de 2,7 GB, plus modelul |
| [LocalVocal 0.6.2](https://github.com/locaal-ai/obs-localvocal) | Descărcare de 100 MB, plus OBS |

Verificat pe 30 decembrie 2026. Buzz are fereastră și transcrie și fișiere sau microfonul. LocalVocal e pentru subtitrări în OBS. Unealta aceasta e făcută pentru radio în direct și se poate lega la Claude.

Primul text de la un post de radio: 6 pași aici, între 11 și 14 la Buzz, numărați din cele două ghiduri oficiale.

## Întrebări frecvente

**Rămâne în urma radioului.** Folosește un model mai mic: `--model base`.

**Textul e greșit.** Alege limba cu `--language` și încearcă `--model medium`.

**Poate traduce în limba mea?** Whisper traduce doar în engleză. Claude poate traduce textul în alte limbi.

**Are nevoie de placă video?** Nu, rulează pe procesor.

## Alte unelte gratuite

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ro.md): Copiază cardurile SD pe două discuri și verifică fiecare fișier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ro.md): Expunere și temperatură de culoare în serie în Lightroom Classic, învățate din editările tale
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ro.md): Găsește pozele RAW pe care nu le-ai exportat și le mută separat
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ro.md): Face pozele JPG livrate de vreo trei ori mai mici, cu anulare
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ro.md): Copiază pozele de pe un telefon Android pe PC prin USB, cu verificare
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ro.md): Oprește aplicațiile inutile de pe Android prin ADB, fără root, reversibil
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ro.md): Eliberează memorie pe un televizor LG webOS cu root
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ro.md): Păstrează în Git istoricul paginilor și articolelor WordPress

## Contribuie

Deschide un [issue](../../issues) cu adresa fluxului, limba și mesajul primit.

Ai o întrebare sau o idee? Scrie în [Discussions](../../discussions).

## Licență

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit pentru folosire necomercială. Pentru folosire comercială, anunță întâi printr-un [issue](../../issues). Proiect independent, fără legătură cu OpenAI, Anthropic, RFI. Îl folosești pe propria răspundere.

Bannerul folosește două poze de pe Pixabay ([poza principală](https://pixabay.com/photos/transistor-radio-receiver-portable-2666935/), [mâna cu degetul mare ridicat](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), care rămân sub [licența Pixabay](https://pixabay.com/service/license-summary/).
