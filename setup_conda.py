#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conda环境设置脚本
"""

import subprocess
import sys
import os

def run_command(command):
    """运行命令并返回结果"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"命令执行失败: {e}")
        print(f"错误输出: {e.stderr}")
        return None

def create_conda_environment():
    """创建conda环境"""
    env_name = "amazon_crawler"
    
    print("🚀 开始创建conda环境...")
    
    # 检查conda是否安装
    if run_command("conda --version") is None:
        print("❌ 未找到conda，请先安装Anaconda或Miniconda")
        return False
    
    # 检查环境是否已存在
    env_list = run_command("conda env list")
    if env_name in env_list:
        print(f"⚠️  环境 {env_name} 已存在，是否删除重建？(y/n): ", end="")
        choice = input().lower()
        if choice == 'y':
            # 先退出当前环境再删除
            run_command("conda deactivate")
            run_command(f"conda env remove -n {env_name} -y")
        else:
            print("使用现有环境")
    
    # 创建新环境
    print(f"📦 创建conda环境: {env_name}")
    if run_command(f"conda create -n {env_name} python=3.9 -y") is None:
        return False
    
    # 激活环境并安装依赖
    print("📥 安装依赖包...")
    
    # 获取conda环境路径
    conda_prefix = run_command("conda info --base").strip()
    env_python = f"{conda_prefix}/envs/{env_name}/bin/python"
    env_pip = f"{conda_prefix}/envs/{env_name}/bin/pip"
    
    # 首先升级pip
    print("🔄 升级pip...")
    if run_command(f"{env_pip} install --upgrade pip") is None:
        print("❌ pip升级失败")
        return False
    
    # 安装依赖
    install_commands = [
        "requests==2.31.0",
        "beautifulsoup4==4.12.2",
        "selenium==4.15.2",
        "pandas==2.1.3",
        "lxml==4.9.3",
        "fake-useragent==1.4.0",
        "webdriver-manager==4.0.1",
        "Pillow==10.1.0",
        "tqdm==4.66.1",
        "python-dotenv==1.0.0"
    ]
    
    for package in install_commands:
        print(f"安装: {package}")
        if run_command(f"{env_pip} install {package}") is None:
            print(f"❌ 安装失败: {package}")
            return False
    
    print("✅ 环境创建完成！")
    print(f"🎯 激活环境: conda activate {env_name}")
    print("🚀 运行爬虫: python amazon_crawler.py")
    
    return True

def main():
    """主函数"""
    print("=" * 50)
    print("亚马逊爬虫 - Conda环境设置")
    print("=" * 50)
    
    if create_conda_environment():
        print("\n🎉 设置完成！")
        print("\n📋 使用说明:")
        print("1. 激活环境: conda activate amazon_crawler")
        print("2. 运行爬虫: python amazon_crawler.py")
        print("3. 查看结果: 检查 data/ 和 images/ 目录")
    else:
        print("\n❌ 设置失败，请检查错误信息")

if __name__ == "__main__":
    main() 