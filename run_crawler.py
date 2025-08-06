#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
运行爬虫的简化脚本
"""

import os
import sys
import subprocess
from amazon_crawler import AmazonCrawler

def check_environment():
    """检查环境"""
    print("🔍 检查环境...")
    
    # 检查是否在conda环境中
    if "CONDA_DEFAULT_ENV" not in os.environ:
        print("⚠️  建议在conda环境中运行")
        print("激活环境: conda activate amazon_crawler")
    
    # 检查必要文件
    required_files = ['amazon_crawler.py', 'requirements.txt']
    for file in required_files:
        if not os.path.exists(file):
            print(f"❌ 缺少文件: {file}")
            return False
    
    print("✅ 环境检查通过")
    return True

def install_dependencies():
    """安装依赖"""
    print("📦 安装依赖...")
    
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        print("✅ 依赖安装完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 依赖安装失败: {e}")
        return False

def run_crawler():
    """运行爬虫"""
    print("🚀 启动爬虫...")
    
    try:
        crawler = AmazonCrawler()
        crawler.run()
        print("✅ 爬虫运行完成")
        return True
    except Exception as e:
        print(f"❌ 爬虫运行失败: {e}")
        return False

def show_results():
    """显示结果"""
    print("\n📊 爬取结果:")
    
    # 检查数据文件
    if os.path.exists('data/products.json'):
        import json
        with open('data/products.json', 'r', encoding='utf-8') as f:
            products = json.load(f)
        print(f"📋 产品数量: {len(products)}")
    
    if os.path.exists('data/products.csv'):
        import pandas as pd
        df = pd.read_csv('data/products.csv')
        print(f"📈 CSV文件行数: {len(df)}")
    
    # 检查图片
    if os.path.exists('images'):
        image_count = len([f for f in os.listdir('images') if f.endswith(('.jpg', '.png'))])
        print(f"🖼️  图片数量: {image_count}")
    
    print("\n📁 文件位置:")
    print("- 数据文件: data/")
    print("- 图片文件: images/")
    print("- 日志文件: crawler.log")

def main():
    """主函数"""
    print("=" * 60)
    print("🕷️  亚马逊产品爬虫")
    print("=" * 60)
    
    # 检查环境
    if not check_environment():
        return
    
    # 安装依赖
    if not install_dependencies():
        return
    
    # 运行爬虫
    if not run_crawler():
        return
    
    # 显示结果
    show_results()
    
    print("\n🎉 爬虫任务完成！")

if __name__ == "__main__":
    main() 