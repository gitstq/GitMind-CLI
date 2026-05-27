#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitMind-CLI 测试文件
"""

import unittest
import sys
import os
from pathlib import Path

# 添加父目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gitmind import Config, Colors, GitHelper

class TestConfig(unittest.TestCase):
    """测试配置类"""
    
    def setUp(self):
        """测试前准备"""
        self.config = Config()
    
    def test_default_config(self):
        """测试默认配置"""
        self.assertEqual(self.config.get("provider"), "openai")
        self.assertEqual(self.config.get("language"), "zh")
        self.assertEqual(self.config.get("commit_type"), "conventional")
    
    def test_config_set_get(self):
        """测试配置设置和获取"""
        self.config.set("test_key", "test_value")
        self.assertEqual(self.config.get("test_key"), "test_value")
    
    def test_providers_config(self):
        """测试提供商配置"""
        self.assertIn("openai", Config.PROVIDERS)
        self.assertIn("anthropic", Config.PROVIDERS)
        self.assertIn("gemini", Config.PROVIDERS)

class TestColors(unittest.TestCase):
    """测试颜色类"""
    
    def test_color_codes(self):
        """测试颜色代码存在"""
        self.assertTrue(hasattr(Colors, 'RESET'))
        self.assertTrue(hasattr(Colors, 'GREEN'))
        self.assertTrue(hasattr(Colors, 'RED'))
        self.assertTrue(hasattr(Colors, 'BLUE'))

class TestGitHelper(unittest.TestCase):
    """测试Git辅助类"""
    
    def test_is_git_repo(self):
        """测试Git仓库检测"""
        # 在测试目录中应该能检测到Git
        result = GitHelper.is_git_repo()
        # 注意：这个测试取决于是否在git仓库中运行
        self.assertIsInstance(result, bool)

class TestCommitTypes(unittest.TestCase):
    """测试提交类型"""
    
    def test_commit_types_exist(self):
        """测试提交类型配置存在"""
        required_types = ['feat', 'fix', 'docs', 'style', 'refactor']
        for t in required_types:
            self.assertIn(t, Config.COMMIT_TYPES)
    
    def test_commit_type_format(self):
        """测试提交类型格式"""
        for type_key, info in Config.COMMIT_TYPES.items():
            self.assertIn('emoji', info)
            self.assertIn('desc', info)
            self.assertIsInstance(info['emoji'], str)
            self.assertIsInstance(info['desc'], str)

if __name__ == '__main__':
    unittest.main()
