#!/usr/bin/env python3
import re
import os
from bs4 import BeautifulSoup
from wordcounter import WordCounter
from translator import Translator
from datetime import datetime

class ArticleProcessor:
    def __init__(self):
        self.word_counter = WordCounter()
        self.translator = Translator()

    def extract_main_content(self, html_content):
        """提取文章正文内容"""
        soup = BeautifulSoup(html_content, 'html.parser')

        # 移除不需要的元素
        for element in soup(['nav', 'footer', 'header', 'aside', 'script', 'style',
                           'iframe', 'svg', 'img', 'input', 'button', 'form']):
            element.decompose()

        # 移除广告和导航相关的类
        ad_nav_classes = ['nav', 'navigation', 'menu', 'ad', 'advertisement',
                         'banner', 'sidebar', 'footer', 'header', 'social',
                         'share', 'comments', 'related', 'popup', 'modal']

        for class_name in ad_nav_classes:
            for element in soup.find_all(class_=re.compile(class_name, re.I)):
                element.decompose()

        # 尝试找到主要内容区域
        main_content = None

        # 常见的内容选择器
        content_selectors = [
            'article',
            '[class*="content"]',
            '[class*="post"]',
            '[class*="article"]',
            'main',
            '.prose',
            '.rich-text'
        ]

        for selector in content_selectors:
            main_content = soup.select_one(selector)
            if main_content:
                break

        # 如果没找到特定内容区域，使用body
        if not main_content:
            main_content = soup.find('body') or soup

        # 提取标题
        title = soup.find('title')
        title_text = title.get_text().strip() if title else ""

        # 提取文章标题（通常是h1）
        article_title = soup.find('h1')
        article_title_text = article_title.get_text().strip() if article_title else title_text

        # 提取文本内容
        text_content = main_content.get_text(separator='\n', strip=True)

        # 清理多余的空行
        lines = [line.strip() for line in text_content.split('\n') if line.strip()]
        cleaned_content = '\n\n'.join(lines)

        return article_title_text, cleaned_content

    def generate_summary(self, content, target_words=120):
        """生成摘要"""
        sentences = re.split(r'[.!?]+', content)
        sentences = [s.strip() for s in sentences if s.strip()]

        if len(sentences) <= 3:
            return content[:target_words*6]  # 粗略估计

        # 简单的摘要算法：取前几句和最后几句
        total_sentences = len(sentences)
        summary_sentences = []

        # 取前1/3的句子
        first_third = max(1, total_sentences // 3)
        summary_sentences.extend(sentences[:first_third])

        # 如果还有空间，取最后几句
        if len(summary_sentences) < target_words / 10:
            last_sentences = min(2, total_sentences - first_third)
            summary_sentences.extend(sentences[-last_sentences:])

        summary = '. '.join(summary_sentences)

        # 调整长度
        words = len(summary.split())
        if words > target_words * 1.5:
            summary = ' '.join(summary.split()[:target_words])
            if not summary.endswith('.'):
                summary += '.'

        return summary

    def identify_key_points(self, title, content):
        """识别文章的核心要点和技术价值"""
        key_points = []

        # 查找技术关键词
        tech_keywords = ['API', 'framework', 'tool', 'system', 'architecture',
                        'algorithm', 'performance', 'security', 'scalability',
                        'integration', 'implementation', 'deployment']

        # 查找价值相关的词
        value_keywords = ['improve', 'enhance', 'optimize', 'increase', 'reduce',
                         'efficient', 'effective', 'better', 'faster', 'easier']

        # 提取包含关键词的句子
        sentences = re.split(r'[.!?]+', content)
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 20 and len(sentence) < 200:
                if any(kw.lower() in sentence.lower() for kw in tech_keywords + value_keywords):
                    key_points.append(sentence)

        # 限制要点数量
        key_points = key_points[:5]

        # 技术价值分析
        tech_value = ""
        if "agent" in title.lower() or "agent" in content.lower()[:1000]:
            tech_value = "本文介绍了智能代理技术的最新进展，提供了实用的实现方案和最佳实践。"

        return key_points, tech_value

    def process_article(self, url, html_content, publish_date=None):
        """处理文章并生成所需文件"""
        # 提取内容
        title, content = self.extract_main_content(html_content)

        # 统计字数
        word_count = self.word_counter.count_words(content)

        # 生成摘要
        summary = self.generate_summary(content)

        # 识别要点
        key_points, tech_value = self.identify_key_points(title, content)

        # 翻译内容
        title_zh, content_zh = self.translator.translate(title, content)

        # 准备文件名
        base_name = title.replace(' ', '_')[:50]  # 限制长度
        base_name = re.sub(r'[^\w_-]', '', base_name)  # 清理特殊字符

        # 创建目录
        os.makedirs('source_articles', exist_ok=True)
        os.makedirs('summary', exist_ok=True)

        # 保存原文
        source_file = f'source_articles/{base_name}.txt'
        with open(source_file, 'w', encoding='utf-8') as f:
            f.write(f"Title: {title}\n")
            f.write(f"URL: {url}\n")
            if publish_date:
                f.write(f"Publish Date: {publish_date}\n")
            f.write(f"Word Count: {word_count}\n")
            f.write("\n" + "="*50 + "\n\n")
            f.write(content)

        # 保存中文翻译
        zh_file = f'source_articles/{base_name}_zh.txt'
        with open(zh_file, 'w', encoding='utf-8') as f:
            f.write(f"标题: {title_zh}\n")
            f.write(f"原文链接: {url}\n")
            if publish_date:
                f.write(f"发布日期: {publish_date}\n")
            f.write(f"字数: {word_count}\n")
            f.write("\n" + "="*50 + "\n\n")
            f.write(content_zh)

        # 生成摘要报告
        summary_file = f'summary/{base_name}.md'
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(f"# {title_zh}\n\n")
            f.write(f"**原标题**: {title}\n")
            f.write(f"**链接**: {url}\n")
            if publish_date:
                f.write(f"**发布日期**: {publish_date}\n")
            f.write(f"**字数**: {word_count}\n")
            f.write(f"**处理日期**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

            f.write("## 摘要\n\n")
            f.write(summary + "\n\n")

            if key_points:
                f.write("## 核心要点\n\n")
                for i, point in enumerate(key_points, 1):
                    f.write(f"{i}. {point}\n")
                f.write("\n")

            if tech_value:
                f.write("## 技术价值\n\n")
                f.write(tech_value + "\n\n")

            f.write("## 统计信息\n\n")
            f.write(f"- 原文字数: {word_count}\n")
            f.write(f"- 摘要字数: {len(summary.split())}\n")
            f.write(f"- 要点数量: {len(key_points)}\n")

        return {
            'title': title,
            'word_count': word_count,
            'summary': summary,
            'key_points': key_points,
            'files': {
                'source': source_file,
                'translation': zh_file,
                'summary': summary_file
            }
        }


if __name__ == "__main__":
    from web_fetcher import fetch_webpage

    # 测试代码
    url = "https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills"

    print(f"正在获取文章: {url}")
    result = fetch_webpage(url)

    if result['success']:
        processor = ArticleProcessor()
        processed = processor.process_article(
            url,
            result['content'],
            publish_date="Oct 16, 2025"
        )

        print("\n处理完成！")
        print(f"标题: {processed['title']}")
        print(f"字数: {processed['word_count']}")
        print("\n生成的文件:")
        for file_type, file_path in processed['files'].items():
            print(f"  - {file_type}: {file_path}")
    else:
        print(f"获取失败: {result['error']}")