#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════════
# 🧠 GitMind-CLI 安装脚本
# ═══════════════════════════════════════════════════════════════════════════════

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color
BOLD='\033[1m'

# 打印Logo
print_logo() {
    echo -e "${CYAN}"
    echo '   ____ _ _   __  __           _     ____ _     ___ '
    echo '  / ___(_) |_|  \/  | ___   __| |___/ ___| |   |_ _|'
    echo ' | |  _| | __| |\/| |/ _ \ / _` |_  / |   | |    | | '
    echo ' | |_| | | |_| |  | | (_) | (_| |/ /| |___| |___ | | '
    echo '  \____|_|\__|_|  |_|\___/ \__,_/___|\____|_____|___|'
    echo -e "${NC}"
    echo -e "${BOLD}  智能Git提交信息生成器${NC}"
    echo ""
}

# 检测Python
check_python() {
    echo -e "${BLUE}ℹ${NC} 检测Python环境..."
    
    if command -v python3 &> /dev/null; then
        PYTHON=python3
    elif command -v python &> /dev/null; then
        PYTHON=python
    else
        echo -e "${RED}✗${NC} 未检测到Python，请先安装Python 3.7+"
        exit 1
    fi
    
    PYTHON_VERSION=$($PYTHON --version 2>&1 | awk '{print $2}')
    echo -e "${GREEN}✓${NC} 检测到Python $PYTHON_VERSION"
}

# 检测Git
check_git() {
    echo -e "${BLUE}ℹ${NC} 检测Git..."
    
    if ! command -v git &> /dev/null; then
        echo -e "${RED}✗${NC} 未检测到Git，请先安装Git"
        exit 1
    fi
    
    GIT_VERSION=$(git --version | awk '{print $3}')
    echo -e "${GREEN}✓${NC} 检测到Git $GIT_VERSION"
}

# 安装方式选择
install_method() {
    echo ""
    echo -e "${BOLD}选择安装方式 / Select installation method:${NC}"
    echo ""
    echo -e "  ${GREEN}[1]${NC} 系统安装 (推荐) - 全局可用"
    echo -e "  ${YELLOW}[2]${NC} 本地安装 - 仅当前用户"
    echo -e "  ${BLUE}[3]${NC} 仅复制脚本 - 手动配置"
    echo ""
    
    read -p "请选择 [1-3]: " choice
    
    case $choice in
        1)
            install_system
            ;;
        2)
            install_local
            ;;
        3)
            install_script_only
            ;;
        *)
            echo -e "${YELLOW}⚠${NC} 无效选择，使用默认安装方式"
            install_system
            ;;
    esac
}

# 系统安装
install_system() {
    echo ""
    echo -e "${BLUE}ℹ${NC} 开始系统安装..."
    
    # 复制脚本
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    
    if [ -f "$SCRIPT_DIR/gitmind.py" ]; then
        # 使用pip安装
        if command -v pip3 &> /dev/null; then
            pip3 install --break-system-packages -e "$SCRIPT_DIR" 2>/dev/null || pip3 install -e "$SCRIPT_DIR"
        elif command -v pip &> /dev/null; then
            pip install --break-system-packages -e "$SCRIPT_DIR" 2>/dev/null || pip install -e "$SCRIPT_DIR"
        else
            # 手动安装
            INSTALL_DIR="/usr/local/bin"
            if [ ! -w "$INSTALL_DIR" ]; then
                INSTALL_DIR="$HOME/.local/bin"
                mkdir -p "$INSTALL_DIR"
            fi
            
            cp "$SCRIPT_DIR/gitmind.py" "$INSTALL_DIR/gitmind"
            chmod +x "$INSTALL_DIR/gitmind"
            
            # 添加到PATH
            if [[ ":$PATH:" != *":$INSTALL_DIR:"* ]]; then
                echo "export PATH=\"$INSTALL_DIR:\$PATH\"" >> ~/.bashrc
                echo -e "${YELLOW}⚠${NC} 请运行: source ~/.bashrc 或重新打开终端"
            fi
        fi
        
        echo -e "${GREEN}✓${NC} 安装完成！"
        echo ""
        echo -e "运行 ${CYAN}gitmind --help${NC} 查看使用说明"
        echo -e "运行 ${CYAN}gitmind --setup${NC} 进行配置"
    else
        echo -e "${RED}✗${NC} 未找到 gitmind.py 文件"
        exit 1
    fi
}

# 本地安装
install_local() {
    echo ""
    echo -e "${BLUE}ℹ${NC} 开始本地安装..."
    
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    INSTALL_DIR="$HOME/.local/bin"
    
    mkdir -p "$INSTALL_DIR"
    
    if [ -f "$SCRIPT_DIR/gitmind.py" ]; then
        cp "$SCRIPT_DIR/gitmind.py" "$INSTALL_DIR/gitmind"
        chmod +x "$INSTALL_DIR/gitmind"
        
        # 添加到PATH
        if [[ ":$PATH:" != *":$INSTALL_DIR:"* ]]; then
            if [ -f "$HOME/.bashrc" ]; then
                echo "export PATH=\"$INSTALL_DIR:\$PATH\"" >> "$HOME/.bashrc"
            fi
            if [ -f "$HOME/.zshrc" ]; then
                echo "export PATH=\"$INSTALL_DIR:\$PATH\"" >> "$HOME/.zshrc"
            fi
            echo -e "${YELLOW}⚠${NC} 请运行: source ~/.bashrc (或 ~/.zshrc) 或重新打开终端"
        fi
        
        echo -e "${GREEN}✓${NC} 本地安装完成！"
        echo -e "安装位置: ${CYAN}$INSTALL_DIR/gitmind${NC}"
    else
        echo -e "${RED}✗${NC} 未找到 gitmind.py 文件"
        exit 1
    fi
}

# 仅复制脚本
install_script_only() {
    echo ""
    echo -e "${BLUE}ℹ${NC} 复制脚本到当前目录..."
    
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    
    if [ -f "$SCRIPT_DIR/gitmind.py" ]; then
        cp "$SCRIPT_DIR/gitmind.py" ./gitmind
        chmod +x ./gitmind
        echo -e "${GREEN}✓${NC} 脚本已复制到当前目录"
        echo -e "使用方式: ${CYAN}./gitmind --help${NC}"
    else
        echo -e "${RED}✗${NC} 未找到 gitmind.py 文件"
        exit 1
    fi
}

# 主函数
main() {
    print_logo
    
    echo -e "${BOLD}🚀 GitMind-CLI 安装程序${NC}"
    echo ""
    
    check_python
    check_git
    install_method
    
    echo ""
    echo -e "${GREEN}═══════════════════════════════════════════════════════${NC}"
    echo -e "${GREEN}  🎉 安装成功！${NC}"
    echo -e "${GREEN}═══════════════════════════════════════════════════════${NC}"
    echo ""
    echo "快速开始:"
    echo "  1. 配置API密钥: export OPENAI_API_KEY='your-key'"
    echo "  2. 运行配置向导: gitmind --setup"
    echo "  3. 开始使用: gitmind"
    echo ""
    echo "更多信息:"
    echo "  gitmind --help     查看帮助"
    echo "  gitmind --types    查看提交类型"
    echo "  gitmind --config   查看配置"
    echo ""
}

# 运行主函数
main "$@"
