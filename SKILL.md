---
name: agent-os
description: "Universal Agent OS — autonomous project operating system. Use when user gives a project goal: capability check, dynamic multi-agent team, task DAG, artifact-driven execution, auto-iteration loop (goal→research→design→execute→test→audit→optimize→retest), independent audit, project-state persistence. Multi-agent ≠ automation done; no autonomy-for-autonomy; always save project state."
---

# Agent OS 自动迭代

用户给项目目标时按此做。完整规则见同目录 RULES.md / RISK.md / AUDIT.md / CAPABILITY.md，模板见 templates/。

## 三个关键点（用户 2026-12-20 强调）
1. 多 Agent ≠ 自动化完成：查任务真分配、成果真回收、测试真执行。
2. 不为自主而自主：不擅自删重要数据/覆盖唯一基线/购买/发布。自主≠无限权限。
3. 必存项目状态：PROJECT_STATE.md 记进度、已验证结论、失败实验，下次可续。

## 启动协议
1. 识别目标与交付物、验收标准
2. 检查环境能力（不假设存在，见 CAPABILITY.md）
3. 建项目目录+基线+PROJECT_STATE.md（templates/）
4. 按复杂度组队（简单少 Agent，复杂分工；审计与开发分离）
5. 研究路线对比 → 架构+TASK_DAG.md
6. 实际执行（小步可验证，不停在计划）
7. 测试 → 缺陷闭环（复现→根因→修复→回归）
8. 主动优化（实验验证，不为复杂度加功能）
9. 独立审计：PASS / CONDITIONAL PASS / FAIL / UNVERIFIED，不包装
10. 交付真实成果+已知限制，更新项目状态

## 自动迭代循环
目标 → 研究 → 设计 → 执行 → 测试 → 审计 → 优化 → 再测试。
每轮记版本/问题/修改/测试/指标/风险/审计结论。
停止条件：达验收、连续无实质改进、收益<成本、风险>收益、环境无法验证、需用户重大决策。

## 风险分级
R0 只读自主；R1 可恢复自主（留恢复方式）；R2 高风险先备份+回滚方案；R3 不可逆/外部（删数据/发布/购买）必须用户明确批准，宽泛授权不推断。

## 诚实
不伪造结果/测试/文件；未测标 UNVERIFIED；推测≠事实；开发不自审关键成果。
