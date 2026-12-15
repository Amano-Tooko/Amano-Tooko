# Hi, I'm Amano-Tooko 👋

给 AI agent 做「干活」的工具：多 Agent 协作流水线、CAE 自动化、科研工具链。

**English in one line:** tools that let AI agents actually get work done — a multi-agent orchestration pipeline, CAE automation, and research tooling.

## 🧭 工具生态

![工具生态](assets/ecosystem.png)

核心是 **dsh-quest**：多 Agent 协作流水线（派单 → 后台执行 → 机器判定 → 署名回执 → 自动修复），经 QQ 桥把进度与结果通知给用户；其余工具是它能调度或配套的能力模块。

## 🚀 项目

### 核心：多 Agent 协作流水线

- **[dsh-quest](https://github.com/Amano-Tooko/dsh-quest)** — 多 Agent 协作流水线，所有工具的核心：任务线编排、后台执行、机器判定验收、署名回执、自动修复、控制台画板；通过 QQ 桥通知用户。

### CAE 与科研自动化

- **[cae-lanes](https://github.com/Amano-Tooko/cae-lanes)** — CAE 自动化全流程：参数化建模、网格划分、COMSOL / Abaqus / Creo 仿真与结果处理。
- **[paper-fetch-mcp](https://github.com/Amano-Tooko/paper-fetch-mcp)** — 文献调研 + 全文下载：Unpaywall OA 优先、机构订阅直连、全文文本提取。
- **[mcp-libre](https://github.com/Amano-Tooko/mcp-libre)** — docx↔pdf 公式感知转换（OMML → Word COM，LibreOffice 回退）。

### DeepSeek Harness（DSH）插件

- **[dsh-task-summary](https://github.com/Amano-Tooko/dsh-task-summary)** — 右侧栏任务总览：AI 读写任务、进度记录、历史追踪。
- **[dsh-py-resource-monitor](https://github.com/Amano-Tooko/dsh-py-resource-monitor)** — Python 进程 CPU / GPU / 内存 / 运行时长监控。

### 小工具

- **[gemini-ip-checker](https://github.com/Amano-Tooko/gemini-ip-checker)** — 查代理节点出口 IP 能不能干净访问 Google Gemini。
- **[nastran-gif-tool](https://github.com/Amano-Tooko/nastran-gif-tool)** — Nastran 变形结果一键转 GIF。
- **[qq-bridge-work](https://github.com/Amano-Tooko/qq-bridge-work)** — QQ ⟷ DSH 桥：任务通知、远程指令。

## 联系

有问题欢迎开 issue。
