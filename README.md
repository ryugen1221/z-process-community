# Z Process Community

[English](EN.md) · [日本語](JA.md) · [开发接口](API.md) · [参与与发布](CONTRIBUTING.md)

## 什么是 Z Process？

**Z Process 是装在电脑上的模块化摄影工作站。** 工作站自带蒙版、影调、曲线、色彩和导出工具。拍什么，就按需加装什么模块。比如拍鸟，可以装鸟类模块来识别主体、增强羽毛细节。拍星空，可以换用星空模块来对齐和叠加多张照片。

**你现在看到的是 Z Process Community。** 这里是摄影师和开发者分享修图方法、共同开发模块的地方。把降噪、调色、导出等步骤按顺序保存下来，就是一份工作流。别人可以把它用在自己的照片上，也可以改成自己的版本。

| 你想做什么 | 从哪里开始 |
| --- | --- |
| 修照片 | [查看工作站用法](#use) · [了解当前版本](#version) |
| 找一套修图方法 | [高 ISO 降噪](workflows/high-iso-clean.json) · [柔和胶片](workflows/soft-film.json) · [如何运行](#recipes) |
| 开发自己的工具 | [浏览模块目录](#modules) · [开发接口](API.md) · [示例模块](hello_pack) |

**[Windows 一键下载](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/ZProcess-1.7.0-win.3-x64.zip)**　·　**[macOS 一键下载](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/ZProcess-1.7.0-macOS-arm64.zip)**

新模块先在当前工作站上自测，再提交社区试用。另一位使用者成功复用同一版本后，才进入正式收录审核。通过后才会考虑加入工作站的默认界面。

## 为什么做 Z Process？

Z Process 这个名字取自 *The Process*。从按下快门到选定最后一张成片，这个过程里有许多只属于你的决定。

当技术的复杂性成为表达的门槛，我们希望通过社区的共同努力，让摄影师能够复用彼此的工作流，再根据自己的画面做出调整。

<a id="use"></a>

## 怎么使用 Z Process？

| **[Windows 一键下载](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/ZProcess-1.7.0-win.3-x64.zip)** | **[macOS 一键下载](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/ZProcess-1.7.0-macOS-arm64.zip)** |
| --- | --- |
| x64 · win.3 | Apple Silicon · macOS 14+ |
| 人像、鸟类静态图、两套模型 | 人像、风光、鸟类、星空、AI 模型 |
| `安装全部模块.cmd` → `Z Process 工作站.exe` | `安装全部模块.command` → `Z Process Workstation 预览.app` |

完整解压 ZIP，首次双击「安装全部模块」，完成后打开工作站。两个版本都内置 Python，无需登录 GitHub 或配置开发环境。

Windows 尚待实机验证。缺少 [WebView2](https://developer.microsoft.com/en-us/microsoft-edge/webview2/#download) 时会在默认浏览器中打开。Mac 版未经 Apple 公证，系统可能阻止启动。 [SHA256SUMS](https://github.com/ryugen1221/z-process-community/releases/download/workstation-1.7.0-community.1/SHA256SUMS)

**使用工作站**　导入照片 → 选择题材或直接使用基础工具 → 调整影调、色彩和蒙版 → 对比原图 → 导出 JPG 或 16 位 TIFF。只装工作站也能完成基础修图。

- **按需安装或更新**　先安装工作站 Core。解压对应平台的模块包，在「模块 → 从文件安装」中选择 `.zpm`，重启后确认版本和启用状态。保留原安装包便于回退。
- **交给本机 AI 助手**　把已取得的安装包和下面这段话一起交给助手。

> 请核对本机平台、模块版本和官方 SHA256SUMS。只安装我选中的兼容模块，同版跳过，不降级。重启后确认模块已启用。不要覆盖原片或上传照片。

<a id="recipes"></a>

### 使用社区工作流

<details>
<summary>开发者选项 · 用命令行运行配方，需另装 Python 3</summary>

[下载社区文件 ZIP](https://github.com/ryugen1221/z-process-community/archive/refs/heads/main.zip) 包含配方、客户端和开发示例。解压后打开本机工作站，在社区文件夹中运行下方命令。第一条只检查配方，第二条把处理结果另存到 exports。将 photo.jpg 换成自己的文件路径。

```sh
python3 run.py workflows/soft-film.json
python3 run.py workflows/soft-film.json --out exports photo.jpg
```

Windows 可将 `python3` 换成 `py`。

</details>

[开发接口与 MCP](API.md) · [示例模块](hello_pack)

| 工作流 | 调整内容 | 操作 |
| --- | --- | --- |
| [高 ISO 降噪](workflows/high-iso-clean.json) | 降噪、影调、导出 | [修改副本](https://github.com/ryugen1221/z-process-community/edit/main/workflows/high-iso-clean.json) |
| [柔和胶片](workflows/soft-film.json) | 降低反差、调色、加入颗粒与柔晕 | [修改副本](https://github.com/ryugen1221/z-process-community/edit/main/workflows/soft-film.json) |

下载、使用和修改自己的副本无需申请。

<a id="version"></a>

## 当前版本 · Z Process 1.7.0

**Mac**　工作站、四个摄影包和一个可选 AI 模型包。人像 1.1.0 增加淡痣和镜片偏色校正。风光、鸟类、星空为 1.0.1。

**Windows x64 · win.3**　工作站、人像、鸟类静态图和两套模型。风光与星空未包含在 Windows 包内。已通过本机交叉测试，Windows 实机结果待确认。

**界面更新**　题材签名常驻画布外，点击切换中英文。悬停或键盘聚焦标题查看说明。

| 组件 | 点击查看已有功能 | 1.7.0 新增功能 | 目前待开发 |
|---|---|---|---|
| 工作站 | [蒙版、曲线、色彩、降噪、预览与导出](roadmap/zh/platform.md) | 工作站可独立运行，未安装题材包时仍可修图和导出 | 自动翻译、跨题材工具复用 |
| 人像 | [人脸识别、唇色调整](roadmap/zh/portrait.md) | 人像工作流可单独安装，按需加载 | 环境人像的现场光保护 |
| 风光 | [黑白预设、灰阶输出](roadmap/zh/landscape.md) | 黑白处理可作为独立步骤接入工作流 | 城市夜景中的反光与车灯分离 |
| 鸟类 | [鸟类检测与超分模型、共用降噪](roadmap/zh/birds.md) | 鸟类包可独立安装，直接调用工作站降噪 | 羽毛细节保留与背景降噪优化 |
| 星空 | [分析、叠加、16 位导出与处理记录](roadmap/zh/astro.md) | 星空分析与叠加可独立运行，无需安装鸟类包 | 暗星保留与地景边缘保护 |
| AI 模型 | [SCUNet 降噪、SwinIR 超分](roadmap/zh/models.md) | 降噪与超分模型独立打包，可按需安装 | 不同场景下的细节损失评估 |

<a id="modules"></a>

## 开发目录

点击名称，查看已实现、开发中和目标功能，再按具体场景展开。

1. [工作站平台](roadmap/zh/platform.md) · UI、动画、模块管理与接口
   - [极简模式 · 一键修图](roadmap/zh/simple.md) · 待开发
2. [AI 模型与算法](roadmap/zh/models.md) · 降噪、超分、蒙版与局部计算
3. [色彩方案与共享调色台](roadmap/zh/color.md) · 待开发
4. **摄影场景**
   - [人像](roadmap/zh/portrait.md) · 环境人像、室内人像、人像特写
   - [风光](roadmap/zh/landscape.md) · 城市夜景、极地雪景、山岳远景
   - [鸟类](roadmap/zh/birds.md) · 栖鸟特写、林间远摄
   - [星空](roadmap/zh/astro.md) · 星野广角、带地景的星空

### 署名与创作约定

- 每份调色配方发布时必须署名，可用昵称。改编保留原作者和来源，另署改编者。
- 一级目录仅由最初开发者撰写定调原文，定稿后原样保留。后续可另署名追加操作流程。
- 二级场景的开发者可以写一句寄语、设计菜单。建议允许自定义本场景的界面，保留统一的返回、撤销与导出入口。界面定制仍在提案阶段。

## 你按下快门的那一刻

有没有一张照片，你特别喜欢，却一直封存在硬盘里？或许是雨夜里的一盏灯，或许是家附近一个再平常不过的下午。

那天，你眼中的世界是什么样的？

## 你想怎样参与？

这几种方式随时可以换。可以从[一句话](https://github.com/ryugen1221/z-process-community/issues/new?template=blank)开始，用你习惯的语言，不必上传原片。

- **摄影者**　讲讲你想留下什么，哪一步让你停了下来。
- **探索者**　改一份现成配方，告诉我们哪一步让画面更接近你的记忆。
- **开发者**　从 [hello_pack](https://github.com/ryugen1221/z-process-community/tree/main/hello_pack) 添加一个步骤，换图测试。也欢迎复现问题、维护文档或校对翻译。
- **创造者**　带来一个新题材。比如从「只调湿路上的反光」开始，和街头摄影师一起试出一套雨夜工作流。

## 工作流的测试与发布

- **作者**　装回原工作站，跑通新功能和一条原有流程，没有报错后，[提交 Beta](https://github.com/ryugen1221/z-process-community/issues/new?template=beta.yml)。
- **使用者**　[查看可测试版本](https://github.com/ryugen1221/z-process-community/issues?q=is%3Aissue+label%3Abeta)，用自己的素材试一次，[记录复用结果](https://github.com/ryugen1221/z-process-community/issues/new?template=reuse.yml)。不必上传照片。
- **维护者**　同一版有一位非作者成功复用，且没有未解决的阻断问题，就可审核正式收录。通过审核的版本才可接入正式界面。

[申请参与题材维护](https://github.com/ryugen1221/z-process-community/issues/new?template=maintainer.yml) · [最小模块](hello_pack) · [本机客户端](clients)

如果有一天，你从这里学会一种调色方法，过了一段时间，又发现了它的不足。

后来，你用自己的办法拍出了更接近心中期待的那张照片，我们会很高兴。
