from __future__ import annotations

import io
import shutil
import subprocess
from pathlib import Path

import pdfplumber
from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "translated_pdfs"
COPY_DIR = OUT_DIR / "source_copies"
TMP_DIR = ROOT / "tmp" / "pdfs" / "bg_samples"

FONT_PATH = "/System/Library/Fonts/STHeiti Medium.ttc"
FONT_NAME = "STHeiti"
pdfmetrics.registerFont(TTFont(FONT_NAME, FONT_PATH))


FILES = [
    "Lecture_10_6_25_public.pdf",
    "Lecture_10_13_25_public.pdf",
    "Lecture_10_27_25_public.pdf",
    "Lecture_11_3_25_public.pdf",
    "Lecture_11_10_25_public.pdf",
]


TRANSLATIONS: dict[str, list[list[str]]] = {
    "Lecture_10_6_25_public.pdf": [
        ["现代软件", "开发者", "CS146S", "斯坦福大学，2025 年秋季", "Mihail Eric", "themodernsoftware.dev"],
        ["客座讲座 - 2025/10/10（太平洋时间 8:30，420-041）", "Cognition 研究负责人 Silas Alberti", "themodernsoftware.dev"],
        ["AI IDE：从基础到", "高级用户", "themodernsoftware.dev"],
        [
            "为什么",
            "● IDE（集成开发环境）",
            "○ 用于软件开发的一体化工作空间，包含编辑器、编译器、调试器等",
            "",
            "○ 大多数开发工作都在这里完成，因此它天然适合用 AI 增强",
            "○ IDE 的演进总在功能整合与开发者定制之间来回摆动",
            "",
            "themodernsoftware.dev",
        ],
        [
            "简史",
            "IntelliJ IDEA 发布，具备高级的上下文代码导航、",
            "Cursor 发布，成为首批广泛使用的 AI 原生 IDE 之一",
            "Turbo Pascal 发布，第一批真正的 IDE",
            "重构与代码补全能力",
            "",
            "1997 2015",
            "1980 2030",
            "1983 2001 2023",
            "Microsoft Visual Studio 发布，为 C++/Visual Basic 生态",
            "Microsoft VSCode 发布，提供轻量编辑器与高度可扩展的",
            "提供高级调试能力",
            "语言生态",
            "themodernsoftware.dev",
        ],
        [
            "使用方式",
            "● 最常用模式",
            "○ 行内补全",
            "○ 函数级",
            "○ 单文件",
            "○ 多文件",
            "● 真正 AI 原生",
            "○ 后台代理",
            "○ MCP",
            "○ 学习记忆",
            "○ Bugbot（PR 审查）",
            "themodernsoftware.dev",
        ],
        ["我们现场看几个例子", "themodernsoftware.dev"],
        [
            "AI IDE 底层如何工作",
            "Tab 补全",
            "● 当前代码附近的小上下文窗口会被加密",
            "",
            "● 服务器接收请求并运行填空式 LLM",
            "",
            "● 建议结果被发回并展示",
            "聊天",
            "● 将代码块作为嵌入存入服务器语义索引",
            "",
            "（混淆文件名 + 代码）",
            "● 每次查询取回最相关代码块，作为上下文输入 LLM",
            "",
            "",
            "● IDE 会定期重新索引代码块并同步嵌入",
            "",
            "● 通过 Merkle 树计算代码块差异，以高效更新",
            "",
            "themodernsoftware.dev",
        ],
        [
            "最佳实践",
            "● 简单修改时，不必过度讲究提示词",
            "● 更复杂的任务里，你会逐渐变成产品经理",
            "○ 仔细打磨的规格说明文档",
            "themodernsoftware.dev",
        ],
        [
            "最佳实践",
            "● 目标",
            "○ 这次变更的目的是什么",
            "● 定义",
            "○ LLM 需要知道哪些问题前置知识",
            "● 计划",
            "○ 高层实现拆解",
            "● 将被修改的源码文件",
            "○ 代码库哪些部分相关，为什么相关",
            "● 测试用例",
            "○ 如何进行测试",
            "● 边界情况",
            "○ 需要考虑哪些特殊情况",
            "● 范围之外",
            "○ 哪些内容不应被修改",
            "● 后续扩展",
            "○ 哪些变更未来会相关，让 LLM 能提前设计而不是走捷径",
            "themodernsoftware.dev",
        ],
        ["我们现场看几个例子", "themodernsoftware.dev"],
        [
            "最佳实践",
            "● 优化代码库，让人类和代理都能理解正在发生什么",
            "● LLM 的许多困惑来自：把一个混乱仓库当上下文来完成任务",
            "● 通过说明以下内容，为 LLM 提供最佳上下文",
            "○ 仓库导览",
            "○ 文件结构",
            "○ 设置与环境",
            "○ 最佳实践",
            "○ 代码风格",
            "○ 访问模式",
            "○ API 与契约",
            "○ 以上都应被充分文档化",
            "○ 提示：强烈建议在仓库中采用 monorepo 设计",
            "themodernsoftware.dev",
        ],
        [
            "最佳实践",
            "● 用代理配置帮助 LLM 浏览你的代码库",
            "○ claude.md",
            "■ CLAUDE.md 是一个特殊文件，Claude 开始会话时会自动拉入上下文。",
            "它非常适合记录：常用 bash 命令、核心文件和工具函数、",
            "代码风格指南、测试说明。",
            "○ cursorrules",
            "○ AGENTS.md",
            "■ 开放格式",
            "○ llms.txt",
            "■ 为抓取网页的 LLM 提供导航指引",
            "○ 注意：代理不一定总会遵守这些描述/指令；它们主要作为指导。",
            "",
            "themodernsoftware.dev",
        ],
        ["示例", "themodernsoftware.dev"],
        ["我们现场看几个例子", "themodernsoftware.dev"],
    ],
    "Lecture_10_13_25_public.pdf": [
        ["现代软件", "开发者", "CS146S", "斯坦福大学，2025 年秋季", "Mihail Eric", "themodernsoftware.dev"],
        ["客座讲座 - 2025/10/17", "Anthropic Claude Code 创建者 Boris Cherny", "themodernsoftware.dev"],
        ["如何成为代理管理者", "themodernsoftware.dev"],
        [
            "为什么",
            "● 开发方式的演进",
            "○ 单个开发者管理单个开发者的产出",
            "○ 负责人管理多个开发者规模的产出",
            "○ 负责人管理多个开发者规模的产出（由 AI 系统辅助）",
            "",
            "○ 单个开发者管理许多 AI 代理规模的工作",
            "themodernsoftware.dev",
        ],
        [
            "软件团队简史",
            "有开发者管理多样化代理群组的团队",
            "单人开发者处理完整项目",
            "软件团队主流采用，专业化出现",
            "",
            "2023",
            "1940 2030",
            "1960 1970 1990 2025",
            "受 NASA、国防部项目需求推动，第一批软件团队出现",
            "开发者由 AI 编码系统辅助的软件团队",
            "",
            "themodernsoftware.dev",
        ],
        ["目标", "……", "themodernsoftware.dev"],
        [
            "软件任务步骤",
            "● 提供高层需求 🟩",
            "● 将需求转成设计文档 🟩/🟦",
            "● 根据文档实现方案 🟦",
            "● 添加测试 🟦",
            "● 确保 CI（持续集成）通过 🟦",
            "● 代码审查 🟦",
            "● 更新文档 🟦",
            "themodernsoftware.dev",
        ],
        [
            "指导代理的技术",
            "● 代理行为文件（Claude.md/Cursorrules/agents.md）",
            "● Hooks",
            "● Commands",
            "● Subagents",
            "themodernsoftware.dev",
        ],
        [
            "Hooks",
            "● 在预定义事件类型上运行的确定性脚本",
            "○ PreToolUse",
            "○ PostToolUse",
            "○ UserPromptSubmit",
            "○ PreCompact",
            "○ ……以及更多",
            "themodernsoftware.dev",
        ],
        [
            "Commands",
            "● 把常用提示词做成代理可执行的文件",
            "● 用例",
            "○ 运行测试",
            "○ 审查代码",
            "○ 形成 git commit 并 push",
            "themodernsoftware.dev",
        ],
        [
            "Subagents",
            "● 运行时委派",
            "● 子代理的目的在于",
            "○ 为不同类型工作创建不同开发者角色（前端、后端等）",
            "○ 为不同工作流清晰分离上下文",
            "● 提供",
            "○ 定制系统提示词、工具和独立上下文窗口",
            "○ 朝着代理管理其他代理迈进一步",
            "● 用例",
            "○ https://github.com/vijaythecoder/awesome-claude-agents/blob/main/CLAUDE.md",
            "○ https://github.com/SuperClaude-Org/SuperClaude_Framework",
            "themodernsoftware.dev",
        ],
        [
            "最佳实践",
            "● 你需要谨慎的兜底机制",
            "○ 代码库中的测试",
            "○ CI/CD 最佳实践",
            "● 每个代理都要可审计",
            "○ 标记代理生成的每个 diff",
            "● 不同任务类别使用不同模型",
            "● 更复杂任务前期可能需要更多手把手指导，而不是完全异步",
            "",
            "● 经常做 checkpoint（提交）",
            "themodernsoftware.dev",
        ],
        ["工作流演示", "themodernsoftware.dev"],
        [
            "开放问题",
            "● 如何自动化任何任务最初 10-20% 的研究阶段？",
            "● 如何维护待处理任务队列（对一次性变更更容易）？",
            "themodernsoftware.dev",
        ],
    ],
    "Lecture_10_27_25_public.pdf": [
        ["现代软件", "开发者", "CS146S", "斯坦福大学，2025 年秋季", "Mihail Eric", "themodernsoftware.dev"],
        ["客座讲座 - 2025/10/31", "Semgrep CEO Isaac Evans", "themodernsoftware.dev"],
        ["AI 测试与安全", "themodernsoftware.dev"],
        [
            "为什么",
            "● 软件错误会破坏用户对产品/公司的信任，并带来巨额财务成本",
            "",
            "● 当大部分代码由 LLM 编写时，你需要大量护栏来防止这些错误",
            "",
            "themodernsoftware.dev",
        ],
        [
            "现有威胁图景",
            "● SQL 注入",
            "● 跨站脚本攻击",
            "● 认证失效",
            "● 不安全的直接对象引用",
            "● 安全配置错误",
            "● 敏感数据暴露",
            "themodernsoftware.dev",
        ],
        ["漏洞检测技术", "● SAST", "● DAST", "● SCA", "themodernsoftware.dev"],
        [
            "SAST",
            "● 静态应用安全测试",
            "○ 白盒测试技术",
            "○ 分析二进制文件和源代码",
            "● 发生在软件开发生命周期早期，此时发现并修正问题便宜得多",
            "",
            "● 识别 SQL 注入、命令注入、跨站脚本等漏洞",
            "",
            "● 技术",
            "○ 使用模式匹配扫描代码库",
            "themodernsoftware.dev",
        ],
        [
            "DAST",
            "● 动态应用安全测试",
            "○ 黑盒测试技术",
            "○ 模拟现实黑客行为来发现漏洞",
            "● 可贯穿整个 SDLC，误报更少",
            "● 识别 SQL 注入、认证失效、跨站脚本等漏洞",
            "",
            "● 技术",
            "○ 输入模糊测试",
            "○ 操纵会话令牌",
            "○ 配置/header 测试",
            "○ 暴力破解速率限制测试",
            "themodernsoftware.dev",
        ],
        [
            "SCA",
            "● 软件成分分析",
            "○ 深度分析应用使用的开源软件包",
            "● 分析包管理器、基础设施即代码、拉取镜像以发现漏洞",
            "",
            "● 技术",
            "○ 分析依赖包元数据",
            "○ 传递依赖解析",
            "○ 与漏洞数据库匹配",
            "○ 二进制/制品扫描",
            "themodernsoftware.dev",
        ],
        ["发生了什么变化", "● 坏消息：新的 AI 代理攻击向量", "● 好消息：改进 SAST/DAST/SCA 的新技术", "themodernsoftware.dev"],
        ["新的 AI 代理攻击向量", "● 提示注入", "○ 向生成式 AI 系统隐藏或伪装指令，使其偏离预期行为", "themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        ["新的 AI 代理攻击向量", "● 工具误用", "○ 通过欺骗性提示操纵代理，滥用其集成工具", "themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        ["新的 AI 代理攻击向量", "● 代码攻击", "○ 利用代理执行代码的能力，未授权访问执行环境", "themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        [
            "新的 AI 代理攻击向量",
            "● 提示注入",
            "● 隐藏或误导生成式 AI 系统的指令，使其偏离预期行为",
            "● 工具误用",
            "○ 通过欺骗性提示操纵代理，滥用其集成工具",
            "● 意图破坏",
            "○ 操纵代理计划，使行动偏离原始意图",
            "● 身份伪装",
            "○ 利用被攻破的认证冒充合法代理",
            "● 代码攻击",
            "○ 利用代理执行代码的能力，未授权访问执行环境",
            "themodernsoftware.dev",
        ],
        ["发生了什么变化", "● “左移”安全比以往更容易实现", "● 可以在工作流中引入 LLM 来发现问题", "● 自动化渗透测试", "themodernsoftware.dev"],
        ["LLM 如何用于安全与测试", "themodernsoftware.dev"],
        [
            "局限",
            "● 在 AI SAST 中，误报率极高",
            "○ Claude Code/Codex 视漏洞类型可能达到 50-100%",
            "○ 相比之下，传统 SAST 技术也有 50%+",
            "● 现有基准常常不现实，因此很难评估 LLM",
            "● 非确定性分析",
            "○ 多次运行同一提示会得到不同结果：怎么知道已捕获所有漏洞？",
            "",
            "○ 上下文腐化",
            "■ 并非所有上下文都同等重要",
            "○ 压缩",
            "■ 总结内容以放入上下文",
            "themodernsoftware.dev",
        ],
        [
            "开放问题",
            "● 如何降低漏洞检测中的误报和幻觉？",
            "● 如何验证 LLM 生成的补丁是安全的，且不会引入回归？",
            "",
            "● LLM 如何解释为什么标记漏洞或提出修复？",
            "● 衡量 LLM AppSec 表现的正确基准是什么？",
            "● 如何把 LLM 嵌入 CI/CD，同时不让团队被噪声淹没？",
            "",
            "● 如果 AI 生成的补丁引入漏洞，谁负责？",
            "themodernsoftware.dev",
        ],
    ],
    "Lecture_11_3_25_public.pdf": [
        ["现代软件", "开发者", "CS146S", "斯坦福大学，2025 年秋季", "Mihail Eric", "themodernsoftware.dev"],
        ["客座讲座 - 2025/11/7", "Graphite CPO Tomas Reimers", "themodernsoftware.dev"],
        ["AI 代码审查", "themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        ["为什么", "● 软件代码审查是最高杠杆的活动之一：它能让你成为更好的工程师，", "并提升整个团队的代码质量", "themodernsoftware.dev"],
        [
            "统计数据",
            "● 代码审查的错误检测率为 55-60%，高于不同测试方式的 25-45%",
            "",
            "● 对有/无代码审查程序错误的研究显示：每 100 行错误从 4.5 降至 0.82",
            "",
            "● AT&T 的研究显示，代码审查让生产力提升 14%，缺陷减少 90%",
            "",
            "来源：Coding Horror",
            "themodernsoftware.dev",
        ],
        ["要抓什么", "● 逻辑与正确性错误", "themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        ["要抓什么", "● 可读性与可维护性", "themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        ["要抓什么", "● 性能", "themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        ["要抓什么", "● 安全", "themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        ["要抓什么", "● 最佳实践", "themodernsoftware.dev"],
        ["themodernsoftware.dev"],
        ["来源：Blake Smith", "themodernsoftware.dev"],
        [
            "什么是好的代码审查",
            "这样不行",
            "vs",
            "我看到你的新方法沿用了此文件中的既有风格，并接收 [X] 个参数。",
            "这么多参数会降低可读性，也暗示这个函数承担了过多职责。",
            "你觉得是否可以在后续 PR 中重构这个方法和已有方法，",
            "减少这个方法以及已有方法",
            "接收的参数数量？",
            "themodernsoftware.dev",
        ],
        ["新的 AI 世界", "● Graphite（11/7 客座讲座）", "● Greptile", "● Coderabbit", "● Claude Code / Codex", "themodernsoftware.dev"],
        ["发生了什么变化", "● 效率", "● 一致性", "● 知识共享", "● 降低认知负担", "● 持续改进", "● 对代码的整体理解", "themodernsoftware.dev"],
        ["来源：Greptile", "themodernsoftware.dev"],
        ["来源：Graphite", "themodernsoftware.dev"],
        ["我们来现场看 AI 代码审查", "themodernsoftware.dev"],
        [
            "局限",
            "● 需要更多配置/设置",
            "● 误报",
            "○ 必须训练系统 → 持续学习",
            "● 还不能捕捉代码习惯用法和仓库最佳实践",
            "● 还不能处理复杂业务逻辑和架构决策",
            "○ 但这正是仍然需要人的地方",
            "● 对安全变更必须格外谨慎",
            "● 经常漏掉边界情况",
            "● 有了 AI 编码系统，代码审查比以往更重要",
            "○ 合并和发布的代码由你负责，不能怪 AI",
            "themodernsoftware.dev",
        ],
        ["问题？", "themodernsoftware.dev"],
    ],
    "Lecture_11_10_25_public.pdf": [
        ["现代软件", "开发者", "CS146S", "斯坦福大学，2025 年秋季", "Mihail Eric", "themodernsoftware.dev"],
        ["自动化 UI 与应用", "构建", "themodernsoftware.dev"],
        ["这不是“氛围编程”课", "themodernsoftware.dev"],
        ["……除了今天", "themodernsoftware.dev"],
        ["为什么", "● 现代 SaaS 开发二十多年来一直聚焦于 Web 应用", "themodernsoftware.dev"],
        ["过去的日子", "● LAMP", "● MERN", "● JAM", "● Serverless", "themodernsoftware.dev"],
        ["过去的日子", "客户端  服务端  数据库", "themodernsoftware.dev"],
        ["过去的日子", "themodernsoftware.dev"],
        ["过去的日子", "themodernsoftware.dev"],
        ["尝试 #1：可视化低代码/无代码", "● Wix", "● Squarespace", "● Webflow", "themodernsoftware.dev"],
        ["新的 AI 世界", "● Lovable", "● Replit", "● Vercel v0", "● Base44", "● Cursor/Claude Code 等", "themodernsoftware.dev"],
        [
            "发生了什么变化",
            "● 通过提示词构建一个完整应用",
            "● 工程师正在变得更加跨职能",
            "○ 设计",
            "○ 产品管理",
            "● 现在任何人都能构建应用",
            "○ 比 Webflow、Wix、Squarespace 等第一代无代码平台更友好",
            "themodernsoftware.dev",
        ],
        ["我们现在就做一个应用", "themodernsoftware.dev"],
        ["应用构建器架构", "WebContainer", "themodernsoftware.dev"],
        ["应用构建器系统提示词", "themodernsoftware.dev"],
        [
            "局限",
            "● 一切顺利时都很美好，但一旦出问题，我们又回到原点",
            "",
            "● 提示词只是建议，并非每个用户都理解这一点",
            "● 过去安全一直是个问题",
            "● 如何防止所有这些应用看起来都一样？",
            "● 这些应用现实中到底能复杂到什么程度？",
            "themodernsoftware.dev",
        ],
        ["问题？", "themodernsoftware.dev"],
    ],
}


def group_lines(words: list[dict], y_tol: float = 3.0) -> list[dict]:
    groups: list[list[dict]] = []
    for word in sorted(words, key=lambda w: (w["top"], w["x0"])):
        if not groups or abs(word["top"] - groups[-1][0]["top"]) > y_tol:
            groups.append([word])
        else:
            groups[-1].append(word)

    lines = []
    for group in groups:
        group = sorted(group, key=lambda w: w["x0"])
        text = " ".join(w["text"] for w in group)
        x0 = min(w["x0"] for w in group)
        x1 = max(w["x1"] for w in group)
        top = min(w["top"] for w in group)
        bottom = max(w["bottom"] for w in group)
        lines.append({"text": text, "x0": x0, "x1": x1, "top": top, "bottom": bottom})
    return lines


def font_size_for(line_height: float, text: str) -> float:
    if text == "themodernsoftware.dev":
        return 8.5
    if line_height >= 22:
        return 22
    if line_height >= 17:
        return 15.5
    if line_height >= 13:
        return 11.2
    if line_height >= 10:
        return 8.8
    return 7.2


def fit_text_size(text: str, size: float, max_width: float) -> float:
    if not text or max_width <= 0:
        return size
    width = pdfmetrics.stringWidth(text, FONT_NAME, size)
    while width > max_width and size > 5.2:
        size -= 0.5
        width = pdfmetrics.stringWidth(text, FONT_NAME, size)
    return size


def render_source_pages(src: Path) -> list[Path]:
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    prefix = TMP_DIR / src.stem
    for old in TMP_DIR.glob(f"{src.stem}-*.png"):
        old.unlink()
    subprocess.run(
        [
            "/Users/bigapple/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/pdftoppm",
            "-r",
            "144",
            "-png",
            str(src),
            str(prefix),
        ],
        check=True,
    )
    return sorted(TMP_DIR.glob(f"{src.stem}-*.png"))


def sample_bg(image: Image.Image, page_width: float, page_height: float, line: dict) -> tuple[float, float, float]:
    scale_x = image.width / page_width
    scale_y = image.height / page_height
    pad = 4
    left = max(0, int((line["x0"] - pad) * scale_x))
    right = min(image.width, int((line["x1"] + pad) * scale_x))
    top = max(0, int((line["top"] - pad) * scale_y))
    bottom = min(image.height, int((line["bottom"] + pad) * scale_y))
    if right <= left or bottom <= top:
        return (1, 1, 1)

    crop = image.crop((left, top, right, bottom)).convert("RGB")
    pixels = []
    step = max(1, min(crop.width, crop.height) // 12)
    for y in range(0, crop.height, step):
        for x in range(0, crop.width, step):
            r, g, b = crop.getpixel((x, y))
            if (r + g + b) / 3 > 90:
                pixels.append((r, g, b))
    if not pixels:
        return (1, 1, 1)

    return tuple(
        sorted(channel)[len(channel) // 2] / 255
        for channel in zip(*pixels)
    )


def make_overlay(
    page_width: float,
    page_height: float,
    lines: list[dict],
    translations: list[str],
    page_image: Image.Image,
) -> PdfReader:
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=(page_width, page_height))

    for idx, line in enumerate(lines):
        translated = translations[idx] if idx < len(translations) and translations[idx] else ""
        pad_x = 2.2
        pad_y = 1.8
        x0 = max(0, line["x0"] - pad_x)
        y0 = max(0, page_height - line["bottom"] - pad_y)
        width = min(page_width - x0, line["x1"] - line["x0"] + 2 * pad_x)
        height = line["bottom"] - line["top"] + 2 * pad_y

        c.setFillColor(Color(*sample_bg(page_image, page_width, page_height, line)))
        c.rect(x0, y0, width, height, stroke=0, fill=1)
        if translated:
            size = font_size_for(line["bottom"] - line["top"], translated)
            draw_width = max(width, 90 if size < 10 else 160)
            if line["x0"] < 80 and size >= 14:
                draw_width = page_width - line["x0"] - 45
            size = fit_text_size(translated, size, draw_width)
            c.setFillColorRGB(0, 0, 0)
            c.setFont(FONT_NAME, size)
            baseline = page_height - line["bottom"] + 1.5
            c.drawString(line["x0"], baseline, translated)

    c.save()
    packet.seek(0)
    return PdfReader(packet)


def translate_pdf(src: Path) -> Path:
    COPY_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    copied = COPY_DIR / src.name
    shutil.copy2(src, copied)

    out = OUT_DIR / f"{src.stem}_zh.pdf"
    reader = PdfReader(str(copied))
    writer = PdfWriter()
    rendered_pages = render_source_pages(copied)

    with pdfplumber.open(str(copied)) as pdf:
        page_translations = TRANSLATIONS[src.name]
        for page_index, page in enumerate(reader.pages):
            plumber_page = pdf.pages[page_index]
            words = plumber_page.extract_words(x_tolerance=1, y_tolerance=3) or []
            lines = group_lines(words)
            page_image = Image.open(rendered_pages[page_index])
            overlay = make_overlay(
                float(plumber_page.width),
                float(plumber_page.height),
                lines,
                page_translations[page_index],
                page_image,
            )
            page_image.close()
            page.merge_page(overlay.pages[0])
            writer.add_page(page)

    with out.open("wb") as fh:
        writer.write(fh)
    return out


def main() -> None:
    for name in FILES:
        src = ROOT / name
        out = translate_pdf(src)
        print(out)


if __name__ == "__main__":
    main()
