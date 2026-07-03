# OpenAI 如何使用 Codex

来源文件：`Week 1 Introduction to Coding LLMs and AI Development/how-openai-uses-codex.pdf`

Merged +217 -196

## 目录

- 引言
- 使用场景
- 代码理解
- 重构与迁移
- 性能优化
- 提升测试覆盖率
- 提高开发速度
- 保持工作流不中断
- 探索与构思
- 最佳实践
- 展望

## 引言

Codex 被 OpenAI 的许多技术团队日常使用，包括安全、产品工程、前端、API、基础设施和性能工程等团队。团队用它加速一系列工程任务：从理解复杂系统、重构大型代码库，到发布新功能，以及在紧迫期限内解决事故。

基于对 OpenAI 工程师的访谈和内部使用数据，我们整理了这些使用场景与最佳实践，展示 Codex 如何帮助团队更快推进、提升工作质量，并在规模化环境中管理复杂性。

## 使用场景 1：代码理解

当团队成员入职、调试或调查事故时，Codex 可以帮助他们快速熟悉代码库中的陌生区域。

他们经常用 Codex 定位某个功能的核心逻辑，梳理服务或模块之间的关系，并追踪数据如何流经系统。它也能帮助发现架构模式或文档缺口；否则这些内容通常需要大量人工工作才能整理出来。

在事故响应期间，Codex 能帮助工程师快速进入新的领域：它会呈现组件之间的交互，或追踪失败状态如何在系统中传播。

### 来自团队的轶事

“当我修 bug 时，我会用 Ask mode 看代码库里还有哪些地方可能出现同样问题。”

Performance Engineer, Retrieval Systems

“当我 on-call 时，我会粘贴 stack trace，然后问 Codex auth flow 在哪里。它会直接跳到正确文件，让我能快速分诊。”

Site Reliability Engineer, API Platform

“Codex 回答我‘这件事应该在哪里做？’这类仓库问题时，跨 Terraform 和 Python 的速度比 grep 快得多。”

DevOps Engineer, Infrastructure Services

### 示例提示词

- 这个仓库里的认证逻辑在哪里实现？
- 总结请求如何从入口点流经这个服务直到返回响应。
- 哪些模块会与 `[insert module name]` 交互？失败是如何处理的？

## 使用场景 2：重构与迁移

Codex 常用于跨多个文件或包的变更。例如，当工程师更新 API、改变某种模式的实现方式，或迁移到新的依赖时，Codex 让一致地应用变更变得容易。

当同一更新需要作用于几十个文件时，Codex 尤其有用；当变更需要理解结构和依赖关系，而这些内容无法用正则或查找替换轻松捕获时，它也很有帮助。

团队还会用它做代码清理：拆分过大的模块，用现代模式替换旧模式，或者为了更好的可测试性而整理代码。

### 来自团队的轶事

“Codex 把每个遗留的 `getUserById()` 都换成了我们的新服务模式，并打开了 PR。它用几分钟完成了原本要花几小时的事。”

Backend Engineer, ChatGPT Web

“为了清除发布阻塞项，我让 Codex 扫描旧模式的每个实例，用 Markdown 总结影响，然后打开带修复的 PR。”

Product Engineer, ChatGPT Enterprise

### 示例提示词

- 按关注点把这个文件拆成独立模块，并为每个模块生成测试。
- 把所有 callback-based 的数据库访问转换成 `async/await`。

## 使用场景 3：性能优化

Codex 被用于识别和处理性能瓶颈。

在调优或可靠性工作中，工程师会提示 Codex 分析缓慢或内存密集的代码路径，例如低效循环、重复操作或昂贵查询，并建议优化替代方案。这常常带来有意义的效率和可靠性提升。

Codex 也用于支持代码健康：识别仍在活跃使用的高风险或废弃模式。团队依靠它减少长期技术债，并主动预防回归。

### 来自团队的轶事

“我用 Codex 扫描重复的昂贵 DB 调用。它很擅长标记 hot path，并草拟我稍后可以调优的批量查询。”

Infrastructure Engineer, API Reliability

“Codex 很适合快速发现性能问题。我花 5 分钟写提示词，就能省下 30 分钟工作。”

Platform Engineer, Model Serving

### 示例提示词

- 优化这个循环的内存效率，并解释为什么你的版本更快。
- 找出这个 request handler 中重复的昂贵操作，并建议缓存机会。
- 为这个函数建议一种更快的批量 DB 查询方式。

## 使用场景 4：提升测试覆盖率

Codex 帮助工程师更快编写测试，尤其是在覆盖率很薄或完全缺失的地方。

当处理 bug fix 或重构时，工程师经常让 Codex 建议覆盖边界情况或潜在失败路径的测试。对于新代码，它可以基于函数签名和周边逻辑生成单元测试或集成测试。

Codex 对识别边界条件特别有帮助，例如空输入、最大长度、或不常见但有效的状态。这些情况经常在初始测试中被遗漏。

### 来自团队的轶事

“我把低覆盖率模块交给 Codex 过夜，醒来时就有可运行的单元测试 PR。”

Frontend Engineer, ChatGPT Desktop

“当切换 mono-repo 分支很痛苦时，我让 Codex 写测试并启动 CI，而我继续在自己的分支上工作。”

Backend Engineer, Payments & Billing

### 示例提示词

- 为这个函数编写单元测试，包括边界情况和失败路径。
- 为这个排序工具生成 property-based test。
- 扩展这个测试文件，覆盖围绕 null 输入和非法状态缺失的场景。

## 使用场景 5：提高开发速度

Codex 通过加速开发周期的开头和结尾，帮助团队更快推进。

