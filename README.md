# Live Radio Translator: Foreign Radio to Text on Your PC, With an MCP Server for Claude

![A portable transistor radio in front of the words Live Radio Translator](images/banner.png)

**English** · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Live Radio Translator listens to an internet radio stream and writes down what is said, using Whisper on your own computer. It can translate into English by itself. With Claude, you can ask in your language what was said in the last few minutes.

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-17695D?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Leave a tip" height="46"></a>
</p>

**Why this one**

- **Made for live radio**: give it the address of the stream and it starts
- **Ask Claude about it**: a connector lets you ask what was said in the last minutes
- **On your PC**: speech becomes text locally, and the sound is not saved

> [!NOTE]
> **Early version (0.1).** Speech recognition makes mistakes, mostly with names, numbers and music in the background. Do not rely on it for urgent or official information.

![Demo: Live Radio Translator](images/demo.gif)

## What has been tested

| Setup | Status |
| --- | --- |
| A French news station, `small` model, processor only | French text and a usable English translation |
| The MCP server, with a test client | Returned the transcript |
| Claude Desktop, audio input from a sound card, other languages | Not tested |

## What it does

- Connects to mp3, aac and m3u8 streams, and connects again if the stream stops.
- Detects the language, or uses the one you set with `--language`.
- Writes the text every 15 seconds, with the time.
- Gives Claude one tool, `radio_transcript`, with the last minutes of text.

## Prerequisites and dependencies

| What | Needed? | How you get it |
| --- | --- | --- |
| Windows, macOS, Linux | Yes | Tested on Windows 11 |
| uv | Yes | `winget install astral-sh.uv`. It also gets Python and the packages. |
| Git | Yes | `winget install Git.Git` |
| Whisper model | Yes | Downloaded on the first run, about 0.5 GB for `small` |
| Internet connection | Yes | For the radio stream |
| Claude Code or Claude Desktop | Optional | For questions and translation into other languages |

## Quick start

![Three steps: stream, listen, translate](images/steps.png)

1. Install uv with the command above and open a new terminal.
2. Find the address of the **stream**, not of the web page. It often ends in `.mp3`, `.aac` or `.m3u8`.
3. Run the first command below and wait for the model to download.
4. Add `--english` for English. For another language, add the connector to Claude Code with the last command, then ask: “What was said on the radio in the last 10 minutes?”

## What keeps your data safe

- The sound is processed on your computer and is not saved.
- The text stays in memory and is gone when you close the program.
- If you use Claude, the text it asks for is sent to Claude.
- Listen only to stations and audio you are allowed to use, and do not republish their content.

## Command line

```powershell
git clone https://github.com/johhhnny-sins/live-radio-translator
cd live-radio-translator
uv run radio.py --url https://example.com/live.mp3
uv run radio.py --url https://example.com/live.mp3 --english
uv run radio.py --url https://example.com/live.mp3 --language bg --model medium
uv run radio.py --devices
claude mcp add live-radio -- uv run "C:\path\to\radio.py" --url https://example.com/live.mp3 --mcp
```

Models from fast to accurate: `tiny`, `base`, `small`, `medium`, `large-v3`. The text comes with a delay of at least 15 seconds.

## Use it with Claude Code, Codex or another AI CLI

[`AGENTS.md`](AGENTS.md) tells the agent how to run it safely. Open your tool in the cloned folder and paste:

> Read AGENTS.md. Start the radio at this address, wait for the first lines, then tell me in my language what they are talking about:

## How it compares

| Tool | Space on Windows |
|---|---|
| **Live Radio Translator** | **About 0.8 GB, with packages and model** |
| [Buzz 1.4.5](https://github.com/chidiwilliams/buzz) | 2.7 GB download, plus the model |
| [LocalVocal 0.6.2](https://github.com/locaal-ai/obs-localvocal) | 100 MB download, plus OBS |

Checked on 30 December 2026. Buzz has a window and also handles files and the microphone. LocalVocal is for captions in OBS. This tool is made for live radio and can connect to Claude.

First text from a radio station: 6 steps here, 11 to 14 in Buzz, counted from the two official guides.

## FAQ

**It falls behind the radio.** Use a smaller model: `--model base`.

**The text is wrong.** Set the language with `--language` and try `--model medium`.

**Can it translate into my language?** Whisper translates only into English. Claude can translate the text into other languages.

**Does it need a graphics card?** No, it runs on the processor.

## More free tools

- [SD Archive](https://github.com/johhhnny-sins/sd-archive): Copy SD cards to two drives and verify every file
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure): Batch exposure and white balance in Lightroom Classic, learned from your own edits
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup): Find the RAW photos you never exported and move them aside
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker): Make delivered JPG photos about three times smaller, with undo
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup): Copy photos from an Android phone to a PC over USB, verified
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android): Turn off Android bloatware over ADB, no root, reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv): Free up memory on a rooted LG webOS TV
- [Remap LG Remote](https://github.com/johhhnny-sins/remap-lg-remote): Make any button of an LG Magic Remote work as another one, on a rooted webOS TV
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup): Keep the history of your WordPress pages and posts in Git

## Contributing

Open an [issue](../../issues) with the stream address, the language and the message you got.

Questions or ideas? Ask in [Discussions](../../discussions).

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Free for noncommercial use. For commercial use, ask first in an [issue](../../issues). Independent project, not affiliated with OpenAI, Anthropic, RFI. Use at your own risk.

The banner uses two photos from Pixabay ([main photo](https://pixabay.com/photos/transistor-radio-receiver-portable-2666935/), [thumbs-up](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), which stay under the [Pixabay Content License](https://pixabay.com/service/license-summary/).
