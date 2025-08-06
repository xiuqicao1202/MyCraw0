#!/bin/bash

# 修复conda环境中的Python路径问题

echo "🔧 修复conda环境Python路径..."

# 获取conda基础路径
CONDA_BASE=$(conda info --base)
ENV_NAME="amazon_crawler"
ENV_PATH="$CONDA_BASE/envs/$ENV_NAME"

echo "📁 Conda基础路径: $CONDA_BASE"
echo "📁 环境路径: $ENV_PATH"

# 检查环境是否存在
if [ ! -d "$ENV_PATH" ]; then
    echo "❌ 环境 $ENV_NAME 不存在"
    exit 1
fi

# 检查环境中的Python
if [ -f "$ENV_PATH/bin/python" ]; then
    echo "✅ 找到环境Python: $ENV_PATH/bin/python"
    echo "📊 Python版本: $($ENV_PATH/bin/python --version)"
else
    echo "❌ 环境中没有找到Python"
    exit 1
fi

# 创建激活脚本
ACTIVATE_SCRIPT="$ENV_PATH/etc/conda/activate.d/env_vars.sh"
mkdir -p "$(dirname "$ACTIVATE_SCRIPT")"

cat > "$ACTIVATE_SCRIPT" << EOF
#!/bin/bash
# 设置环境变量，确保使用conda环境中的Python
export PATH="$ENV_PATH/bin:\$PATH"
echo "🐍 已激活 $ENV_NAME 环境 (Python $($ENV_PATH/bin/python --version))"
EOF

chmod +x "$ACTIVATE_SCRIPT"

echo "✅ 已创建激活脚本: $ACTIVATE_SCRIPT"

# 测试激活
echo "🧪 测试环境激活..."
source "$CONDA_BASE/etc/profile.d/conda.sh"
conda activate "$ENV_NAME"

echo "🎯 当前Python路径: $(which python)"
echo "🎯 当前Python版本: $(python --version)"

echo "✅ 修复完成！"
echo ""
echo "📋 使用方法:"
echo "1. 激活环境: conda activate $ENV_NAME"
echo "2. 运行爬虫: python amazon_crawler.py"
