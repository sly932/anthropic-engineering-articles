# anthropic-engineering-analysis 开发规范

## 项目说明

抓取并分析 Anthropic Engineering 系列博客（https://www.anthropic.com/engineering），
对每篇文章生成中文翻译和摘要报告。

## 技术栈

- Python 3
- requests（网页抓取）
- Claude LLM（内容解析、翻译、摘要生成）

## 目录结构说明

```
anthropic-engineering-analysis/
  analyze/
    web_fetcher.py        # 网页抓取脚本
    process_article.py    # 文章处理脚本
    wordcounter.py        # 字数统计工具
    task.md               # 任务说明和执行流程
    article_list.md       # 文章列表和完成状态追踪
    source_articles/      # 原文 + 中文翻译（.txt）
    summary/              # 每篇文章的摘要报告（.md）
```

## 文件命名规范

- 原文：`{文章标题下划线连接}.txt`
- 中文翻译：`{文章标题下划线连接}_zh.txt`
- 摘要报告：`{文章标题下划线连接}.md`

## 执行流程

参见 `analyze/task.md`，核心步骤：
1. `python3 web_fetcher.py <URL>` 抓取文章 HTML
2. Claude 解析内容、生成摘要和翻译
3. 写入 source_articles/ 和 summary/
4. 更新 article_list.md 进度

## 注意事项

- 每处理完一篇文章立即更新 `article_list.md`，不要批量更新
- 摘要控制在 100-150 词
- 翻译文件和摘要文件必须同步生成
