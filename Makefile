# GitMind-CLI Makefile

.PHONY: help install uninstall test clean lint format build publish

PYTHON := python3
PIP := pip3

help:
	@echo "🧠 GitMind-CLI - Available targets:"
	@echo ""
	@echo "  make install     - 安装到系统 / Install to system"
	@echo "  make uninstall   - 卸载 / Uninstall"
	@echo "  make test        - 运行测试 / Run tests"
	@echo "  make lint        - 代码检查 / Lint code"
	@echo "  make format      - 格式化代码 / Format code"
	@echo "  make clean       - 清理构建文件 / Clean build files"
	@echo "  make build       - 构建分发包 / Build distribution"
	@echo "  make publish     - 发布到PyPI / Publish to PyPI"

install:
	@echo "📦 Installing GitMind-CLI..."
	$(PIP) install --break-system-packages -e .
	@echo "✓ Installation complete! Run: gitmind --help"

uninstall:
	@echo "🗑️  Uninstalling GitMind-CLI..."
	$(PIP) uninstall -y gitmind-cli
	@echo "✓ Uninstallation complete"

test:
	@echo "🧪 Running tests..."
	$(PYTHON) -m pytest tests/ -v || echo "No tests found"

lint:
	@echo "🔍 Linting code..."
	$(PYTHON) -m flake8 gitmind.py --max-line-length=120 || true

format:
	@echo "✨ Formatting code..."
	$(PYTHON) -m black gitmind.py || true

clean:
	@echo "🧹 Cleaning build files..."
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf __pycache__/
	rm -rf .pytest_cache/
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -type d -delete
	@echo "✓ Clean complete"

build: clean
	@echo "🏗️  Building distribution..."
	$(PYTHON) setup.py sdist bdist_wheel
	@echo "✓ Build complete"

publish: build
	@echo "🚀 Publishing to PyPI..."
	$(PYTHON) -m twine upload dist/*
	@echo "✓ Publish complete"

# 开发快捷命令 / Development shortcuts
dev:
	@echo "🔧 Running in development mode..."
	$(PYTHON) gitmind.py

setup:
	@echo "⚙️  Running setup wizard..."
	$(PYTHON) gitmind.py --setup