当启动新功能时，工程师用它搭建样板代码：生成文件夹、模块和 API stub，让可运行代码快速启动，而不必手工连接每个部分。

随着项目接近发布，Codex 通过处理较小但关键的任务来帮助团队赶上紧迫期限，例如分诊 bug、填补最后一公里实现缺口，以及生成 rollout script、telemetry hook 或配置文件。

它也被用来把产品反馈转换成 starter code。工程师经常粘贴用户请求或规格说明，让 Codex 生成粗略草稿，之后再回来精修。

### 来自团队的轶事

“我一整天都在开会，但仍然合并了 4 个 PR，因为 Codex 一直在后台工作。”

Product Engineer, ChatGPT Enterprise

“Codex 帮忙完美交付了 3 到 4 个低优先级修复；这些本来会一直躺在 backlog 里。这让人很有掌控感。”

Full-Stack Engineer, Internal Tools

### 示例提示词

- 为 `POST /events` 搭建一个新的 API route，包含基础校验和日志记录。
- 用这个模板 `[insert example of your telemetry code]` 生成一个 telemetry hook，用于追踪新 onboarding flow 的成功/失败。
- 基于这个规格说明创建 stub 实现：`[insert spec or product feedback]`。

## 使用场景 6：保持工作流不中断

当工程师日程被会议和打断切碎时，Codex 帮助他们保持生产力。

它被用于捕获未完成工作，把笔记转成可运行原型，或派生出以后可以重新访问的探索性任务。这让暂停和恢复工作更容易，不会丢失上下文；尤其适合 on-call 或会议很多的时候。

### 来自团队的轶事

“如果我看到一个顺手能修的问题，我会发起一个 Codex task，而不是切换分支；等我有空时再审它的 PR。”

Backend Engineer, ChatGPT API

“我经常把 Slack thread、Datadog trace、issue 等转发给 Codex，这样我就能专注于高优先级工作。”

API Engineer, Infrastructure Observability

### 示例提示词

- 生成一个重构这个服务的计划，并把它拆成更小的模块。
- Stub 出 retry 逻辑并加一个 TODO：backoff 逻辑我稍后补。
- 总结这个文件，这样我明天可以从离开的地方继续。

## 使用场景 7：探索与构思

Codex 也适合开放式工作，例如寻找替代方案或验证设计决策。你可以提示它用不同方式解决问题、探索不熟悉的模式，或压力测试假设。这有助于浮现权衡、扩展设计选项，并打磨实现选择。

它也用于识别相关 bug。给定一个已知问题或废弃方法，Codex 可以在代码中识别其他类似模式，让团队更容易捕获回归或完成清理工作。

### 来自团队的轶事

“Codex 帮我解决 cold-start problem。我粘贴 spec 和文档，它会搭建代码，或告诉我遗漏了什么。”

Product Engineer, ChatGPT Desktop

“修完 bug 后，我会问 Codex 类似 bug 可能藏在哪里，然后派生后续任务。”

Performance Engineer, Retrieval Systems

### 示例提示词

- 如果这个系统是 event-driven，而不是 request/response，会怎样工作？
- 找出所有手动构建 SQL 字符串，而不是使用我们的 query builder 的模块。
- 用更函数式的风格重写这个，避免 mutation 和 side effect。

## 最佳实践

Codex 在获得结构、上下文和迭代空间时效果最好。下面是 OpenAI 团队正在培养的一些习惯，用于在日常工作中持续获得稳定价值。

### 从 Ask Mode 开始

对于大型变更，先提示 Codex 在 Ask mode 中生成实现计划；这个计划随后会成为你切换到 Code Mode 后继续提示的输入。这种两步流程能让 Codex 保持 grounded，并帮助减少输出错误。Codex 最适合边界清晰的任务：大约是你或一位队友一小时内能完成，或几百行代码能实现的任务。随着模型改进，可以预期它能承担的任务规模会变大。

### 迭代改进 Codex 的开发环境

设置 startup script、环境变量和互联网访问，可以显著降低 Codex 的错误率。运行任务时，留意那些可以通过 Codex 环境配置修正的 build error。这可能需要几轮迭代，但长期来看会带来显著效率收益。

### 像写 GitHub Issue 一样组织提示词

当提示词像 PR 或 issue 中描述变更的方式时，Codex 响应更好。这意味着在相关时包含文件路径、组件名称、diff 和文档片段。使用类似“按照 `[module X]` 中的做法实现这个”的模式，也能改善结果。

### 把 Codex task queue 当作轻量 backlog

发起 task 来捕获旁支想法、部分工作或顺手修复。不必有压力一次生成完整 PR。Codex 很适合作为一个 staging area，等你重新进入专注状态时再回来看。

### 使用 AGENTS.md 提供持久上下文

维护一个 `AGENTS.md` 文件，帮助 Codex 在你的仓库中跨提示更有效地工作。这类文件通常包含命名约定、业务逻辑、已知怪癖，或 Codex 无法仅从代码推断出的依赖。关于如何组织 `AGENTS.md`，可以参考文档。

### 利用 Best of N 改善输出

Best-of-N 功能允许你为单个任务同时生成多个回复，以便快速探索多种方案并选择最佳方案。对于更复杂的任务，你可以审查多个迭代，并组合不同回复中的部分内容，得到更强的结果。

## 展望

Codex 仍处于 research preview，但它已经在我们的构建方式中产生真实影响：帮助我们更快行动、写出更好的代码，并承担那些原本不会被优先处理的工作。

我们对未来潜力感到兴奋。随着模型变得更好、Codex 更深入地集成到我们的工作流中，我们期待解锁更强大的软件开发方式。我们会继续分享沿途学到的经验。
