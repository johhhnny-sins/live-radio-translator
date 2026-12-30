# Live Radio Translator : la radio étrangère en texte sur votre PC, avec un serveur MCP pour Claude

![Une radio portable à transistors devant les mots Live Radio Translator](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · **Français** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Live Radio Translator écoute une radio en ligne et écrit ce qui est dit, avec Whisper, sur votre propre ordinateur. Il peut traduire seul en anglais. Avec Claude, vous pouvez demander dans votre langue ce qui s’est dit ces dernières minutes.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-17695D?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Laisser un pourboire" height="46"></a>
</p>

**Pourquoi celui-ci**

- **Fait pour la radio en direct** : donnez-lui l’adresse du flux et il démarre
- **Interrogez Claude** : un connecteur permet de demander ce qui s’est dit ces dernières minutes
- **Sur votre PC** : la parole devient du texte localement et le son n’est pas enregistré

> [!NOTE]
> **Première version (0.1).** La reconnaissance vocale fait des erreurs, surtout sur les noms, les chiffres et quand il y a de la musique. Ne vous y fiez pas pour des informations urgentes ou officielles.

![Démonstration: Live Radio Translator](images/demo.gif)

## Ce qui a été testé

| Configuration | Résultat |
| --- | --- |
| Une radio d’information en français, modèle `small`, processeur seul | Texte en français et traduction anglaise exploitable |
| Le serveur MCP, avec un client de test | A renvoyé la transcription |
| Claude Desktop, entrée audio de la carte son, autres langues | Non testé |

## Ce que fait l’outil

- Se connecte aux flux mp3, aac et m3u8, et se reconnecte si le flux s’arrête.
- Détecte la langue ou utilise celle indiquée avec `--language`.
- Écrit le texte toutes les 15 secondes, avec l’heure.
- Fournit à Claude un seul outil, `radio_transcript`, avec le texte des dernières minutes.

## Prérequis et dépendances

| Élément | Obligatoire ? | Où le trouver |
| --- | --- | --- |
| Windows, macOS, Linux | Oui | Testé sous Windows 11 |
| uv | Oui | `winget install astral-sh.uv`. Il installe aussi Python et les paquets. |
| Git | Oui | `winget install Git.Git` |
| Modèle Whisper | Oui | Téléchargé au premier lancement, environ 0,5 Go pour `small` |
| Connexion Internet | Oui | Pour le flux radio |
| Claude Code ou Claude Desktop | Facultatif | Pour poser des questions et traduire vers d’autres langues |

## Démarrage rapide

![Trois étapes : flux, écoute, traduction](images/steps.png)

1. Installez uv avec la commande ci-dessus et ouvrez un nouveau terminal.
2. Trouvez l’adresse du **flux**, et non celle de la page web. Elle se termine souvent par `.mp3`, `.aac` ou `.m3u8`.
3. Lancez la première commande ci-dessous et attendez le téléchargement du modèle.
4. Ajoutez `--english` pour l’anglais. Pour une autre langue, reliez l’outil à Claude Code avec la dernière commande, puis demandez : « Qu’a-t-on dit à la radio ces 10 dernières minutes ? »

## Ce qui protège vos données

- Le son est traité sur votre ordinateur et n’est pas enregistré.
- Le texte reste en mémoire et disparaît à la fermeture du programme.
- Si vous utilisez Claude, le texte qu’il demande est envoyé à Claude.
- N’écoutez que des stations et des sources audio que vous avez le droit d’utiliser, et ne republiez pas leur contenu.

## Ligne de commande

```powershell
git clone https://github.com/johhhnny-sins/live-radio-translator
cd live-radio-translator
uv run radio.py --url https://example.com/live.mp3
uv run radio.py --url https://example.com/live.mp3 --english
uv run radio.py --url https://example.com/live.mp3 --language bg --model medium
uv run radio.py --devices
claude mcp add live-radio -- uv run "C:\path\to\radio.py" --url https://example.com/live.mp3 --mcp
```

Modèles, du plus rapide au plus précis : `tiny`, `base`, `small`, `medium`, `large-v3`. Le texte arrive avec au moins 15 secondes de décalage.

## Utilisation avec Claude Code, Codex ou une autre IA en terminal

[`AGENTS.md`](AGENTS.md) explique à l’agent comment travailler sans risque. Ouvrez votre outil dans le dossier cloné et collez :

> Lis AGENTS.md. Lance la radio à cette adresse, attends les premières lignes, puis dis-moi dans ma langue de quoi ils parlent :

## Comparaison avec d’autres outils

| Outil | Espace sous Windows |
|---|---|
| **Live Radio Translator** | **Environ 0,8 GB, avec paquets et modèle** |
| [Buzz 1.4.5](https://github.com/chidiwilliams/buzz) | Téléchargement de 2,7 GB, plus le modèle |
| [LocalVocal 0.6.2](https://github.com/locaal-ai/obs-localvocal) | Téléchargement de 100 MB, plus OBS |

Vérifié le 30 décembre 2026. Buzz a une fenêtre et traite aussi les fichiers et le micro. LocalVocal sert aux sous-titres dans OBS. Cet outil est fait pour la radio en direct et peut se connecter à Claude.

Premier texte d’une station de radio : 6 étapes ici, 11 à 14 dans Buzz, d’après les deux guides officiels.

## Questions fréquentes

**Il prend du retard sur la radio.** Utilisez un modèle plus petit : `--model base`.

**Le texte est faux.** Indiquez la langue avec `--language` et essayez `--model medium`.

**Peut-il traduire dans ma langue ?** Whisper ne traduit que vers l’anglais. Claude peut traduire le texte vers d’autres langues.

**Faut-il une carte graphique ?** Non, il fonctionne avec le processeur.

## D’autres outils gratuits

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.fr.md): Copie les cartes SD sur deux disques et vérifie chaque fichier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.fr.md): Exposition et balance des blancs par lot dans Lightroom Classic, apprises de vos propres retouches
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.fr.md): Trouve les photos RAW jamais exportées et les met de côté
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.fr.md): Réduit les photos JPG livrées à environ un tiers, avec annulation
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.fr.md): Copie les photos d’un téléphone Android vers un PC en USB, avec vérification
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.fr.md): Désactive les applications inutiles d’Android via ADB, sans root, réversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.fr.md): Libère de la mémoire sur un téléviseur LG webOS rooté
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.fr.md): Garde dans Git l’historique de vos pages et articles WordPress

## Contribuer

Ouvrez une [issue](../../issues) avec l’adresse du flux, la langue et le message obtenu.

Une question ou une idée ? Écrivez dans [Discussions](../../discussions).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit pour un usage non commercial. Pour un usage commercial, demandez d’abord dans une [issue](../../issues). Projet indépendant, sans lien avec OpenAI, Anthropic, RFI. À utiliser à vos risques.

La bannière utilise deux photos de Pixabay ([photo principale](https://pixabay.com/photos/transistor-radio-receiver-portable-2666935/), [pouce levé](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), qui restent soumises à la [licence de contenu Pixabay](https://pixabay.com/service/license-summary/).
