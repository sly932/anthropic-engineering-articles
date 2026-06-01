# Anthropic Engineering 文章分析工具

这个项目用于分析 Anthropic Engineering 网站的所有文章，提取文章内容并生成摘要报告。

## 项目结构

```
skills/analyze/
├── README.md                 # 本文件，项目说明
├── task.md                   # 任务说明和执行流程
├── article_list.md           # 文章列表和完成状态追踪
├── web_fetcher.py            # 网页抓取工具
│
├── source_articles/          # 原始文章内容存放
│   └── anthropic_engineering_articles_YYYYMMDD_HHMMSS.txt
│
├── summary/                  # 分析报告存放
│   └── anthropic_engineering_summary_YYYYMMDD_HHMMSS.md
│
└── parse_articles.py         # 文章解析工具（已废弃）
```

## 文件说明

### 核心文件

- **`task.md`** - 详细的任务说明文档
  - 描述了完整的分析流程
  - 明确了LLM和脚本的职责分工
  - 包含执行命令和参数说明

- **`web_fetcher.py`** - 网页抓取工具
  - 功能：获取指定URL的网页内容
  - 用法：`python3 web_fetcher.py <URL>`
  - 返回：网页内容和元数据

- **`article_list.md`** - 进度追踪文件
  - 列出所有16篇文章及其状态
  - 追踪每篇文章的完成情况
  - 包含统计信息和分类

### 输出文件夹

- **`source_articles/`** - 存放原始文章内容
  - 文件格式：TXT
  - 包含文章的完整正文内容
  - 按时间戳命名便于版本管理

- **`summary/`** - 存放分析报告
  - 文件格式：Markdown
  - 包含文章摘要、统计信息和分析结果
  - 便于阅读和分享

## 使用方法

### 1. 准备工作
确保已安装Python 3和requests库：
```bash
pip3 install requests
```

### 2. 执行分析
按照 `task.md` 中的流程执行：
1. 获取文章列表
2. 解析文章URL
3. 获取每篇文章内容
4. 分析和生成摘要
5. 保存结果

### 3. 查看结果
- 文章内容：查看 `source_articles/` 文件夹
- 分析报告：查看 `summary/` 文件夹
- 进度状态：查看 `article_list.md`

## 设计理念

### 人机协作
- **LLM负责**：HTML解析、内容提取、摘要生成
- **脚本负责**：网络请求、数据获取
- 充分发挥各自优势，提高效率和准确性

### 模块化设计
- 清晰的文件组织结构
- 功能分离，易于维护
- 支持增量更新和扩展

## 注意事项

1. 网络请求可能需要一定时间
2. 某些文章可能因网络问题获取失败
3. HTML结构变化时需要LLM适应新的结构
4. 输出文件包含时间戳，避免覆盖

## 更新日志

- **2025-12-09**: 创建项目结构
- **2025-12-09**: 完成前2篇文章的详细分析
- **2025-12-09**: 建立文件夹结构并完善文档