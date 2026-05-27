#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧠 GitMind-CLI - 智能Git提交信息生成器
Intelligent Git Commit Message Generator

一个轻量级、零依赖的CLI工具，利用AI自动生成语义化、规范的Git提交信息。
A lightweight, zero-dependency CLI tool that uses AI to generate semantic,
conventional Git commit messages.

Author: GitMind Team
Version: 1.0.0
License: MIT
"""

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request
import urllib.error
from pathlib import Path
from typing import Optional, Dict, List, Tuple

__version__ = "1.0.0"

# ═══════════════════════════════════════════════════════════════════════════════
# 🎨 ANSI颜色代码 / ANSI Color Codes
# ═══════════════════════════════════════════════════════════════════════════════
class Colors:
    """ANSI颜色常量"""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BG_GREEN = "\033[42m"
    BG_BLUE = "\033[44m"

# ═══════════════════════════════════════════════════════════════════════════════
# ⚙️ 配置管理 / Configuration Management
# ═══════════════════════════════════════════════════════════════════════════════
class Config:
    """配置管理类"""
    
    CONFIG_DIR = Path.home() / ".config" / "gitmind"
    CONFIG_FILE = CONFIG_DIR / "config.json"
    
    DEFAULT_CONFIG = {
        "provider": "openai",
        "model": "gpt-3.5-turbo",
        "api_key": "",
        "api_base": "",
        "language": "zh",
        "commit_type": "conventional",
        "max_length": 72,
        "auto_commit": False,
        "emoji_enabled": True
    }
    
    PROVIDERS = {
        "openai": {
            "name": "OpenAI",
            "default_model": "gpt-3.5-turbo",
            "api_base": "https://api.openai.com/v1",
            "env_key": "OPENAI_API_KEY"
        },
        "anthropic": {
            "name": "Anthropic Claude",
            "default_model": "claude-3-haiku-20240307",
            "api_base": "https://api.anthropic.com/v1",
            "env_key": "ANTHROPIC_API_KEY"
        },
        "gemini": {
            "name": "Google Gemini",
            "default_model": "gemini-pro",
            "api_base": "https://generativelanguage.googleapis.com/v1",
            "env_key": "GEMINI_API_KEY"
        },
        "deepseek": {
            "name": "DeepSeek",
            "default_model": "deepseek-chat",
            "api_base": "https://api.deepseek.com/v1",
            "env_key": "DEEPSEEK_API_KEY"
        }
    }
    
    COMMIT_TYPES = {
        "feat": {"emoji": "✨", "desc": "新功能 / New feature"},
        "fix": {"emoji": "🐛", "desc": "修复 / Bug fix"},
        "docs": {"emoji": "📚", "desc": "文档 / Documentation"},
        "style": {"emoji": "💎", "desc": "格式 / Code style"},
        "refactor": {"emoji": "♻️", "desc": "重构 / Refactoring"},
        "perf": {"emoji": "⚡", "desc": "性能 / Performance"},
        "test": {"emoji": "🧪", "desc": "测试 / Tests"},
        "chore": {"emoji": "🔧", "desc": "构建 / Chore"},
        "ci": {"emoji": "🚀", "desc": "CI/CD / CI config"},
        "build": {"emoji": "📦", "desc": "构建 / Build"},
        "revert": {"emoji": "⏪", "desc": "回滚 / Revert"}
    }
    
    def __init__(self):
        self._config = self.load()
    
    def load(self) -> Dict:
        """加载配置"""
        if self.CONFIG_FILE.exists():
            try:
                with open(self.CONFIG_FILE, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    # 合并默认配置
                    return {**self.DEFAULT_CONFIG, **config}
            except (json.JSONDecodeError, IOError):
                pass
        return self.DEFAULT_CONFIG.copy()
    
    def save(self):
        """保存配置"""
        self.CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        with open(self.CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(self._config, f, indent=2, ensure_ascii=False)
    
    def get(self, key: str, default=None):
        """获取配置项"""
        return self._config.get(key, default)
    
    def set(self, key: str, value):
        """设置配置项"""
        self._config[key] = value
        self.save()
    
    def get_api_key(self) -> Optional[str]:
        """获取API密钥（优先从环境变量）"""
        provider = self.get("provider")
        env_key = self.PROVIDERS[provider]["env_key"]
        return os.environ.get(env_key) or self.get("api_key")

# ═══════════════════════════════════════════════════════════════════════════════
# 🤖 AI提供商接口 / AI Provider Interface
# ═══════════════════════════════════════════════════════════════════════════════
class AIProvider:
    """AI提供商基类"""
    
    def __init__(self, config: Config):
        self.config = config
    
    def generate_commit_message(self, diff: str, context: str = "") -> str:
        """生成提交信息"""
        raise NotImplementedError
    
    def _make_request(self, url: str, data: Dict, headers: Dict) -> str:
        """发送HTTP请求"""
        try:
            req = urllib.request.Request(
                url,
                data=json.dumps(data).encode('utf-8'),
                headers={**headers, "Content-Type": "application/json"},
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=60) as response:
                return response.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8')
            raise Exception(f"API请求失败: {e.code} - {error_body}")
        except Exception as e:
            raise Exception(f"请求异常: {str(e)}")

class OpenAIProvider(AIProvider):
    """OpenAI提供商"""
    
    def generate_commit_message(self, diff: str, context: str = "") -> str:
        api_key = self.config.get_api_key()
        if not api_key:
            raise Exception("未配置OpenAI API密钥")
        
        api_base = self.config.get("api_base") or "https://api.openai.com/v1"
        model = self.config.get("model") or "gpt-3.5-turbo"
        lang = self.config.get("language", "zh")
        
        prompt = self._build_prompt(diff, context, lang)
        
        data = {
            "model": model,
            "messages": [
                {"role": "system", "content": self._get_system_prompt(lang)},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.3,
            "max_tokens": 200
        }
        
        headers = {"Authorization": f"Bearer {api_key}"}
        response = self._make_request(f"{api_base}/chat/completions", data, headers)
        
        result = json.loads(response)
        return result["choices"][0]["message"]["content"].strip()
    
    def _get_system_prompt(self, lang: str) -> str:
        """获取系统提示词"""
        if lang == "zh":
            return """你是一个专业的Git提交信息生成助手。请根据代码变更生成符合Conventional Commits规范的提交信息。

