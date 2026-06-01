# The "think" tool: Enabling Claude to stop and think in complex tool use situations

## 基本信息
- **标题**: The "think" tool: Enabling Claude to stop and think in complex tool use situations
- **发布日期**: 2025年3月20日
- **来源**: Anthropic Engineering Blog
- **URL**: https://www.anthropic.com/engineering/claude-think-tool
- **字数**: 2300词

## 摘要 (126词)
Anthropic has developed a "think" tool that significantly enhances Claude's performance in complex tool use scenarios. Unlike extended thinking which occurs before response generation, this tool allows Claude to pause and reason during conversations, particularly useful when processing external information from tool outputs.

Evaluations on τ-Bench demonstrated substantial improvements: in airline customer service scenarios, the tool achieved a 54% relative performance boost over baseline (0.570 vs 0.370 pass^1 score) when combined with optimized prompting. The tool also showed benefits in retail domains and contributed to state-of-the-art results on SWE-Bench.

The "think" tool is most effective for sequential decision-making, policy-heavy environments, and tool output analysis. Implementation is straightforward, requiring minimal code but offering significant gains in consistency and reliability for complex multi-step tasks where mistakes are costly.

## 核心要点

### 1. "思考"工具的定义和功能
- **与扩展思维的区别**: "思考"工具是在响应生成过程中使用的，而不是之前
- **用途**: 让Claude停下来思考是否有足够信息继续前进
- **适用场景**: 处理外部信息、长链工具调用、多步骤对话

### 2. 性能测试结果
- **τ-Bench航空领域**: 54%的性能提升（0.570 vs 0.370）
- **τ-Bench零售领域**: 从0.783提升到0.812
- **SWE-Bench**: 贡献了1.6%的平均性能提升

### 3. 最佳使用场景
- 工具输出分析
- 策略繁重的环境
- 顺序决策制定
- 复杂的多步骤任务

### 4. 实施建议
- 提供领域特定的示例
- 将复杂指导放在系统提示中
- 监控和调整提示以鼓励有效的思维模式

### 5. 不适用的场景
- 非顺序工具调用
- 简单指令遵循

## 技术价值

### 1. 创新性
- 提出了一种新的推理机制，不同于现有的扩展思维功能
- 在响应生成过程中引入了结构化思考步骤

### 2. 实用性
- 实现简单，只需最少的代码
- 不干扰现有工具或工作流程
- 可以显著提高复杂任务的性能

### 3. 通用性
- 不仅限于Claude 3.7，Claude 3.5也能受益
- 可应用于多个领域（客户服务、软件工程等）

### 4. 可扩展性
- 可以与领域特定的提示优化结合使用
- 支持自定义工具定义

## 文件位置
- **原文**: `/source_articles/The_think_tool_Enabling_Claude_to_stop_and_think_in_complex_tool_use_situations.txt`
- **中文翻译**: `/source_articles/The_think_tool_Enabling_Claude_to_stop_and_think_in_complex_tool_use_situations_zh.txt`