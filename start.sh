#!/bin/bash

echo "🕷️  亚马逊产品爬虫启动脚本"
echo "================================"

# 检查是否在craw目录
if [ ! -f "amazon_crawler.py" ]; then
    echo "❌ 请在craw目录下运行此脚本"
    exit 1
fi

# 检查conda是否安装
if ! command -v conda &> /dev/null; then
    echo "❌ 未找到conda，请先安装Anaconda或Miniconda"
    exit 1
fi

# 检查环境是否存在
if conda env list | grep -q "amazon_crawler"; then
    echo "✅ 找到amazon_crawler环境"
else
    echo "📦 创建amazon_crawler环境..."
    conda create -n amazon_crawler python=3.9 -y
fi

# 激活环境
echo "🔧 激活conda环境..."
source activate amazon_crawler

# 安装依赖
echo "📥 安装依赖包..."
pip install -r requirements.txt

# 运行爬虫
echo "🚀 启动爬虫..."
python run_crawler.py

echo "✅ 爬虫任务完成！"
echo "📁 查看结果:"
echo "   - 数据文件: data/"
echo "   - 图片文件: images/"
echo "   - 日志文件: crawler.log" 