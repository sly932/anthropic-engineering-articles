# anthropic-engineering-analysis API 文档

> 本项目为纯本地脚本，无 HTTP API。记录脚本调用接口。

## 脚本接口

### web_fetcher.py

```bash
python3 analyze/web_fetcher.py <URL>
```

返回包含 `status_code`、`content`、`headers` 的字典（JSON 格式输出到 stdout）。

### process_article.py

```bash
python3 analyze/process_article.py
```

批量处理待抓取的文章。

### wordcounter.py

```bash
python3 analyze/wordcounter.py <file>
```

统计指定文件的字数。
