# RAW Cleanup：找出没有对应 JPG 的 RAW 照片，JPG 改过名也能识别

![一卷胶片，背后是 RAW Cleanup 字样](images/banner.png)

[English](README.md) · **中文** · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

RAW Cleanup 会找出从未导出为 JPG 的 RAW 文件，并移到单独的文件夹，方便你检查后释放空间。它按相机型号和拍摄时间匹配照片，所以即使 Lightroom 给 JPG 改了名也能识别。它绝不会删除任何文件。

<p align="center">
<a href="../../releases/latest/download/RawCleanup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-5B3FA8?style=for-the-badge&logoColor=white" alt="下载 Windows 版 (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="打赏支持" height="46"></a>
</p>

**为什么选它**

- **能找到改名后的照片**：比较相机和拍摄时间，而不仅是文件名
- **谨慎**：不确定时会保留 RAW
- **免费且可撤销**：文件只会移动，不会删除，一条命令即可恢复

> [!NOTE]
> **早期版本 (0.1)。** 删除之前，请先浏览移出的文件。没有 JPG 的 RAW 也可能是你想保留的照片。

![演示: RAW Cleanup](images/demo.gif)

## 测试情况

| 环境 | 结果 |
| --- | --- |
| 一场活动，832 个尼康 NEF 文件和 288 个改过名的 JPG | 模拟结果：285 个已导出，547 个未导出（16.6 GB） |
| 用同一场活动的 21 个 NEF 副本测试移动和撤销 | 15 个连同 XMP 文件一起移出，撤销后全部文件与原来一致 |
| CR2、CR3、ARW、DNG、RW2、RAF、ORF 等格式 | 按扩展名识别，未用真实照片测试 |

## 功能

- 从每个 RAW 和 JPG 中读取相机型号和拍摄时间，精确到秒以下。
- 只要有 JPG 的相机和时间相同，或文件名相同，就保留该 RAW。
- 不确定时保留 RAW，例如连拍时 JPG 没有秒以下的时间。
- 把 XMP 文件与对应的 RAW 一起移动。

## 系统要求和依赖

| 项目 | 是否必需 | 获取方式 |
| --- | --- | --- |
| Windows 10 / 11 | 是 | 已在 Windows 11 上测试 |
| ExifTool | 是 | `winget install OliverBetz.ExifTool` |
| Python 3.11+ | 否 | 仅在直接运行源代码时需要：Python 3.11 或更高版本。ZIP 版不需要。 |

## 快速开始

![四个步骤：选择、模拟、移动、撤销](images/steps.png)

1. 用上面的命令安装 ExifTool。
2. 下载并解压 ZIP，打开 **raw_cleanup.exe**。
3. 先拖入 RAW 文件夹，再拖入导出 JPG 的文件夹。
4. 查看统计结果。输入 `YES` 移动文件。
5. 检查 `_not_exported` 文件夹，确认无误后自己删除。

## 如何保护你的数据

- 文件会移到同一磁盘上的 `<文件夹>_not_exported`。`--undo` 可以移回来。
- 如果找不到 JPG、没有任何匹配，或者有的 JPG 既没有日期也没有相同的文件名，它就会停止。
- 绝不会覆盖文件。
- 不会上传任何内容。

## 命令行

```powershell
git clone https://github.com/johhhnny-sins/raw-cleanup
cd raw-cleanup
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export" --run
py raw_cleanup.py "D:\Wedding\RAW" --undo
```

`--jpg` 可以多次使用，例如分别指定相册导出和社交媒体导出的文件夹。

## 配合 Claude Code、Codex 或其他 AI 命令行工具使用

[`AGENTS.md`](AGENTS.md) 会告诉 AI 如何安全操作。在克隆的文件夹中打开你的工具，然后粘贴：

> 阅读 AGENTS.md。先运行模拟，向我解释结果，在做任何更改之前先问我。

## 与其他工具对比

| 工具 | 价格 | 能找到已改名 JPG 对应的 RAW 吗？ |
|---|---|---|
| **Raw Cleanup** | **免费** | **能，按相机和拍摄时间匹配：实测 288 张中找到 285 张** |
| [RAW and JPEG Pair Cleaner](https://flaviocopes.com/apps/raw-and-jpeg-pair-cleaner/) | $19 | 不能，其官网页面已说明 |
| [dRAW](https://foxp.github.io/dRAW) | 免费 | 不能，它按文件名匹配 |

核对日期：2026 年 12 月 30 日。Pair Cleaner 有图形窗口，也支持 Mac。Raw Cleanup 通过命令行使用。

在另一场真实活动中，检查 1,932 个 RAW 文件（56 GB）用时 37 秒。45 张交付的 JPG 没有一张与 RAW 同名，Raw Cleanup 匹配到 41 张，并保留了相同秒数内的全部 70 个 RAW；其余 4 张没有拍摄日期，工具停下并给出提示。

## 常见问题

**为什么遇到没有日期的 JPG 就停止？** 因为无法识别它们对应的 RAW，这些 RAW 会被误认为没有用过。请导出时保留元数据；如果这些文件不属于这次拍摄，可以加上 `--allow-undated`。

**会更改我的 Lightroom 目录吗？** 不会。Lightroom 会把移走的照片显示为丢失，`--undo` 可以移回来。

**会参考星级或颜色标签吗？** 不会。唯一的规则是有没有导出的 JPG。

## 更多免费工具

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.zh-CN.md): 将 SD 卡复制到两个硬盘并校验每个文件
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.zh-CN.md): 在 Lightroom Classic 中批量调整曝光和白平衡，从你自己的修图中学习
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.zh-CN.md): 将已交付的 JPG 照片缩小到约三分之一，可撤销
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.zh-CN.md): 通过 USB 将安卓手机照片复制到电脑并校验
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.zh-CN.md): 通过 ADB 停用安卓预装软件，无需 root，可恢复
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.zh-CN.md): 为已 root 的 LG webOS 电视释放内存
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.zh-CN.md): 在电脑上把外语广播转成文字，并为 Claude 提供 MCP 服务器
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.zh-CN.md): 用 Git 保存 WordPress 页面和文章的历史记录

## 参与贡献

请提交 [issue](../../issues)，写明相机型号、RAW 格式和看到的提示。请不要发布客户的照片，也不要发布 `_raw_cleanup.csv`，其中包含你的文件列表。

有问题或想法？欢迎到 [Discussions](../../discussions) 交流。

## 许可证

[PolyForm Noncommercial 1.0.0](LICENSE)。 可免费使用，包括用于你自己的收费摄影和视频工作。如果要出售、作为服务提供或集成到商业产品中，请先通过 [issue](../../issues) 联系。 本项目为独立项目，与 Adobe, Nikon, Canon, Sony, ExifTool 无关。使用风险由你自行承担。

横幅中的两张照片来自 Pixabay（[主图](https://pixabay.com/photos/analog-background-black-camera-214500/)、[竖起大拇指的手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)），仍适用 [Pixabay 内容许可](https://pixabay.com/service/license-summary/)。
