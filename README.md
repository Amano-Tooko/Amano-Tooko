<h1 align="center">Hi, I'm Amano-Tooko 👋</h1>
<p align="center">
  我做开源工具，让 AI Agent 在后台执行任务，也能按你的标准检查结果。<br>
  <sub>I build open-source tools for AI agents to run tasks and verify results.</sub>
</p>

<table>
<tr>
<td width="50%" align="center"><strong><a href="https://github.com/Amano-Tooko/dsh-quest">dsh-quest</a> · 任务执行与验收</strong><br><sub>Agent workflows</sub></td>
<td width="50%" align="center"><strong><a href="https://github.com/Amano-Tooko/cae-lanes">cae-lanes</a> · 工程仿真</strong><br><sub>Finite element analysis</sub></td>
</tr>
<tr>
<td width="50%" align="center"><a href="https://amano-tooko.github.io/dsh-quest/?case=build"><img width="100%" src="https://raw.githubusercontent.com/Amano-Tooko/dsh-quest/main/assets/workbench.gif" alt="Quest 工作台演示验收失败、修复与重跑"></a></td>
<td width="50%" align="center"><a href="https://amano-tooko.github.io/cae-lanes/?case=plate&amp;lang=zh"><img width="100%" src="https://raw.githubusercontent.com/Amano-Tooko/cae-lanes/main/docs/viewer/media/readme.gif" alt="CalculiX 仿真结果与网格细化演示"></a></td>
</tr>
<tr>
<td width="50%" valign="top">让 AI 在后台跑构建、测试和批处理。集成测试失败时，Quest 会暂停打包，直到修复后重新验收通过。</td>
<td width="50%" valign="top">从参数化建模、网格划分到 CalculiX 求解。拖动滑块，观察网格加密后孔边应力如何变化。</td>
</tr>
<tr>
<td align="center"><strong><a href="https://amano-tooko.github.io/dsh-quest/?case=build">体验应用发布流水线 ↗</a></strong> · <a href="https://github.com/Amano-Tooko/dsh-quest">GitHub</a><br>
<img alt="npm" src="https://img.shields.io/npm/v/dsh-quest-service?color=007d73"> <img alt="GitHub stars" src="https://img.shields.io/github/stars/Amano-Tooko/dsh-quest"> <img alt="npm monthly downloads" src="https://img.shields.io/npm/dm/dsh-quest-service"></td>
<td align="center"><strong><a href="https://amano-tooko.github.io/cae-lanes/?case=plate&amp;lang=zh">查看 3D 算例 ↗</a></strong> · <a href="https://github.com/Amano-Tooko/cae-lanes">GitHub</a><br>
<img alt="PyPI" src="https://img.shields.io/pypi/v/cae-lanes?color=007d73"> <img alt="GitHub stars" src="https://img.shields.io/github/stars/Amano-Tooko/cae-lanes"> <img alt="PyPI monthly downloads" src="https://img.shields.io/pypi/dm/cae-lanes"></td>
</tr>
</table>

两个项目都能独立使用。也可以让 Quest [调度一组开孔板仿真](https://github.com/Amano-Tooko/cae-lanes/tree/main/examples/quest_plate)，由 cae-lanes 复核求解结果，验收通过后再生成报告。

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
