#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitMind-CLI 安装脚本
"""

from setuptools import setup, find_packages
import os

# 读取README
readme_path = os.path.join(os.path.dirname(__file__), "README.md")
long_description = ""
if os.path.exists(readme_path):
    with open(readme_path, "r", encoding="utf-8") as f:
        long_description = f.read()

setup(
    name="gitmind-cli",
    version="1.0.0",
    author="GitMind Team",
    author_email="gitmind@example.com",
    description="🧠 智能Git提交信息生成器 - Intelligent Git Commit Message Generator",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/gitmind-cli",
    py_modules=["gitmind"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Version Control :: Git",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "gitmind=gitmind:main",
        ],
    },
    keywords="git commit message ai openai claude gemini cli developer-tools",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/gitmind-cli/issues",
        "Source": "https://github.com/yourusername/gitmind-cli",
    },
)
