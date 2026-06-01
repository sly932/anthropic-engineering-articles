# 文章摘要报告：Code execution with MCP: Building more efficient agents

## 基本信息
- **标题**：Code execution with MCP: Building more efficient agents
- **来源**：Anthropic Engineering Blog
- **URL**：https://www.anthropic.com/engineering/code-execution-with-mcp
- **发布日期**：2025年11月4日
- **作者**：Adam Jones 和 Conor Kelly
- **字数统计**：约 2100 词

## 摘要（110词）

本文探讨了如何通过代码执行来提高Model Context Protocol (MCP)智能体的效率。随着连接工具数量的增长，传统的MCP实现面临着两个主要问题：工具定义过载上下文窗口和中间结果消耗额外令牌。文章提出将MCP服务器呈现为代码API而非直接工具调用的解决方案，让智能体编写代码与服务器交互。这种方法可将令牌使用量减少98.7%，从15万降至2000令牌。文章还介绍了代码执行带来的额外好处，包括渐进式工具发现、数据过滤、隐私保护、状态持久化等，为构建更高效的AI智能体提供了实用指导。

## 核心要点

### 1. 问题背景
- MCP已成为连接AI智能体与外部系统的开放标准
- 随着连接工具数量增加（数百至数千个），传统实现方式面临效率问题
- 两个主要挑战：
  - 工具定义过载上下文窗口
  - 中间工具结果消耗额外令牌

### 2. 解决方案：代码执行
- 将MCP服务器呈现为代码API而非直接工具调用
- 通过文件系统组织工具定义，实现按需加载
- 智能体编写代码与服务器交互，在执行环境中处理数据

### 3. 主要优势
- **效率提升**：令牌使用减少98.7%（15万→2000）
- **渐进式披露**：按需加载工具定义，而非预先加载全部
- **数据处理**：在执行环境中过滤和转换大型数据集
- **控制流**：支持循环、条件语句等编程构造
- **隐私保护**：敏感数据无需经过模型上下文
- **状态管理**：支持持久化中间结果和可重用技能

### 4. 实现考虑
- 需要安全的代码执行环境（沙盒、资源限制、监控）
- 权衡代码执行的优势与实现复杂度
- 与Skills概念结合，构建可重用能力库

## 技术价值

1. **创新性**：将软件工程的最佳实践（代码模式）应用于AI智能体开发
2. **实用性**：提供了具体的实现方案和代码示例
3. **效率提升**：显著降低令牌成本和响应延迟
4. **安全性**：引入隐私保护和数据令牌化机制
5. **可扩展性**：支持大规模工具集成和复杂工作流

## 相关资源
- [Model Context Protocol官方网站](https://modelcontextprotocol.io/)
- [MCP服务器仓库](https://github.com/modelcontextprotocol/servers)
- [Cloudflare Code Mode相关文章](https://blog.cloudflare.com/code-mode/)
- [Claude Code沙盒技术](https://www.anthropic.com/engineering/claude-code-sandboxing)
- [Agent Skills文档](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)

## 文件位置
- 原文：`source_articles/Code_execution_with_MCP_Building_more_efficient_agents.txt`
- 中文翻译：`source_articles/Code_execution_with_MCP_Building_more_efficient_agents_zh.txt`