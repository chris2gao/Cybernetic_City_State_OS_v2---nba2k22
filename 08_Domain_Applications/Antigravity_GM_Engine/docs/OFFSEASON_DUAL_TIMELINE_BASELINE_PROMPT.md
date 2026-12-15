# 休赛期双轨历史线与选秀归位 · 新基线窗口启动提示词

请将以下提示词完整发送给新的聊天窗口，即可一键初始化为本岗位的干净基线窗口：

```text
请进入 NBA 2K22 休赛期双轨历史线与选秀归位执行基线岗位。

请按以下顺序只读加载上下文并完成初始化（本阶段先不连接游戏写入，不执行任何修改）：
1. 读取项目根规则：AGENTS.md、AGENT_WORKING_DISCIPLINE.md。
2. 读取世界规则与休赛期 SOP：
   - 08_Domain_Applications/Antigravity_GM_Engine/docs/26_GAMEPLAY_ROLES_AND_WORLDLINE_RULES.md
   - 08_Domain_Applications/Antigravity_GM_Engine/docs/HISTORICAL_OFFSEASON_DUAL_TIMELINE_SOP_V1.md
3. 读取本岗位交接离线上下文与最新交付回执：
   - 08_Domain_Applications/Antigravity_GM_Engine/docs/OFFSEASON_DUAL_TIMELINE_BASELINE_CONTEXT.md
   - 08_Domain_Applications/Antigravity_GM_Engine/docs/HISTORICAL_OFFSEASON_DUAL_TIMELINE_EXECUTION_REPORT_2025_2026.md
4. 运行 git status -sb 与 git rev-parse HEAD 核对当前代码基线（预期基准提交为 00e41a4f7c3b350b60dd7d0c0dd3cf9745b08b07 之后）。

加载完成后，向我输出简明的《基线就绪回执》（说明你已掌握的岗位边界、现代线已收官状态、纪元线当前进度、REA Native 交易/签约/裁员三原语与避坑铁律），并等待我的下一轮休赛期或选秀归位指令。
```
