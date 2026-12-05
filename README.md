<div align="center">

<img src="assets/hero.svg" width="100%" alt="CODE XI — Local 3B-4B Specialist SLMs, Deterministic Guardrails, Reverse Engineering, Quant" />

<br />

Building local-first 3B–4B specialist models with millisecond deterministic guardrails — alongside full-stack AI apps, mobile RE, and quant backtesting.

专注垂直小模型微调与确定性护栏，同步开源全栈 AI 应用、移动端逆向、统计推断实验室与量化回测工具。

<p>
  <a href="https://huggingface.co/xiain"><img src="https://img.shields.io/badge/Hugging_Face-xiain-4285F4?style=flat&labelColor=F8F9FA&logo=huggingface&logoColor=202124" alt="Hugging Face xiain" /></a>
  <a href="https://codexi.cn"><img src="https://img.shields.io/badge/Portfolio-codexi.cn-A142F4?style=flat&labelColor=F8F9FA" alt="Portfolio codexi.cn" /></a>
  <a href="https://stat.codexi.cn"><img src="https://img.shields.io/badge/Stat_Lab-stat.codexi.cn-34A853?style=flat&labelColor=F8F9FA" alt="Stat Lab stat.codexi.cn" /></a>
  <a href="mailto:bug2@foxmail.com"><img src="https://img.shields.io/badge/Collaborate-bug2%40foxmail.com-EA4335?style=flat&labelColor=F8F9FA" alt="Collaborate bug2@foxmail.com" /></a>
</p>

<img src="assets/pipeline.svg" width="100%" alt="Guardrail Engine Live Trace" />

</div>

## ⚡ AI Models & Local-First Apps

<table>
  <tr>
    <td width="50%" valign="top">
      <p><strong><a href="https://github.com/2422725977/swift-cypher">⚡ SwiftCypher-4B</a></strong> · <code>Qwen3-4B · 2.33GB+ · MCP</code></p>
      <p><code>#1</code> 3B–4B Live Graph EX <code>70.83%</code> (<code>79.17%</code> ZH), <code>+10%</code> vs Neo4j Official 4B on direction traps, <code>&lt;2ms</code> AST/direction guardrail, <code>swiftcypher-mcp</code>, Docker &amp; CI.</p>
      <p>面向 Neo4j / Memgraph / GraphRAG 的双语 Cypher 模型、毫秒级方向护栏与零依赖 MCP 服务。</p>
      <p><a href="https://github.com/2422725977/swift-cypher">GitHub</a> · <a href="https://github.com/2422725977/swift-cypher/releases/tag/v0.2.0">v0.2.0</a> · <a href="https://huggingface.co/xiain/SwiftCypher-4B-GGUF">🤗 GGUF</a> · <a href="https://huggingface.co/xiain/SwiftCypher-4B-LoRA">LoRA</a></p>
    </td>
    <td width="50%" valign="top">
      <p><strong><a href="https://github.com/2422725977/safeshell">🛡️ SafeShell-3B-v4</a></strong> · <code>Qwen2.5-Coder-3B · Hook &amp; MCP</code></p>
      <p><code>96.0%</code> missing-info refusal, <code>#1</code>/13 ShellCheck clean (<code>98.7%</code>), <code>92%</code> adversarial safety recall, <code>&lt;2ms</code> Claude Code <code>PreToolUse</code> hook &amp; <code>safesh-mcp</code>, Docker &amp; CI.</p>
      <p>防幻觉、经 <code>bash -n</code> / ShellCheck 校验的本地终端护栏、Claude Code Hook 与 MCP 服务。</p>
      <p><a href="https://github.com/2422725977/safeshell">GitHub</a> · <a href="https://github.com/2422725977/safeshell/releases/tag/v0.2.0">v0.2.0</a> · <a href="https://huggingface.co/xiain/SafeShell-3B-v4-GGUF">🤗 GGUF</a> · <a href="https://huggingface.co/xiain/SafeShell-3B-v4-LoRA">LoRA</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <p><strong><a href="https://github.com/2422725977/swift-sql">⚡ SwiftSQL-3B</a></strong> · <code>1.8–3.1GB · 580+ DL · MCP</code></p>
      <p><code>98.77%</code> refusal F1 (vs <code>0%</code> Arctic-R1-7B), <code>100%</code> strict JSON, <code>4.6×</code> faster than 7B reasoning models + <code>swiftsql-mcp</code>, read-only <code>sqlglot</code> gateway, Docker &amp; CI.</p>
      <p>1.8GB 起步、不瞎编字段的双语 Text-to-SQL 模型、只读防删库网关与 MCP 服务。</p>
      <p><a href="https://github.com/2422725977/swift-sql">GitHub</a> · <a href="https://github.com/2422725977/swift-sql/releases/tag/v0.2.0">v0.2.0</a> · <a href="https://huggingface.co/xiain/SwiftSQL-3B-GGUF">🤗 GGUF</a> · <a href="https://huggingface.co/xiain/SwiftSQL-3B-LoRA">LoRA</a></p>
    </td>
    <td width="50%" valign="top">
      <p><strong><a href="https://github.com/2422725977?tab=repositories">📚 KB Agent &amp; 🎙️ TTS Workbench</a></strong> · <code>Full-Stack AI Apps</code></p>
      <ul>
        <li><strong><a href="https://github.com/2422725977/kb-agent">kb-agent</a></strong> — 本地优先个人知识库 RAG：<code>cc-switch</code> 对话/向量双供应商混搭、向量+BM25 混合检索、<code>&lt;100</code> 行自研 Agent Harness 带 <code>[1][2]</code> 原文溯源</li>
        <li><strong><a href="https://github.com/2422725977/tts-workbench">tts-workbench</a></strong> — Next.js 15 + TypeScript 通用多供应商 TTS 工作台：6 家供应商一键切换（Fish/OpenAI/ElevenLabs/Azure/MiniMax）、语音克隆、批量合成与 <code>ffmpeg -c copy</code> 无损拼接</li>
      </ul>
    </td>
  </tr>
