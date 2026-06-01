# Scaling Managed Agents: Decoupling the brain from the hands

**原文链接**: https://www.anthropic.com/engineering/managed-agents
**发布日期**: Apr 08, 2026
**处理时间**: 2026-05-11
**字数统计**: 约2000词

## 相关文件
- [原文内容](../source_articles/Scaling_Managed_Agents_Decoupling_the_brain_from_the_hands.txt)
- [中文翻译](../source_articles/Scaling_Managed_Agents_Decoupling_the_brain_from_the_hands_zh.txt)

## 文章摘要

Anthropic 介绍了托管智能体（Managed Agents）——其 Claude 平台上用于长时程智能体工作的托管服务。核心设计哲学是：编排框架（harness）会固化随模型进步而过时的假设，因此需要设计一套稳定的接口层，使底层实现可自由替换。他们将智能体拆分为"大脑"（Claude + harness）、"双手"（沙箱/工具）和"会话"（事件日志）三个独立组件，各自可独立失败和替换。解耦后，p50 TTFT（首个 token 延迟）下降约60%，p95 下降超90%。会话日志作为存在于上下文窗口外的持久化上下文对象，解决了长时程任务超出上下文窗口的问题，同时保持了凭证安全隔离。

## 核心要点

- **核心比喻**：操作系统通过抽象硬件（进程、文件）来适应"尚未被构想出的程序"，托管智能体以相同方式抽象智能体组件
- **三层解耦**：大脑（harness）、双手（sandbox）、会话（event log）独立部署，故障互不影响
- **会话 ≠ 上下文窗口**：会话日志是存在于上下文窗口外的持久化上下文对象，通过 `getEvents()` 灵活查询，支持回溯和重读
- **安全边界**：凭证永远不进入沙箱，通过 git remote 内置认证和 MCP vault 代理实现安全工具调用
- **性能收益**：解耦后 p50 TTFT 下降60%，p95 TTFT 下降超90%

## 技术价值

本文是 Anthropic 托管智能体基础设施架构的深度解读，对构建生产级长时程智能体系统极具参考价值。文章不仅描述了"做了什么"，还深入解释了"为什么"——尤其是"不要养宠物"的分布式系统思维和安全边界的结构性保证，对任何运营 AI 智能体基础设施的工程师都是必读内容。其接口稳定性优先于实现的设计理念，也对构建未来可持续演进的 AI 平台有重要指导意义。
