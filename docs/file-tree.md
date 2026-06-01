# anthropic-engineering-analysis 文件目录树

> 最后更新：2026-05-11

```
anthropic-engineering-analysis/
  RULES.md                      # 项目开发规范
  docs/
    update-log.md               # 开发日志
    file-tree.md                # 本文件
  pitfalls/                     # 踩坑记录
    .gitkeep
  analyze/
    task.md                     # 任务说明和执行流程（含职责分工表）
    article_list.md             # 文章列表和处理进度追踪
    web_fetcher.py              # 网页抓取脚本（python3 web_fetcher.py <URL>）
    process_article.py          # 文章处理脚本
    wordcounter.py              # 字数统计工具
    summary_temp.txt            # 摘要临时文件
    ANALYSIS_COMPLETE.md        # 分析完成报告
    README.md                   # analyze 子目录说明
    source_articles/            # 原文 + 中文翻译（每篇两个 .txt 文件）
      {title}.txt               # 英文原文
      {title}_zh.txt            # 中文翻译
    summary/                    # 每篇文章摘要报告（.md）
      {title}.md
```
