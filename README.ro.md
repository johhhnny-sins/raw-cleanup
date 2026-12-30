# RAW Cleanup: găsește RAW-urile fără JPG, chiar dacă JPG-ul a fost redenumit

![Un film foto desfășurat, în fața cuvintelor RAW Cleanup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Română**

RAW Cleanup găsește fișierele RAW pe care nu le-ai exportat niciodată în JPG și le mută într-un folder separat, ca să le verifici și să eliberezi spațiu. Potrivește pozele după aparat și ora cadrului, deci merge și când Lightroom a redenumit JPG-urile. Nu șterge niciodată nimic.

<p align="center">
<a href="../../releases/latest/download/RawCleanup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-5B3FA8?style=for-the-badge&logoColor=white" alt="Descarcă pentru Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Lasă un bacșiș" height="46"></a>
</p>

**De ce asta**

- **Găsește și pozele redenumite**: compară aparatul și ora fotografierii, nu doar numele fișierului
- **Prudent**: când nu e sigur, păstrează RAW-ul
- **Gratuit, cu anulare**: fișierele sunt mutate, niciodată șterse, iar o comandă le aduce înapoi

> [!NOTE]
> **Versiune timpurie (0.1).** Uită-te prin fișierele mutate înainte să le ștergi. Un RAW fără JPG poate fi totuși o poză pe care o vrei.

![Demo: RAW Cleanup](images/demo.gif)

## Ce s-a testat

| Configurație | Rezultat |
| --- | --- |
| Un eveniment, 832 de fișiere NEF Nikon și 288 de JPG-uri redenumite | Simularea a găsit 285 exportate și 547 neexportate (16,6 GB) |
| Mutare și anulare pe copii ale 21 de NEF-uri de la același eveniment | 15 mutate, împreună cu fișierele XMP; apoi toate au revenit identice |
| CR2, CR3, ARW, DNG, RW2, RAF, ORF și alte formate | Recunoscute după numele fișierului, netestate cu poze reale |

## Ce face

- Citește din fiecare RAW și JPG modelul aparatului și ora cadrului, cu fracțiuni de secundă.
- Păstrează RAW-ul dacă există un JPG cu același aparat și aceeași oră sau cu același nume.
- Păstrează RAW-ul când nu e sigur, de exemplu la o rafală, dacă JPG-ul nu are fracțiunea de secundă.
- Mută fișierele XMP împreună cu RAW-ul lor.

## Cerințe și dependențe

| Ce | Obligatoriu? | De unde îl iei |
| --- | --- | --- |
| Windows 10 / 11 | Da | Testat pe Windows 11 |
| ExifTool | Da | `winget install OliverBetz.ExifTool` |
| Python 3.11+ | Nu | Doar ca să rulezi codul: Python 3.11 sau mai nou. ZIP-ul nu are nevoie de el. |

## Pornire rapidă

![Patru pași: alegi, simulezi, muți, anulezi](images/steps.png)

1. Instalează ExifTool cu comanda de mai sus.
2. Descarcă ZIP-ul, dezarhivează-l și deschide **raw_cleanup.exe**.
3. Trage în fereastră folderul cu RAW-uri, apoi folderul cu JPG-urile exportate.
4. Citește numărătoarea. Scrie `YES` ca să muți fișierele.
5. Verifică folderul `_not_exported`. Îl ștergi tu, când ești sigur.

## Ce îți protejează datele

- Fișierele sunt mutate în `<folder>_not_exported`, pe același disc. `--undo` le aduce înapoi.
- Se oprește dacă nu găsește niciun JPG, dacă nu se potrivește nimic sau dacă unele JPG-uri nu au nici dată, nici nume potrivit.
- Nu suprascrie niciodată un fișier.
- Nimic nu se încarcă pe internet.

## Linia de comandă

```powershell
git clone https://github.com/johhhnny-sins/raw-cleanup
cd raw-cleanup
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export" --run
py raw_cleanup.py "D:\Wedding\RAW" --undo
```

Poți folosi `--jpg` de mai multe ori, de exemplu pentru exportul de album și cel de social media.

## Folosire cu Claude Code, Codex sau alt AI din terminal

[`AGENTS.md`](AGENTS.md) îi spune agentului cum să lucreze în siguranță. Deschide unealta în folderul clonat și lipește:

> Citește AGENTS.md. Rulează simularea, explică-mi rezultatul și întreabă-mă înainte să schimbi ceva.

## Față de alte programe

| Unealtă | Preț | Găsește RAW-ul unui JPG redenumit? |
|---|---|---|
| **Raw Cleanup** | **Gratuit** | **Da, după aparat și ora fotografierii: 285 din 288 la un test real** |
| [RAW and JPEG Pair Cleaner](https://flaviocopes.com/apps/raw-and-jpeg-pair-cleaner/) | $19 | Nu, scrie chiar pe pagina lui |
| [dRAW](https://foxp.github.io/dRAW) | Gratuit | Nu, potrivește după numele fișierului |

Verificat pe 30 decembrie 2026. Pair Cleaner are fereastră și merge și pe Mac. Raw Cleanup se folosește din linia de comandă.

La alt eveniment real, verificarea a 1.932 de fișiere RAW (56 GB) a durat 37 de secunde. Niciunul dintre cele 45 de JPG-uri livrate nu avea numele unui RAW; Raw Cleanup a potrivit 41 și a păstrat toate cele 70 de RAW-uri din acele secunde. Celelalte 4 nu aveau data fotografierii, așa că s-a oprit și a spus asta.

## Întrebări frecvente

**De ce se oprește la JPG-urile fără dată?** RAW-urile lor nu pot fi recunoscute și ar părea nefolosite. Exportă cu metadate sau adaugă `--allow-undated`, dacă fișierele acelea nu sunt de la ședința asta.

**Îmi modifică catalogul Lightroom?** Nu. Lightroom va arăta pozele mutate ca lipsă. `--undo` le aduce înapoi.

**Ține cont de stele sau de etichetele de culoare?** Nu. Singura regulă e dacă există un JPG exportat.

## Alte unelte gratuite

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ro.md): Copiază cardurile SD pe două discuri și verifică fiecare fișier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ro.md): Expunere și temperatură de culoare în serie în Lightroom Classic, învățate din editările tale
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ro.md): Face pozele JPG livrate de vreo trei ori mai mici, cu anulare
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ro.md): Copiază pozele de pe un telefon Android pe PC prin USB, cu verificare
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ro.md): Oprește aplicațiile inutile de pe Android prin ADB, fără root, reversibil
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ro.md): Eliberează memorie pe un televizor LG webOS cu root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ro.md): Transformă radioul străin în text pe PC-ul tău, cu server MCP pentru Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ro.md): Păstrează în Git istoricul paginilor și articolelor WordPress

## Contribuie

Deschide un [issue](../../issues) cu modelul aparatului, formatul RAW și mesajul primit. Nu publica pozele clienților sau `_raw_cleanup.csv`, care conține lista fișierelor tale.

Ai o întrebare sau o idee? Scrie în [Discussions](../../discussions).

## Licență

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, inclusiv pentru ședințele tale foto și video plătite. Dacă vrei să îl vinzi, să îl oferi ca serviciu sau să îl incluzi într-un produs comercial, anunță întâi printr-un [issue](../../issues). Proiect independent, fără legătură cu Adobe, Nikon, Canon, Sony, ExifTool. Îl folosești pe propria răspundere.

Bannerul folosește două poze de pe Pixabay ([poza principală](https://pixabay.com/photos/analog-background-black-camera-214500/), [mâna cu degetul mare ridicat](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), care rămân sub [licența Pixabay](https://pixabay.com/service/license-summary/).
