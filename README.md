# Z Process Community

[English](EN.md) · [日本語](JA.md) · [开发接口](API.md) · [参与与发布](CONTRIBUTING.md)

## 什么是 Z Process？

Z Process 是一个以摄影工作站为基础、面向开源社区的模块化平台。它将 AI 原生接口、修图工具和可复用的工作流集成在一起，让不同题材、景别和拍摄环境下的后期处理更顺手。

## 为什么做 Z Process？

Z Process 这个名字取自 *The Process*。从按下快门到选定最后一张成片，这个过程里有许多只属于你的决定。

当技术的复杂性成为表达的门槛，我们希望通过社区的共同努力，让摄影师能够复用彼此的工作流，再根据自己的画面做出调整。

## 怎么使用 Z Process？

工作站是运行工作流和加载模块的基础。人像、风光、鸟类、星空等题材可以按需扩展。已有工作站的开发者可从[本机接口](API.md)或[示例模块](hello_pack)开始。

| 工作流 | 调整内容 | 操作 |
| --- | --- | --- |
| [高 ISO 降噪](workflows/high-iso-clean.json) | 降噪、影调、导出 | [修改副本](https://github.com/ryugen1221/z-process-community/edit/main/workflows/high-iso-clean.json) |
| [柔和胶片](workflows/soft-film.json) | 降低反差、调色、加入颗粒与柔晕 | [修改副本](https://github.com/ryugen1221/z-process-community/edit/main/workflows/soft-film.json) |

这是两份附带的接口示例。下载、使用和修改自己的副本无需申请。运行完整工作流需要本机已有兼容的 Z Process 工作站。此仓库不提供工作站安装包或四个题材包的实现。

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
