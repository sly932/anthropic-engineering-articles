# An update on recent Claude Code quality reports

**原文链接**: https://www.anthropic.com/engineering/april-23-postmortem
**发布日期**: Apr 23, 2026
**处理时间**: 2026-05-11
**字数统计**: 约1500词

## 相关文件
- [原文内容](../source_articles/An_update_on_recent_Claude_Code_quality_reports.txt)
- [中文翻译](../source_articles/An_update_on_recent_Claude_Code_quality_reports_zh.txt)

## 文章摘要

Anthropic 对近期 Claude Code 质量下降问题进行了事后复盘，将问题追溯到三次独立的变更：① 3月4日将默认推理努力程度从 high 降为 medium（已于4月7日回滚）；② 3月26日的缓存优化中引入 bug，导致每个回合都清除了历史推理内容（已于4月10日修复）；③ 4月16日添加了严格限制输出长度的系统提示，与其他提示变更叠加后损害了编程质量（已于4月20日回滚）。三个问题影响不同模型版本、不同时间段，导致表现看起来像广泛的随机退化，给早期排查带来了困难。事后 Anthropic 承诺加强对系统提示变更的管控、扩大内部 dogfood 范围，并重置了所有订阅用户的使用额度。

## 核心要点

- **三大根因**：① 推理努力程度默认值由 high 改为 medium；② 缓存优化 bug 导致每轮持续清除思考历史；③ 系统提示中的冗长限制与其他提示叠加损害编码质量
- **调试难点**：三个问题各自影响不同流量切片，叠加效果形似广泛退化，内部 evals 和 dogfood 均未在早期复现
- **关键教训**：Opus 4.7 在代码审查中发现了 Opus 4.6 未能发现的 bug，证明了提升 Code Review 上下文的价值
- **后续措施**：对所有系统提示变更强制运行逐模型 eval 套件，增加预浸泡期和渐进发布，内部员工使用公开版本 dogfood

## 技术价值

本文是一篇高质量的工程事后复盘，罕见地公开了产品质量问题的根本原因及修复过程。对于运营 LLM 产品的工程团队，它提供了三个直接可借鉴的教训：提示变更需要宽泛的 eval 覆盖、提示缓存优化需要彻底的边界条件测试，以及内部 dogfood 版本必须与公开版本保持一致。文章也展示了 Anthropic 如何利用更强的模型（Opus 4.7）来审查较弱模型（Opus 4.6）引入的 bug。
