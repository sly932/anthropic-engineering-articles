# 文章摘要：Beyond permission prompts - making Claude Code more secure and autonomous

## 基本信息
- **原文标题**：Beyond permission prompts: making Claude Code more secure and autonomous
- **作者**：David Dworken 和 Oliver Weller-Davies
- **发布日期**：2025年10月20日
- **来源**：Anthropic Engineering Blog
- **URL**：https://www.anthropic.com/engineering/claude-code-sandboxing
- **文章字数**：约 850 词

## 文章摘要（128词）

本文介绍了 Claude Code 引入的两项基于沙箱技术的新安全功能，旨在提供更安全的开发环境，同时减少权限提示并提高 Claude 的自主性。文章指出，传统的基于权限的模式虽然安全，但频繁的批准请求会导致"批准疲劳"并降低开发效率。新的沙箱技术通过操作系统级的文件系统隔离和网络隔离，确保 Claude 只能访问预定义的目录和服务器，即使在提示注入的情况下也能保证安全。内部测试显示，沙箱技术可安全减少 84% 的权限提示。文章详细介绍了沙箱化的 bash 工具和网络版 Claude Code 的实现方式，强调了文件系统和网络隔离两者结合的重要性。

## 核心要点

### 1. 安全挑战
- Claude Code 需要访问代码库和文件进行编程工作，这带来了潜在风险
- 提示注入（prompt injection）是一个主要的安全隐患
- 传统的权限模型导致"批准疲劳"，用户可能忽视权限请求的细节

### 2. 沙箱技术解决方案
- **文件系统隔离**：限制 Claude 只能访问特定目录
- **网络隔离**：限制 Claude 只能连接到批准的服务器
- 两项措施必须结合使用才能提供有效保护

### 3. 新功能特性
- **沙箱化的 bash 工具**：
  - 基于 Linux bubblewrap 和 MacOS seatbelt 实现
  - 在预定义边界内自主执行命令
  - 开源项目（anthropic-experimental/sandbox-runtime）
- **网络版 Claude Code**：
  - 在云端隔离沙箱中运行
  - 使用自定义代理处理 git 交互
  - 敏感凭据与沙箱分离

### 4. 实际效果
- 减少 84% 的权限提示
- 提高开发效率和安全性
- 防止敏感信息泄露和恶意软件下载

## 技术价值

### 1. 安全性提升
- 通过多层隔离机制有效防范提示注入攻击
- 即使 Claude 被攻破，攻击也被限制在沙箱内
- 保护 SSH 密钥、git 凭据等敏感信息不被泄露

### 2. 用户体验优化
- 显著减少权限提示次数，避免"批准疲劳"
- 提高开发工作流的流畅性
- 保持安全性的同时增强 Claude 的自主性

### 3. 技术创新
- 基于 OS 级原语的轻量级沙箱实现
- 灵活的配置选项（文件路径和网络域）
- 代理服务架构确保云端版本的安全性

### 4. 开源贡献
- 沙箱运行时已开源，供其他团队使用
- 推动整个 AI 代理生态系统的安全发展
- 为构建安全代理提供了最佳实践参考

## 应用前景

这些沙箱技术不仅适用于 Claude Code，还可以广泛应用于其他 AI 代理和自动化工具中，为整个行业提供了重要的安全解决方案。通过开源方式分享这些技术，Anthropic 正在推动更安全的 AI 开发实践。