规则：
1. 使用格式: <type>(<scope>): <subject>
2. type必须是: feat, fix, docs, style, refactor, perf, test, chore, ci, build, revert
3. subject使用祈使句，首字母小写，不超过50字符
4. 只返回提交信息本身，不要任何解释"""
        else:
            return """You are a professional Git commit message generator. Generate commit messages following Conventional Commits specification.

Rules:
1. Format: <type>(<scope>): <subject>
2. Type must be: feat, fix, docs, style, refactor, perf, test, chore, ci, build, revert
3. Use imperative mood, lowercase first letter, max 50 chars
4. Return only the commit message, no explanations"""
    
    def _build_prompt(self, diff: str, context: str, lang: str) -> str:
        """构建提示词"""
        if lang == "zh":
            prompt = f"""请根据以下Git diff生成提交信息：

{diff[:4000]}

"""
            if context:
                prompt += f"\n额外上下文: {context}\n"
            prompt += "\n请生成提交信息（仅返回提交信息本身）:"
        else:
            prompt = f"""Generate a commit message for this Git diff:

{diff[:4000]}

"""
            if context:
                prompt += f"\nAdditional context: {context}\n"
            prompt += "\nGenerate commit message (return only the message):"
        
        return prompt

class AnthropicProvider(AIProvider):
    """Anthropic Claude提供商"""
    
    def generate_commit_message(self, diff: str, context: str = "") -> str:
        api_key = self.config.get_api_key()
        if not api_key:
            raise Exception("未配置Anthropic API密钥")
        
        api_base = self.config.get("api_base") or "https://api.anthropic.com/v1"
        model = self.config.get("model") or "claude-3-haiku-20240307"
        lang = self.config.get("language", "zh")
        
        prompt = self._build_prompt(diff, context, lang)
        
        data = {
            "model": model,
            "max_tokens": 200,
            "temperature": 0.3,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
        
        headers = {
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01"
        }
        
        response = self._make_request(f"{api_base}/messages", data, headers)
        result = json.loads(response)
        return result["content"][0]["text"].strip()
    
    def _build_prompt(self, diff: str, context: str, lang: str) -> str:
        """构建提示词"""
        if lang == "zh":
            return f"""你是一个专业的Git提交信息生成助手。请根据代码变更生成符合Conventional Commits规范的提交信息。

