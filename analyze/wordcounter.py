#!/usr/bin/env python3
import re

class WordCounter:
    def __init__(self):
        pass

    def count_words(self, text):
        """统计英文单词数量"""
        # 移除多余的空白字符
        text = re.sub(r'\s+', ' ', text.strip())

        # 使用正则表达式匹配单词
        words = re.findall(r'\b\w+\b', text)

        return len(words)

    def count_characters(self, text):
        """统计字符数"""
        return len(text)

    def count_characters_no_spaces(self, text):
        """统计不含空格的字符数"""
        return len(text.replace(' ', ''))