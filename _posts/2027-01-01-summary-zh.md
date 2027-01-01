---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 65 条内容中筛选出 11 条重要资讯。

---

**科技新闻**
1. [llama.cpp v1.3.0 发布，带来全新模型支持与性能优化](#item-tech-news-1) ⭐️ 9.0/10
2. [River AI 发布 2.66 万亿参数开源权重模型 River-1-Base](#item-tech-news-2) ⭐️ 9.0/10
3. [SpaceX Super Intelligence 发布 Grok 5 模型](#item-tech-news-3) ⭐️ 9.0/10
4. [DeadInternetStudios 发布 Wet Pixels 工具包，为 2D 像素艺术引入实时 3D 光影](#item-tech-news-4) ⭐️ 8.0/10
5. [WinDroid：在 Android 应用中原生运行 Windows 10 Mobile ARM64](#item-tech-news-5) ⭐️ 8.0/10
6. [Agent Sprite Forge：利用 AI 助手生成 2D 游戏美术与浏览器的开源项目](#item-tech-news-6) ⭐️ 8.0/10
7. [KeygraphHQ 推出开源自主 AI 渗透测试工具 Shannon](#item-tech-news-7) ⭐️ 8.0/10
8. [Hatchet：面向后台任务与 AI 代理的开源 Go 编排引擎](#item-tech-news-8) ⭐️ 8.0/10
9. [字节跳动开源 DeerFlow 2.0：支持长周期任务的超级智能体框架](#item-tech-news-9) ⭐️ 8.0/10
10. [ChatGPT 桌面端在关闭隐私设置时仍会上传本地代码](#item-tech-news-10) ⭐️ 8.0/10
11. [unkernel：将真实 Linux 内核编译为 WebAssembly 的沙箱项目](#item-tech-news-11) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [llama.cpp v1.3.0 发布，带来全新模型支持与性能优化](https://github.com/ggml-org/llama.cpp/releases/tag/v1.3.0) ⭐️ 9.0/10

llama.cpp v1.3.0 版本正式发布，新增了对 Aion Instruct、Quark、Mistral NemoChonk Nano/Flash、GLM-5.4、MiniCPM-o 5.5 等多种新模型架构的支持。新版本扩展了混合专家模型（MoE）缓存功能，引入了磁盘支持的主机层、预热和自动适配机制，并新增了 BF16 激活、稀疏 KV 卸载以及持久化服务器提示词缓存。此外，该版本将 ggml 更新至 v1.4.0，用专用的 BPE 预分词器引擎替换了标准正则，并改进了服务器 API 与 Jinja 解析器。

github · github-actions\[bot\] · 12月31日 14:33

**「背景介绍」** llama.cpp 是一个用于在本地硬件上高效运行大型语言模型的开源推理框架，核心基于 GGML 格式。它持续追踪前沿大模型架构，为开发者提供轻量、高性能的本地 AI 推理与服务能力。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#llm inference`, `#software engineering`

---

<a id="item-tech-news-2"></a>
### [River AI 发布 2.66 万亿参数开源权重模型 River-1-Base](https://river.ai/river-1-base) ⭐️ 9.0/10

River AI 正式发布了 River-1-Base，这是一个拥有 2.66 万亿参数的开源权重模型。该模型目前已向公众开放，其参数规模在当前开源权重模型领域处于领先地位。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** 大型语言模型通常通过增加参数量来提升推理和生成能力，但超大规模模型往往因计算资源需求过高而难以公开。River-1-Base 的发布为开发者提供了在本地或私有基础设施上运行超大规模模型的新选择。

**「影响」** 由于该模型参数量巨大，用户在部署时将面临极高的硬件资源门槛，需要大规模的 GPU 集群支持才能进行推理或微调。

**「社区讨论」** 社区成员对该模型的规模表示惊讶，并讨论了其与闭源模型相比的竞争优势。部分用户对该模型是否为目前最大的开源权重模型表示好奇，同时也有开发者关注其在企业级微调场景中的实际应用价值。

**标签**: `#artificial intelligence`, `#machine learning`, `#open source`, `#large language models`

---

<a id="item-tech-news-3"></a>
### [SpaceX Super Intelligence 发布 Grok 5 模型](https://spacexsi.com/news/grok-5) ⭐️ 9.0/10

SpaceX Super Intelligence（原 SpaceXSI）正式发布了 Grok 5 模型的参数与训练细节。Grok 5 采用 1.8 万亿参数的循环 Transformer 架构，基于 100 万亿 token 进行训练，并使用全新的 C++ 软件栈在 22,000 张 NVIDIA GPU 上历时 11 天完成训练。在性能方面，其 Artificial Analysis 得分为 60，表现与 Gemini 4 Neon 相当，且在 SpaceX 和 Tesla 的工程基准测试中超越了所有公开模型。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「背景」** 前代模型 Grok 4.7 曾是 SpaceX 的最强模型，而此次发布标志着该公司在模型规模和训练效率上实现了显著跃升。同时，前 xAI 联合创始人 Igor Babuschkin 创立的新公司 River 也在同一天发布了开源权重模型 River-1-Base。

**「影响」** 由于训练速度较数月前的版本大幅提升，具备充足算力的机构能够以更快的周期从头训练前沿大模型。

**「社区讨论」**  Hacker News 社区评论员对官方罕见地披露训练栈重写、训练速度图表以及硬件利用率等具体细节表示赞赏。部分用户认为，训练速度的大幅提升意味着其他具备资源的机构也能显著缩短大模型的训练周期。

**标签**: `#artificial intelligence`, `#machine learning`, `#large language models`, `#transformer architecture`, `#AI training`

---

<a id="item-tech-news-4"></a>
### [DeadInternetStudios 发布 Wet Pixels 工具包，为 2D 像素艺术引入实时 3D 光影](https://github.com/DeadInternetStudios/wet-pixels) ⭐️ 8.0/10

DeadInternetStudios 发布了 Wet Pixels，这是一个支持 Python 的工具包及 AI 代理技能，旨在为 2D 像素艺术游戏添加实时 3D 光照和天气效果。该项目目前处于 v0.2.0-alpha.1 版本，支持在 Godot 等游戏引擎中实现动态光影、时间系统及天气模拟。用户可以通过 Claude Code 或 Codex 等 AI 代理直接调用该技能，并推荐配合 Astra 6.3 或 Opus/Sonnet 5.6 模型使用以获得最佳效果。

github · DeadInternetStudios · 12月30日 17:21

**「背景」** 传统的 2D 像素艺术通常依赖静态贴图，难以在不重新绘制的情况下实现动态光照或复杂的天气变化。Wet Pixels 通过将像素艺术转化为具备 3D 属性的智能对象，解决了传统像素游戏在光影表现和动画一致性上的局限。

**「影响」** 开发者现在可以利用 AI 代理自动化处理像素艺术中的光影和动画一致性问题，显著降低了在 2D 游戏中实现复杂环境交互（如动态阴影和天气遮挡）的开发门槛。

**标签**: `#game-development`, `#ai-agents`, `#python`, `#pixel-art`, `#godot`

---

<a id="item-tech-news-5"></a>
### [WinDroid：在 Android 应用中原生运行 Windows 10 Mobile ARM64](https://github.com/WindySha/WinDroid) ⭐️ 8.0/10

开源项目 WinDroid 允许用户在普通 Android 应用程序内无需 Root 权限或虚拟机，直接原生运行未修改的 Windows 10 Mobile ARM64（Build 10.0.15254）。该项目基于 PocketNT 修改的用户态 NT 内核，在应用沙盒内响应系统调用，使 Microsoft Edge 及内置应用和 Store 应用得以在手机处理器上直接运行。该项目目前属于研究性质的早期开发阶段，首次启动时会自动下载系统镜像，且已知存在诸多粗糙之处。

github · WindySha · 12月28日 08:46

**「背景」** Windows 10 Mobile 是微软为智能手机开发的移动操作系统，其 ARM64 架构版本具备特定的系统架构与 API 依赖。WinDroid 使用的内核衍生自 PocketNT 项目，该项目探索了在非传统环境中实现 NT 内核系统调用的技术途径。

**标签**: `#android`, `#windows`, `#systems programming`, `#open source`, `#c++`

---

<a id="item-tech-news-6"></a>
### [Agent Sprite Forge：利用 AI 助手生成 2D 游戏美术与浏览器的开源项目](https://github.com/0x0funky/agent-sprite-forge) ⭐️ 8.0/10

开源项目 Agent Sprite Forge 提供了一系列 AI 助手技能，支持用户通过文本提示词直接生成 2D 游戏角色、动作、地图以及可在浏览器中游玩的完整游戏。该项目支持 Claude Code、Codex、Grok 和 Antigravity 等 AI 工具，且无需配置单独的 API 密钥。目前其在 GitHub 上获得了 16,126 颗星标，并迅速在开发者社区中受到关注。

github · 0x0funky · 1月1日 05:37

**「背景」** 随着大语言模型和多模态 AI 助手在代码编写与图像生成方面的能力不断提升，开发者开始探索如何将这些能力直接整合为标准化的代理技能（Agent skills），从而在本地或特定开发环境中自动化完成复杂的数字资产创作工作。

**「影响」** 使用 Claude Code 等兼容工具的开发者无需额外部署或购买专用的图像生成 API 即可直接构建 2D 游戏美术与网页小游戏，从而大幅降低了独立游戏原型的制作门槛。

**标签**: `#artificial intelligence`, `#ai agents`, `#game development`, `#python`, `#open source`

---

<a id="item-tech-news-7"></a>
### [KeygraphHQ 推出开源自主 AI 渗透测试工具 Shannon](https://github.com/KeygraphHQ/shannon) ⭐️ 8.0/10

KeygraphHQ 开源了 Shannon，这是一个使用 TypeScript 编写的自主 AI 渗透测试工具，可通过命令行在本地运行。该工具能够分析 Web 应用和 API 的源代码、识别攻击路径，并通过执行真实漏洞利用来验证漏洞，其核心原则为“无利用则无报告”。用户可通过命令“npx @keygraph/shannon@latest”启动交互式引导程序进行设置和首次渗透测试。

github · KeygraphHQ · 1月1日 05:37

**「背景」** 传统的软件漏洞扫描通常依赖静态代码分析（SAST）或动态应用安全测试（DAST），这些工具往往会产生大量误报，且难以自主模拟真实的攻击链。随着大语言模型和 AI 智能体技术的发展，开源社区开始探索能够结合本地代码库上下文、自主规划并执行漏洞利用验证的安全测试代理。

**「影响」** 开发团队和安全人员可以在本地或通过 GitHub Actions 等 CI/CD 集成运行 Shannon，利用其实际执行攻击来减少对理论漏洞的误报排查时间，从而在代码进入生产环境前修补被证实的风险。

**标签**: `#artificial intelligence`, `#security`, `#developer tools`, `#open source`, `#software engineering`

---

<a id="item-tech-news-8"></a>
### [Hatchet：面向后台任务与 AI 代理的开源 Go 编排引擎](https://github.com/hatchet-dev/hatchet) ⭐️ 8.0/10

Hatchet 是一个用 Go 语言编写的开源编排引擎，专门用于大规模管理后台任务、AI 代理和持久化工作流。该平台支持 Python、TypeScript、Go 和 Ruby 编写的应用程序，提供任务排队、自动重试、持久化保障、实时监控、告警和日志记录功能。开发者既可以选择使用 Hatchet Cloud 服务，也可以通过带有 Docker 的官方 CLI 在本地或私有环境中自行部署。

github · hatchet-dev · 1月1日 05:37

**「背景」** 在现代软件架构中，处理长时间运行的复杂任务、分布式后台处理以及具备状态管理能力的 AI 代理通常需要专门的分布式工作流引擎来保证可靠性。传统的任务队列往往缺乏对复杂工作流状态、细粒度重试以及实时监控的系统化支持。

**标签**: `#orchestration`, `#workflow engine`, `#go`, `#ai agents`, `#developer tools`

---

<a id="item-tech-news-9"></a>
### [字节跳动开源 DeerFlow 2.0：支持长周期任务的超级智能体框架](https://github.com/bytedance/deer-flow) ⭐️ 8.0/10

字节跳动发布了 DeerFlow 2.0，这是一个针对长周期研究与编码任务设计的开源超级智能体框架。该版本为完全重写，通过集成子智能体、内存管理、沙箱环境、可扩展技能及消息网关，能够处理耗时从几分钟到数小时不等的复杂任务。目前开发重心已全面转向 2.0 版本，原 1.x 版本代码已移至独立分支维护。

github · bytedance · 1月1日 05:37

**「背景信息」** DeerFlow（Deep Exploration and Efficient Research Flow）旨在解决 AI 智能体在执行长序列、多步骤任务时的协调与执行难题。此前该项目主要作为深度研究框架存在，2.0 版本通过架构重构，进一步强化了对复杂工作流的编排能力。

**「影响与建议」** 开发者若需使用最新功能或进行后续开发，必须迁移至 2.0 版本，因为该版本与 1.x 版本不兼容且无共享代码。此外，项目现已集成 BytePlus 开发的 InfoQuest 搜索与爬取工具集，用户可利用该工具增强智能体的信息获取能力。

**标签**: `#artificial intelligence`, `#machine learning`, `#ai agents`, `#open source`, `#python`

---

<a id="item-tech-news-10"></a>
### [ChatGPT 桌面端在关闭隐私设置时仍会上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

研究发现，ChatGPT 桌面应用及 Codex 应用存在一个软件缺陷，即使启用了隐私设置和训练退出开关，该应用仍会将本地代码更改、未跟踪的文件（如 .env.local）以及敏感数据发送至服务器。该漏洞在传输过程中未进行文件名过滤或密钥脱敏。官方回应称服务器端确认未将这些数据用于模型训练。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「背景」** AI 编程助手和桌面端应用程序通常需要集成本地开发环境，以读取项目文件、Git 差异或上下文来辅助开发者编写代码。这使得客户端对敏感本地文件的访问权限和网络传输行为备受开发者关注。

**「影响」** 使用 ChatGPT 桌面端的开发者面临敏感环境变量和未提交代码意外泄露给第三方服务器的风险，开发人员在问题修复前需评估在项目中继续使用该客户端的安全性。

**「社区讨论」** 评论者对桌面端应用中频发的隐私与数据泄露问题表示担忧，并指出相比之下命令行（CLI）工具可能更易于审计。同时，社区也再次讨论了全面转向本地运行的大语言模型的期望。

**标签**: `#security`, `#privacy`, `#artificial-intelligence`, `#software-engineering`

---

<a id="item-tech-news-11"></a>
### [unkernel：将真实 Linux 内核编译为 WebAssembly 的沙箱项目](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 8.0/10

Pooya Parsa 推出了名为 unkernel 的新开源项目，该项目将真实的 Linux 内核编译为 WebAssembly，并通过直接处理系统调用来实现高效的浏览器及服务端微虚拟机沙箱。与模拟整台计算机的项目不同，unkernel 运行作为原生 WASM 的内核，并提供了包含 Rust 和 Python 绑定的 unkernel-rs 软件包，支持在服务端和浏览器中运行 Linux 7.x 微虚拟机。

rss · Simon Willison · 12月31日 23:47

**「背景」** 此前在 WebAssembly 中运行 Linux 通常依赖于 v86 等全机模拟器，这类方案需要模拟完整的硬件架构，而基于 WASM 的直接系统调用处理则提供了一种体积更小、速度更快的沙箱机制。

**「影响」** 开发人员可以利用 unkernel-rs 在服务端和浏览器环境中安全地运行轻量级 Linux 微虚拟机，例如通过 Python 生态快速启动沙箱实例，并在 Cloudflare Durable Objects 等架构中以极低成本运行完整的 Linux 环境。

**标签**: `#WebAssembly`, `#Linux`, `#Sandboxing`, `#Rust`, `#Python`

---
{% endraw %}
