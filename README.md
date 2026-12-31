<h1 align="center">Hi, I'm Amano-Tooko 👋</h1>
<p align="center">
  多智能体协作与工程仿真自动化<br>
  <sub>Open-source tools for multi-agent orchestration and CAE automation</sub>
</p>

<table>
<tr>
<td width="50%" align="center"><strong><a href="https://github.com/Amano-Tooko/dsh-quest">Quest</a> · 多 Agent 协作与验收</strong><br><sub>Multi-agent workflows and verification</sub></td>
<td width="50%" align="center"><strong><a href="https://github.com/Amano-Tooko/cae-lanes">cae-lanes</a> · AI 工程仿真与移动端</strong><br><sub>Engineering simulation for AI agents and Android</sub></td>
</tr>
<tr>
<td width="50%" align="center"><a href="https://amano-tooko.github.io/dsh-quest/?case=build"><img width="100%" src="https://raw.githubusercontent.com/Amano-Tooko/dsh-quest/main/assets/workbench.gif" alt="Quest 工作台演示验收失败、修复与重跑"></a></td>
<td width="50%" align="center"><a href="https://amano-tooko.github.io/cae-lanes/?case=plate&amp;lang=zh"><img width="100%" src="https://raw.githubusercontent.com/Amano-Tooko/cae-lanes/main/docs/viewer/media/readme.gif" alt="CalculiX 仿真结果与网格细化演示"></a></td>
</tr>
<tr>
<td width="50%" valign="top">主 Agent 拆解任务，多个子 Agent 分组并行执行。Quest 按依赖关系调度任务，把验收回执送回主对话。<br><br>
<strong>协作</strong> · 各组独立记录任务历史，开发和只读审核可分配不同权限。<br>
<strong>恢复</strong> · 验收失败时暂停下游任务。可重跑的节点按设定次数修复，重新验收后再继续。<br><br>
<strong><a href="https://github.com/Amano-Tooko/dsh-quest/tree/main/plugins/quest-verifier#quest-verifier">Quest Verifier</a> · 独立验收</strong><br>
面向各类 AI Agent，按预设规则离线核验任务产物、测试结果和数值指标，无需启动 Quest 服务。<br><br>
<strong><a href="https://go.chimneys.ai/p/dsh-go-quest">从 DSH Go 商城安装 Quest ↗</a></strong><br>
在手机上只读查看任务进度、验收结果和节点冻结原因。远程主机需运行 Quest 服务，已装完整版时请使用<a href="https://github.com/Amano-Tooko/dsh-quest/tree/main/plugins/dsh-go-quest">独立的 DSH Web 配置</a>。</td>
<td width="50%" valign="top"><strong>CAE Pocket · 网页版与 Android Beta</strong><br><a href="https://caepocket.cn/?utm_source=github">免安装试算三维直杆和二维开孔板</a>。小模型可在本机离线求解。Android 版可配对自有工作站，提交多面耦合与几何非线性工况，取回结果后点查应力。<br><br><strong>AI 仿真工作流</strong> · 通过工程 Skills 和 MCP 工具，让 AI Agent 用 build123d 参数化建模、划分网格、求解并复核结果。<br>

<strong>网格</strong> · 使用 Gmsh 划分网格并局部加密，已集成大连理工大学的 <a href="https://atomgit.com/yanhekaiyuan/parallel_tetmesh">PanaParaMesher</a>，用于并行细化四面体网格。<br>
<strong>求解</strong> · 支持开源求解器 CalculiX，电脑端另有 Abaqus、MSC Nastran 和 COMSOL 的部分接口，实际求解需相应授权。<br>
<strong>Nastran</strong> · 电脑端可生成静力 BDF，并将工况转为瞬态或模态分析。<br>
<strong>复核</strong> · 检查反力平衡、网格收敛性及与理论解的偏差。</td>
</tr>
<tr>
<td align="center"><strong><a href="https://amano-tooko.github.io/dsh-quest/?case=build">验收演示 ↗</a></strong> · <a href="https://github.com/Amano-Tooko/dsh-quest/blob/main/README.zh.md#quest-map">模块导航</a> · <a href="https://github.com/Amano-Tooko/dsh-quest">GitHub</a><br>
<img alt="npm" src="https://img.shields.io/npm/v/dsh-quest-service?color=007d73"> <img alt="GitHub stars" src="https://img.shields.io/github/stars/Amano-Tooko/dsh-quest"> <br><a href="https://api.npmjs.org/downloads/point/last-month/dsh-quest-service,dsh-go-quest,dsh-quest-verifier"><img alt="Quest npm downloads" src="https://img.shields.io/badge/npm%20%C2%B7%203%20packages-5%2C559%2F30d-brightgreen"></a></td>
<td align="center"><strong><a href="https://caepocket.cn/?utm_source=github">CAE Pocket 官网 ↗</a></strong> · <a href="https://amano-tooko.github.io/cae-lanes/pocket/">备用入口与旧工程</a> · <a href="https://github.com/Amano-Tooko/cae-lanes/releases/tag/v0.8.1">Android 0.8.1 Beta</a> · <a href="https://amano-tooko.github.io/cae-lanes/?case=plate&amp;lang=zh">开孔板回放</a> · <a href="https://github.com/Amano-Tooko/cae-lanes">GitHub</a><br>
<img alt="PyPI" src="https://img.shields.io/pypi/v/cae-lanes?color=007d73"> <img alt="GitHub stars" src="https://img.shields.io/github/stars/Amano-Tooko/cae-lanes"> <br><img alt="PyPI monthly downloads" src="https://img.shields.io/pypi/dm/cae-lanes?label=PyPI"> <a href="https://github.com/Amano-Tooko/cae-lanes/releases"><img alt="Android APK downloads" src="https://img.shields.io/badge/APK%20downloads-29-00897b"></a><br><img alt="CAE Git clones" src="https://img.shields.io/badge/Clones%20%C2%B7%202026%2F12%2F16%E2%80%9312%2F29-1%2C051-blue"></td>
</tr>
</table>

**联合应用** · [开孔板网格收敛分析](https://github.com/Amano-Tooko/cae-lanes/tree/main/examples/quest_plate)中，Quest 调度不同网格密度的仿真任务，cae-lanes 计算并复核孔边应力。验收通过后生成报告。

## 科研工具 · Research

| 项目 | 用途 |
| --- | --- |
| [paper-fetch-mcp](https://github.com/Amano-Tooko/paper-fetch-mcp) | 检索论文，优先查找开放版本并提取全文 |
| [mcp-libre](https://github.com/Amano-Tooko/mcp-libre) | 在 Word 与 PDF 之间转换文档，保留数学公式 |
| [nastran-gif-tool](https://github.com/Amano-Tooko/nastran-gif-tool) | 将 Nastran 求解结果转成变形动画 |

## 开发工具 · Development

| 项目 | 用途 |
| --- | --- |
| [dsh-task-summary](https://github.com/Amano-Tooko/dsh-task-summary) | 在 DSH 侧栏查看任务进度和历史记录 |
| [dsh-py-resource-monitor](https://github.com/Amano-Tooko/dsh-py-resource-monitor) | 监控 Python 进程的 CPU、GPU、内存占用和运行时长 |
| [qq-bridge-work](https://github.com/Amano-Tooko/qq-bridge-work) | 通过 QQ 接收任务通知、发送远程指令 |