规则：
1. 使用格式: <type>(<scope>): <subject>
2. type必须是: feat, fix, docs, style, refactor, perf, test, chore, ci, build, revert
3. subject使用祈使句，首字母小写，不超过50字符
4. 只返回提交信息本身，不要任何解释

代码变更：
{diff[:4000]}

{"额外上下文: " + context if context else ""}

请生成提交信息："""
        else:
            return f"""You are a professional Git commit message generator. Generate commit messages following Conventional Commits specification.

Rules:
1. Format: <type>(<scope>): <subject>
2. Type must be: feat, fix, docs, style, refactor, perf, test, chore, ci, build, revert
3. Use imperative mood, lowercase first letter, max 50 chars
4. Return only the commit message, no explanations

Git diff:
{diff[:4000]}

{"Additional context: " + context if context else ""}

Generate commit message:"""

# ═══════════════════════════════════════════════════════════════════════════════
# 🛠️ Git操作 / Git Operations
# ═══════════════════════════════════════════════════════════════════════════════
class GitHelper:
    """Git操作辅助类"""
    
    @staticmethod
    def is_git_repo() -> bool:
        """检查当前目录是否为Git仓库"""
        try:
            subprocess.run(
                ["git", "rev-parse", "--git-dir"],
                capture_output=True,
                check=True
            )
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    
    @staticmethod
    def get_staged_diff() -> str:
        """获取暂存区的diff"""
        try:
            result = subprocess.run(
                ["git", "diff", "--cached", "--no-color"],
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout
        except subprocess.CalledProcessError:
            return ""
    
    @staticmethod
    def get_staged_files() -> List[str]:
        """获取暂存区的文件列表"""
        try:
            result = subprocess.run(
                ["git", "diff", "--cached", "--name-only"],
                capture_output=True,
                text=True,
                check=True
            )
            return [f for f in result.stdout.strip().split('\n') if f]
        except subprocess.CalledProcessError:
            return []
    
    @staticmethod
    def get_repo_name() -> str:
        """获取仓库名称"""
        try:
            result = subprocess.run(
                ["git", "remote", "get-url", "origin"],
                capture_output=True,
                text=True
            )
            url = result.stdout.strip()
            # 从URL提取仓库名
            match = re.search(r'/([^/]+?)(?:\.git)?$', url)
            return match.group(1) if match else "unknown"
        except:
            return "unknown"
    
    @staticmethod
    def get_current_branch() -> str:
        """获取当前分支"""
        try:
            result = subprocess.run(
                ["git", "branch", "--show-current"],
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except:
            return "unknown"
    
    @staticmethod
    def commit(message: str) -> bool:
        """执行提交"""
        try:
            subprocess.run(
                ["git", "commit", "-m", message],
                check=True
            )
            return True
        except subprocess.CalledProcessError:
            return False

# ═══════════════════════════════════════════════════════════════════════════════
# 🖥️ UI组件 / UI Components
# ═══════════════════════════════════════════════════════════════════════════════
class UI:
    """用户界面类"""
    
    @staticmethod
    def print_logo():
        """打印Logo"""
        logo = f"""{Colors.CYAN}
   ____ _ _   __  __           _     ____ _     ___ 
  / ___(_) |_|  \/  | ___   __| |___/ ___| |   |_ _|
 | |  _| | __| |\/| |/ _ \ / _` |_  / |   | |    | | 
 | |_| | | |_| |  | | (_) | (_| |/ /| |___| |___ | | 
  \____|_|\__|_|  |_|\___/ \__,_/___|\____|_____|___|
{Colors.RESET}
{Colors.DIM}  智能Git提交信息生成器 v{__version__}{Colors.RESET}
"""
        print(logo)
    
    @staticmethod
    def print_success(message: str):
        """打印成功信息"""
        print(f"{Colors.GREEN}✓{Colors.RESET} {message}")
    
    @staticmethod
    def print_error(message: str):
        """打印错误信息"""
        print(f"{Colors.RED}✗{Colors.RESET} {message}", file=sys.stderr)
    
    @staticmethod
    def print_info(message: str):
        """打印信息"""
        print(f"{Colors.BLUE}ℹ{Colors.RESET} {message}")
    
    @staticmethod
    def print_warning(message: str):
        """打印警告"""
        print(f"{Colors.YELLOW}⚠{Colors.RESET} {message}")
    
    @staticmethod
    def print_commit_preview(message: str, config: Config):
        """打印提交信息预览"""
        print(f"\n{Colors.BOLD}📝 生成的提交信息 / Generated Commit Message:{Colors.RESET}\n")
        print(f"{Colors.CYAN}{'─' * 60}{Colors.RESET}")
        
        # 解析提交信息
        match = re.match(r'^(\w+)(?:\(([^)]+)\))?:\s*(.+)$', message)
        if match:
            commit_type = match.group(1)
            scope = match.group(2) or ""
            subject = match.group(3)
            
            type_info = Config.COMMIT_TYPES.get(commit_type, {"emoji": "📌", "desc": commit_type})
            emoji = type_info["emoji"] if config.get("emoji_enabled") else ""
            
            print(f"{Colors.GREEN}{type_info['desc']}{Colors.RESET}")
            print(f"\n{Colors.BOLD}{emoji} {message}{Colors.RESET}")
        else:
            print(f"{Colors.BOLD}{message}{Colors.RESET}")
        
        print(f"{Colors.CYAN}{'─' * 60}{Colors.RESET}\n")
    
    @staticmethod
    def interactive_confirm(message: str) -> Tuple[bool, str]:
        """交互式确认"""
        print(f"\n{Colors.YELLOW}选项 / Options:{Colors.RESET}")
        print(f"  {Colors.GREEN}[y]{Colors.RESET} - 确认提交 / Confirm")
        print(f"  {Colors.YELLOW}[e]{Colors.RESET} - 编辑 / Edit")
        print(f"  {Colors.BLUE}[r]{Colors.RESET} - 重新生成 / Regenerate")
        print(f"  {Colors.RED}[n]{Colors.RESET} - 取消 / Cancel")
        
        while True:
            try:
                choice = input(f"\n{Colors.BOLD}请选择 / Choose [y/e/r/n]: {Colors.RESET}").strip().lower()
                
                if choice == 'y':
                    return True, message
                elif choice == 'e':
                    edited = input(f"{Colors.BOLD}编辑提交信息 / Edit message: {Colors.RESET}").strip()
                    return True, edited if edited else message
                elif choice == 'r':
                    return False, "regenerate"
                elif choice == 'n':
                    return False, "cancel"
                else:
                    print(f"{Colors.RED}无效选项，请重试 / Invalid option{Colors.RESET}")
            except (EOFError, KeyboardInterrupt):
                print(f"\n{Colors.YELLOW}已取消 / Cancelled{Colors.RESET}")
                return False, "cancel"

# ═══════════════════════════════════════════════════════════════════════════════
# 🎯 核心功能 / Core Functions
# ═══════════════════════════════════════════════════════════════════════════════
def get_provider(config: Config) -> AIProvider:
    """获取AI提供商实例"""
    provider_name = config.get("provider")
    if provider_name == "openai":
        return OpenAIProvider(config)
    elif provider_name == "anthropic":
        return AnthropicProvider(config)
    else:
        # 默认使用OpenAI接口格式
        return OpenAIProvider(config)

def generate_commit(config: Config, context: str = "", auto_commit: bool = False) -> bool:
    """生成并提交"""
    # 检查Git仓库
    if not GitHelper.is_git_repo():
        UI.print_error("当前目录不是Git仓库 / Current directory is not a git repository")
        return False
    
    # 获取diff
    diff = GitHelper.get_staged_diff()
    if not diff:
        UI.print_warning("暂存区为空，请先执行 git add / Staging area is empty, please run git add first")
        return False
    
    # 获取文件列表
    files = GitHelper.get_staged_files()
    UI.print_info(f"检测到 {len(files)} 个文件变更 / Detected {len(files)} file changes")
    
    # 生成提交信息
    try:
        provider = get_provider(config)
        message = provider.generate_commit_message(diff, context)
        
        # 清理提交信息
        message = message.strip().strip('"').strip("'")
        
        # 显示预览
        UI.print_commit_preview(message, config)
        
        # 自动提交或交互式确认
        if auto_commit:
            if GitHelper.commit(message):
                UI.print_success(f"提交成功 / Commit successful: {message[:50]}...")
                return True
            else:
                UI.print_error("提交失败 / Commit failed")
                return False
        else:
            confirmed, result = UI.interactive_confirm(message)
            
            if result == "cancel":
                UI.print_info("已取消 / Cancelled")
                return False
            elif result == "regenerate":
                UI.print_info("重新生成中... / Regenerating...")
                return generate_commit(config, context, auto_commit)
            elif confirmed:
                if GitHelper.commit(result):
                    UI.print_success(f"提交成功 / Commit successful!")
                    return True
                else:
                    UI.print_error("提交失败 / Commit failed")
                    return False
        
    except Exception as e:
        UI.print_error(f"生成失败 / Generation failed: {str(e)}")
        return False

def setup_config(config: Config):
    """交互式配置"""
    UI.print_logo()
    print(f"{Colors.BOLD}⚙️  配置向导 / Configuration Wizard{Colors.RESET}\n")
    
    # 选择提供商
    print(f"{Colors.CYAN}选择AI提供商 / Select AI Provider:{Colors.RESET}")
    providers = list(Config.PROVIDERS.keys())
    for i, (key, info) in enumerate(Config.PROVIDERS.items(), 1):
        print(f"  {Colors.GREEN}[{i}]{Colors.RESET} {info['name']}")
    
    try:
        choice = int(input(f"\n选择 / Choose [1-{len(providers)}]: ")) - 1
        provider = providers[choice]
    except (ValueError, IndexError):
        provider = "openai"
    
    config.set("provider", provider)
    config.set("model", Config.PROVIDERS[provider]["default_model"])
    
    # API密钥
    env_key = Config.PROVIDERS[provider]["env_key"]
    print(f"\n{Colors.CYAN}API密钥设置 / API Key Setup:{Colors.RESET}")
    print(f"{Colors.DIM}建议通过环境变量 {env_key} 设置（更安全）{Colors.RESET}")
    print(f"{Colors.DIM}Recommended to set via environment variable {env_key} (more secure){Colors.RESET}")
    
    api_key = input(f"\n输入API密钥 / Enter API key (or press Enter to skip): ").strip()
    if api_key:
        config.set("api_key", api_key)
    
    # 语言
    print(f"\n{Colors.CYAN}选择语言 / Select Language:{Colors.RESET}")
    print(f"  {Colors.GREEN}[1]{Colors.RESET} 中文 / Chinese")
    print(f"  {Colors.GREEN}[2]{Colors.RESET} English")
    
    lang_choice = input(f"\n选择 / Choose [1-2]: ").strip()
    config.set("language", "zh" if lang_choice == "1" else "en")
    
    # 自定义API Base（可选）
    print(f"\n{Colors.CYAN}自定义API地址 / Custom API Base (可选 / Optional):{Colors.RESET}")
    api_base = input(f"输入自定义API地址 / Enter custom API base (or press Enter to use default): ").strip()
    if api_base:
        config.set("api_base", api_base)
    
    UI.print_success("配置已保存 / Configuration saved!")
    print(f"\n{Colors.DIM}配置文件位置 / Config file: {config.CONFIG_FILE}{Colors.RESET}\n")

def show_config(config: Config):
    """显示当前配置"""
    UI.print_logo()
    print(f"{Colors.BOLD}📋 当前配置 / Current Configuration:{Colors.RESET}\n")
    
    provider = config.get("provider")
    api_key = config.get_api_key()
    
    print(f"  {Colors.CYAN}提供商 / Provider:{Colors.RESET} {Config.PROVIDERS[provider]['name']}")
    print(f"  {Colors.CYAN}模型 / Model:{Colors.RESET} {config.get('model')}")
    print(f"  {Colors.CYAN}API密钥 / API Key:{Colors.RESET} {'已配置 ✓' if api_key else '未配置 ✗'}")
    print(f"  {Colors.CYAN}语言 / Language:{Colors.RESET} {'中文' if config.get('language') == 'zh' else 'English'}")
    print(f"  {Colors.CYAN}提交类型 / Commit Type:{Colors.RESET} {config.get('commit_type')}")
    print(f"  {Colors.CYAN}表情符号 / Emoji:{Colors.RESET} {'启用 ✓' if config.get('emoji_enabled') else '禁用 ✗'}")
    print(f"\n{Colors.DIM}配置文件 / Config file: {config.CONFIG_FILE}{Colors.RESET}\n")

def show_types():
    """显示提交类型说明"""
    UI.print_logo()
    print(f"{Colors.BOLD}📚 Conventional Commits 类型说明 / Type Reference:{Colors.RESET}\n")
    
    for type_key, info in Config.COMMIT_TYPES.items():
        print(f"  {info['emoji']} {Colors.GREEN}{type_key:10}{Colors.RESET} - {info['desc']}")
    
    print(f"\n{Colors.DIM}格式 / Format: <type>(<scope>): <subject>{Colors.RESET}")
    print(f"{Colors.DIM}示例 / Example: feat(auth): add login validation{Colors.RESET}\n")

# ═══════════════════════════════════════════════════════════════════════════════
# 🚀 主入口 / Main Entry
# ═══════════════════════════════════════════════════════════════════════════════
def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="🧠 GitMind-CLI - 智能Git提交信息生成器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例 / Examples:
  gitmind                    # 交互式生成提交信息
  gitmind -a                 # 自动生成并提交
  gitmind -m "修复登录bug"    # 添加上下文生成
  gitmind --setup            # 配置向导
  gitmind --types            # 查看提交类型
        """
    )
    
    parser.add_argument("-a", "--auto", action="store_true", help="自动提交 / Auto commit")
    parser.add_argument("-m", "--message", help="添加上下文 / Add context")
    parser.add_argument("--setup", action="store_true", help="配置向导 / Setup wizard")
    parser.add_argument("--config", action="store_true", help="显示配置 / Show config")
    parser.add_argument("--types", action="store_true", help="提交类型 / Commit types")
    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")
    
    args = parser.parse_args()
    
    config = Config()
    
    if args.setup:
        setup_config(config)
    elif args.config:
        show_config(config)
    elif args.types:
        show_types()
    else:
        UI.print_logo()
        
        # 检查配置
        if not config.get_api_key():
            UI.print_warning("未配置API密钥 / API key not configured")
            print(f"运行 / Run: {Colors.CYAN}gitmind --setup{Colors.RESET} 进行配置\n")
            return
        
        # 生成提交
        success = generate_commit(config, args.message or "", args.auto)
        sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
