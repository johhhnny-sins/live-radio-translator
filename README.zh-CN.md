# Live Radio Translator：在电脑上把外语电台实时转成文字，附带供 Claude 使用的 MCP 服务器

![一台便携式晶体管收音机，背后是 Live Radio Translator 字样](images/banner.png)

[English](README.md) · **中文** · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Live Radio Translator 收听网络电台，用 Whisper 在你自己的电脑上把内容转成文字。它可以直接翻译成英语。配合 Claude，你可以用自己的语言询问最近几分钟电台里说了什么。

<p align="center">
<a href="../../archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/Download_%28ZIP%29-17695D?style=for-the-badge&logoColor=white" alt="ZIP" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="打赏支持" height="46"></a>
</p>

**为什么选它**

- **专为直播电台设计**：输入电台流地址即可开始
- **可以向 Claude 提问**：通过连接器询问刚才几分钟说了什么
- **在你的电脑上运行**：语音在本地转为文字，不保存声音

> [!NOTE]
> **早期版本 (0.1)。** 语音识别会出错，尤其是人名、数字和有背景音乐时。请不要用它获取紧急或官方信息。

![演示: Live Radio Translator](images/demo.gif)

## 测试情况

| 环境 | 结果 |
| --- | --- |
| 一家法语新闻电台，`small` 模型，仅使用处理器 | 得到法语文字和基本可用的英语翻译 |
| MCP 服务器，使用测试客户端 | 成功返回转写内容 |
| Claude Desktop、声卡音频输入、其他语言 | 未测试 |

## 功能

- 支持 mp3、aac 和 m3u8 音频流，中断后自动重新连接。
- 自动识别语言，也可以用 `--language` 指定。
- 每 15 秒输出一次文字，并标明时间。
- 为 Claude 提供一个工具 `radio_transcript`，返回最近几分钟的文字。

## 系统要求和依赖

| 项目 | 是否必需 | 获取方式 |
| --- | --- | --- |
| Windows, macOS, Linux | 是 | 已在 Windows 11 上测试 |
| uv | 是 | `winget install astral-sh.uv`。它会自动准备 Python 和所需的包。 |
| Git | 是 | `winget install Git.Git` |
| Whisper 模型 | 是 | 首次运行时下载，`small` 约 0.5 GB |
| 网络连接 | 是 | 用于收听电台 |
| Claude Code 或 Claude Desktop | 可选 | 用于提问和翻译成其他语言 |

## 快速开始

![三个步骤：音频流、收听、翻译](images/steps.png)

1. 用上面的命令安装 uv，然后打开一个新终端。
2. 找到**音频流**的地址，而不是网页地址。它通常以 `.mp3`、`.aac` 或 `.m3u8` 结尾。
3. 运行下面的第一条命令，等待模型下载完成。
4. 需要英语时加上 `--english`。需要其他语言时，用最后一条命令把它连接到 Claude Code，然后问：“最近 10 分钟电台里说了什么？”

## 如何保护你的数据

- 声音在你的电脑上处理，不会保存。
- 文字只存在内存中，关闭程序后就会消失。
- 如果使用 Claude，它请求的文字会发送给 Claude。
- 只收听你有权使用的电台和音频，不要转载其内容。

## 命令行

```powershell
git clone https://github.com/johhhnny-sins/live-radio-translator
cd live-radio-translator
uv run radio.py --url https://example.com/live.mp3
uv run radio.py --url https://example.com/live.mp3 --english
uv run radio.py --url https://example.com/live.mp3 --language bg --model medium
uv run radio.py --devices
claude mcp add live-radio -- uv run "C:\path\to\radio.py" --url https://example.com/live.mp3 --mcp
```

模型从快到准：`tiny`、`base`、`small`、`medium`、`large-v3`。文字至少会延迟 15 秒。

## 配合 Claude Code、Codex 或其他 AI 命令行工具使用

[`AGENTS.md`](AGENTS.md) 会告诉 AI 如何安全操作。在克隆的文件夹中打开你的工具，然后粘贴：

> 阅读 AGENTS.md。播放这个地址的电台，等出现前几行文字后，用我的语言告诉我他们在谈什么：

## 与其他工具对比

| 工具 | 在 Windows 上占用的空间 |
|---|---|
| **Live Radio Translator** | **约 0.8 GB，含依赖包和模型** |
| [Buzz 1.4.5](https://github.com/chidiwilliams/buzz) | 下载 2.7 GB，另加模型 |
| [LocalVocal 0.6.2](https://github.com/locaal-ai/obs-localvocal) | 下载 100 MB，另加 OBS |

核对日期：2026 年 12 月 30 日。Buzz 有图形窗口，还能处理文件和麦克风。LocalVocal 用于在 OBS 中添加字幕。本工具专为直播电台设计，并可连接 Claude。

从电台得到第一段文字：本工具需 6 步，Buzz 需 11 到 14 步（按双方官方指南统计）。

## 常见问题

**跟不上电台的速度怎么办？** 换用更小的模型：`--model base`。

**文字不准确怎么办？** 用 `--language` 指定语言，并试试 `--model medium`。

**能翻译成我的语言吗？** Whisper 只能翻译成英语。Claude 可以把文字翻译成其他语言。

**需要显卡吗？** 不需要，用处理器即可运行。

## 更多免费工具

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.zh-CN.md): 将 SD 卡复制到两个硬盘并校验每个文件
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.zh-CN.md): 在 Lightroom Classic 中批量调整曝光和白平衡，从你自己的修图中学习
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.zh-CN.md): 找出从未导出的 RAW 照片并移到单独的文件夹
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.zh-CN.md): 将已交付的 JPG 照片缩小到约三分之一，可撤销
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.zh-CN.md): 通过 USB 将安卓手机照片复制到电脑并校验
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.zh-CN.md): 通过 ADB 停用安卓预装软件，无需 root，可恢复
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.zh-CN.md): 为已 root 的 LG webOS 电视释放内存
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.zh-CN.md): 用 Git 保存 WordPress 页面和文章的历史记录

## 参与贡献

请提交 [issue](../../issues)，写明音频流地址、语言和看到的提示。

有问题或想法？欢迎到 [Discussions](../../discussions) 交流。

## 许可证

[PolyForm Noncommercial 1.0.0](LICENSE)。 非商业用途免费。商业用途请先通过 [issue](../../issues) 联系。 本项目为独立项目，与 OpenAI, Anthropic, RFI 无关。使用风险由你自行承担。

横幅中的两张照片来自 Pixabay（[主图](https://pixabay.com/photos/transistor-radio-receiver-portable-2666935/)、[竖起大拇指的手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)），仍适用 [Pixabay 内容许可](https://pixabay.com/service/license-summary/)。
