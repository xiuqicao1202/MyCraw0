#!/bin/bash
# 
# ~/.zshrc Python3 配置脚本
# 此脚本将为您的zsh配置Python 3环境
#

echo "🔧 配置 ~/.zshrc 使用Python 3..."

# 备份原始配置文件
cp ~/.zshrc ~/.zshrc.backup.$(date +%Y%m%d_%H%M%S)
echo "✅ 已备份原始 ~/.zshrc 文件"

# 检查是否已有Python3配置
if grep -q "# Python3 配置" ~/.zshrc; then
    echo "⚠️  检测到已有Python3配置，将更新配置..."
    # 移除旧配置
    sed -i '' '/# Python3 配置/,/^$/d' ~/.zshrc
fi

# 添加新的Python3配置
cat >> ~/.zshrc << 'EOF'

# Python3 配置 - 自动管理Python环境
# ==========================================

# 函数：智能激活Python环境
smart_python_setup() {
    # 如果在项目目录中且存在特定conda环境，自动激活
    if [[ "$PWD" == *"mini-lab/craw"* ]] && conda env list | grep -q "amazon_crawler"; then
        if [[ "$CONDA_DEFAULT_ENV" != "amazon_crawler" ]]; then
            echo "🐍 自动激活 amazon_crawler 环境..."
            conda activate amazon_crawler 2>/dev/null || true
        fi
    fi
    
    # 如果没有激活conda环境，创建python别名
    if [[ -z "$CONDA_DEFAULT_ENV" ]] && command -v python3 >/dev/null 2>&1; then
        alias python=python3
        alias pip=pip3
    fi
}

# 在每次cd时调用智能设置
chpwd() {
    smart_python_setup
}

# 初始设置
smart_python_setup

# 显示当前Python信息的函数
pyinfo() {
    echo "🐍 Python环境信息:"
    echo "   版本: $(python --version 2>&1)"
    echo "   路径: $(which python)"
    if [[ -n "$CONDA_DEFAULT_ENV" ]]; then
        echo "   Conda环境: $CONDA_DEFAULT_ENV"
    fi
    echo "   Pip版本: $(pip --version 2>&1 | cut -d' ' -f1-2)"
}

EOF

echo "✅ 已添加Python3配置到 ~/.zshrc"

# 重新加载配置
source ~/.zshrc

echo "🎉 配置完成！"
echo ""
echo "📋 新功能:"
echo "1. 自动在项目目录中激活 amazon_crawler 环境"
echo "2. 智能Python别名管理"
echo "3. 新命令: pyinfo - 显示Python环境信息"
echo ""
echo "🧪 测试配置:"
echo "   运行: pyinfo"