</table>

## 🧩 Reverse Engineering, Quant & Research Engineering

| 项目 | 实测深度与核心能力（源自项目 README） | 技术栈 |
| :--- | :--- | :--- |
| **[xuexitong](https://github.com/2422725977/xuexitong)** *(4⭐)*<br>**[yuketang-reverse](https://github.com/2422725977/yuketang-reverse)** | 学习通 6.7.8 梆梆脱壳取 11 个真 dex（121 MB）与 4 通道签到协议还原（通道 A 纯本地 MD5 `enc`）；雨课堂 Flutter/Dart AOT 25 节深度取证（实测 46 条唯一端点、WebSocket 148 op、JS 桥信任边界 + Frida 脚本） | `Android RE` · `Dart AOT` · `Frida` · `mitmproxy` |
| **[quantlab](https://github.com/2422725977/quantlab)** | 向量化（秒级千组参数扫描）+ 事件驱动（盘中止损/A股 T+1/无未来函数）双引擎量化回测工作台，双引擎净值误差 `< 1%`，含 Walk-Forward 样本外检验与稳健性验证 | `Python` · `NumPy` · `Event-driven` |
| **[stat-test-kit](https://github.com/2422725977/stat-test-kit)**<br>[stat.codexi.cn ↗](https://stat.codexi.cn) | 面向高校科研与实验课的轻量统计检验与蒙特卡洛实验台：手写 Welch / ANOVA / Games-Howell / 分块 BCa Bootstrap，自动输出 APA 7th 规范句与 LaTeX 推导，纯内存不落盘 | `FastAPI` · `SciPy` · `Statistics` |
| **[readme-craft](https://github.com/2422725977/readme-craft)**<br>**[exam-diag](https://github.com/2422725977/exam-diag)** | 基于 GitHub 187 个高星仓库实测提炼的 README 编写与评分 Agent Skill；纯 NumPy 贝叶斯知识追踪（BKT）+ 前置知识图错题根因诊断 CLI（附 7 天复习计划） | `Agent Skill` · `BKT` · `Pure Python` |
| **[campus-wired-login](https://github.com/2422725977/campus-wired-login)**<br>**[ctbu-autologin](https://github.com/2422725977/ctbu-autologin)** · **[ctbu-run](https://github.com/2422725977/ctbu-run)** | 零依赖单文件锐捷 ePortal + CAS/SSO 网卡绑定认证（`IP_BOUND_IF` / `SO_BINDTODEVICE` 不顶掉 Wi-Fi）、逐像素验证码匹配自动登录与校园跑自动化服务 | `Zero-dep Python` · `Sockets` · `Flask` |

## 🤝 Capability × Collaboration

<table>
  <tr>
    <td width="50%" valign="top">
      <p><strong>What I Build · 核心能力</strong></p>
      <ul>
        <li><strong>3B–8B SLM Fine-tuning:</strong> SFT / DPO, GGUF quantization, JSON Schema constrained decoding</li>
        <li><strong>Deterministic Guardrails &amp; Full-Stack AI:</strong> <code>&lt;2ms</code> AST / SQL / ShellCheck gates, hybrid RAG, multi-provider TTS &amp; FastAPI/Next.js apps</li>
        <li><strong>RE, Statistics &amp; Quant:</strong> Android unpacking / Dart AOT forensics, statistical inference labs, Walk-Forward backtesting</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <p><strong>Open to Collaborate · 合作方向</strong></p>
      <ul>
        <li><strong>Domain SLM &amp; Private Deployment:</strong> 垂直小模型定制训练、端侧/内网低成本部署</li>
        <li><strong>Agent Guardrail / Text-to-SQL / GraphRAG:</strong> 生产级防幻觉网关、知识库 RAG 与全栈 AI 工具落地</li>
        <li><strong>Protocol Analysis &amp; Quantitative Tooling:</strong> 协议取证、自动化脚本、统计/量化研究工具研发</li>
      </ul>
      <p>Direct reach: <a href="mailto:bug2@foxmail.com">bug2@foxmail.com</a> · <a href="https://codexi.cn">codexi.cn</a> · <a href="https://huggingface.co/xiain">huggingface.co/xiain</a></p>
    </td>
  </tr>
</table>

## 🛠 Tech Stack

- **SLM & AI:** `PyTorch` · `Unsloth` · `Hugging Face` · `Ollama` · `llama.cpp` · `DPO / LoRA` · `BM25 + Vector RAG`
- **Apps & Quantitative:** `Python` · `FastAPI` · `Next.js 15` · `TypeScript` · `SQLite` · `Docker` · `NumPy` · `SciPy` · `Pandas`
- **RE, Network & Security:** `jadx` · `Frida` · `mitmproxy` · `Ghidra` · `Dart AOT / Blutter` · `Sockets`

## 📈 Commit Pulse

<img src="assets/commit-pulse.svg" width="100%" alt="Commit Pulse 60-Day Momentum" />
