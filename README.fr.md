# RAW Cleanup : trouver les RAW sans JPG, même si le JPG a été renommé

![Une pellicule photo devant les mots RAW Cleanup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · **Français** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

RAW Cleanup repère les fichiers RAW que vous n’avez jamais exportés en JPG et les déplace dans un dossier séparé, pour que vous puissiez les vérifier et libérer de l’espace. Les photos sont associées d’après l’appareil et l’heure de prise de vue : cela marche donc aussi quand Lightroom a renommé les JPG. L’outil ne supprime jamais rien.

<p align="center">
<a href="../../releases/latest/download/RawCleanup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-5B3FA8?style=for-the-badge&logoColor=white" alt="Télécharger pour Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Laisser un pourboire" height="46"></a>
</p>

**Pourquoi celui-ci**

- **Retrouve les photos renommées** : il compare l’appareil et l’heure de prise de vue, pas seulement le nom
- **Prudent** : en cas de doute, il garde le RAW
- **Gratuit, avec annulation** : les fichiers sont déplacés, jamais supprimés, et une commande les ramène

> [!NOTE]
> **Première version (0.1).** Parcourez les fichiers déplacés avant de les supprimer. Un RAW sans JPG peut rester une photo à garder.

![Démonstration: RAW Cleanup](images/demo.gif)

## Ce qui a été testé

| Configuration | Résultat |
| --- | --- |
| Un événement, 832 fichiers NEF Nikon et 288 JPG renommés | La simulation a trouvé 285 fichiers exportés et 547 non exportés (16,6 Go) |
| Déplacement et annulation sur des copies de 21 NEF du même événement | 15 déplacés avec leurs fichiers XMP, puis tous revenus à l’identique |
| CR2, CR3, ARW, DNG, RW2, RAF, ORF et autres formats | Reconnus d’après le nom du fichier, non testés avec de vraies photos |

## Ce que fait l’outil

- Lit dans chaque RAW et chaque JPG le modèle d’appareil et l’heure de prise de vue, avec les fractions de seconde.
- Garde le RAW si un JPG a le même appareil et la même heure, ou le même nom.
- En cas de doute, garde le RAW ; par exemple dans une rafale, si le JPG n’indique pas la fraction de seconde.
- Déplace les fichiers XMP avec leur RAW.

## Prérequis et dépendances

| Élément | Obligatoire ? | Où le trouver |
| --- | --- | --- |
| Windows 10 / 11 | Oui | Testé sous Windows 11 |
| ExifTool | Oui | `winget install OliverBetz.ExifTool` |
| Python 3.11+ | Non | Uniquement pour exécuter le code : Python 3.11 ou plus récent. Le ZIP n’en a pas besoin. |

## Démarrage rapide

![Quatre étapes : choisir, simuler, déplacer, annuler](images/steps.png)

1. Installez ExifTool avec la commande ci-dessus.
2. Téléchargez le ZIP, décompressez-le et ouvrez **raw_cleanup.exe**.
3. Faites glisser le dossier des RAW, puis celui des JPG exportés.
4. Lisez le décompte. Tapez `YES` pour déplacer les fichiers.
5. Vérifiez le dossier `_not_exported`. Supprimez-le vous-même quand vous êtes sûr.

## Ce qui protège vos données

- Les fichiers sont déplacés dans `<dossier>_not_exported`, sur le même disque. `--undo` les remet en place.
- L’outil s’arrête s’il ne trouve aucun JPG, si rien ne correspond, ou si des JPG n’ont ni date ni nom correspondant.
- Il n’écrase jamais un fichier.
- Rien n’est envoyé sur Internet.

## Ligne de commande

```powershell
git clone https://github.com/johhhnny-sins/raw-cleanup
cd raw-cleanup
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export" --run
py raw_cleanup.py "D:\Wedding\RAW" --undo
```

Vous pouvez utiliser `--jpg` plusieurs fois, par exemple pour les exports de l’album et des réseaux sociaux.

## Utilisation avec Claude Code, Codex ou une autre IA en terminal

[`AGENTS.md`](AGENTS.md) explique à l’agent comment travailler sans risque. Ouvrez votre outil dans le dossier cloné et collez :

> Lis AGENTS.md. Lance la simulation, explique-moi le résultat et demande-moi avant toute modification.

## Comparaison avec d’autres outils

| Outil | Prix | Retrouve le RAW d’un JPG renommé ? |
|---|---|---|
| **Raw Cleanup** | **Gratuit** | **Oui, par appareil et heure de prise de vue : 285 sur 288 lors d’un test réel** |
| [RAW and JPEG Pair Cleaner](https://flaviocopes.com/apps/raw-and-jpeg-pair-cleaner/) | $19 | Non, d’après sa propre page |
| [dRAW](https://foxp.github.io/dRAW) | Gratuit | Non, il compare les noms de fichiers |

Vérifié le 30 décembre 2026. Pair Cleaner a une fenêtre et fonctionne aussi sur Mac. Raw Cleanup s’utilise en ligne de commande.

Lors d’un autre événement réel, la vérification de 1 932 fichiers RAW (56 GB) a pris 37 secondes. Aucun des 45 JPG livrés ne portait le nom d’un RAW ; Raw Cleanup en a retrouvé 41 et a gardé les 70 RAW pris dans ces mêmes secondes. Les 4 autres n’avaient pas de date de prise de vue : l’outil s’est arrêté et l’a signalé.

## Questions fréquentes

**Pourquoi s’arrête-t-il sur les JPG sans date ?** Leurs RAW ne peuvent pas être reconnus et sembleraient inutilisés. Exportez avec les métadonnées, ou ajoutez `--allow-undated` si ces fichiers ne viennent pas de cette séance.

**Modifie-t-il mon catalogue Lightroom ?** Non. Lightroom indiquera que les photos déplacées sont introuvables. `--undo` les remet en place.

**Tient-il compte des étoiles ou des libellés de couleur ?** Non. La seule règle est l’existence d’un JPG exporté.

## D’autres outils gratuits

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.fr.md): Copie les cartes SD sur deux disques et vérifie chaque fichier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.fr.md): Exposition et balance des blancs par lot dans Lightroom Classic, apprises de vos propres retouches
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.fr.md): Réduit les photos JPG livrées à environ un tiers, avec annulation
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.fr.md): Copie les photos d’un téléphone Android vers un PC en USB, avec vérification
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.fr.md): Désactive les applications inutiles d’Android via ADB, sans root, réversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.fr.md): Libère de la mémoire sur un téléviseur LG webOS rooté
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.fr.md): Transforme la radio étrangère en texte sur votre PC, avec un serveur MCP pour Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.fr.md): Garde dans Git l’historique de vos pages et articles WordPress

## Contribuer

Ouvrez une [issue](../../issues) avec votre modèle d’appareil, le format RAW et le message obtenu. Ne publiez ni photos de clients ni `_raw_cleanup.csv`, qui contient la liste de vos fichiers.

Une question ou une idée ? Écrivez dans [Discussions](../../discussions).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, y compris pour vos propres prestations photo et vidéo rémunérées. Pour le vendre, le proposer comme service ou l’intégrer à un produit commercial, demandez d’abord dans une [issue](../../issues). Projet indépendant, sans lien avec Adobe, Nikon, Canon, Sony, ExifTool. À utiliser à vos risques.

La bannière utilise deux photos de Pixabay ([photo principale](https://pixabay.com/photos/analog-background-black-camera-214500/), [pouce levé](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), qui restent soumises à la [licence de contenu Pixabay](https://pixabay.com/service/license-summary/).
