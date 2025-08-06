#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
验证Python环境配置是否正确
"""

import sys
import os
import subprocess

def run_command(cmd):
    """运行shell命令并返回结果"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.stdout.strip(), result.returncode
    except Exception as e:
        return str(e), 1

def main():
    print("=" * 60)
    print("🔍 Python环境配置验证")
    print("=" * 60)
    
    # 检查Python版本和路径
    print(f"📊 当前Python版本: {sys.version}")
    print(f"📁 Python可执行文件路径: {sys.executable}")
    
    # 检查是否在conda环境中
    conda_env = os.environ.get('CONDA_DEFAULT_ENV', '未激活')
    print(f"🐍 Conda环境: {conda_env}")
    
    # 检查python命令
    python_which, _ = run_command("which python")
    python_version, _ = run_command("python --version")
    print(f"🔍 'python' 命令路径: {python_which}")
    print(f"🔍 'python' 命令版本: {python_version}")
    
    # 检查pip
    pip_which, _ = run_command("which pip")
    pip_version, _ = run_command("pip --version")
    print(f"📦 'pip' 命令路径: {pip_which}")
    print(f"📦 'pip' 命令版本: {pip_version}")
    
    # 验证关键包
    print("\n📋 关键包验证:")
    key_packages = ['requests', 'selenium', 'pandas', 'beautifulsoup4']
    
    for package in key_packages:
        try:
            __import__(package.replace('-', '_').replace('beautifulsoup4', 'bs4'))
            print(f"  ✅ {package}: 已安装")
        except ImportError:
            print(f"  ❌ {package}: 未安装")
    
    # 检查项目文件
    print("\n📁 项目文件检查:")
    project_files = ['amazon_crawler.py', 'run_crawler.py', 'setup_conda.py']
    
    for file in project_files:
        if os.path.exists(file):
            print(f"  ✅ {file}: 存在")
        else:
            print(f"  ❌ {file}: 不存在")
    
    # 总结
    print("\n" + "=" * 60)
    
    # 判断配置是否正确
    is_python3 = sys.version_info.major == 3
    is_conda_env = conda_env == 'amazon_crawler'
    is_correct_path = 'amazon_crawler' in sys.executable
    
    if is_python3 and is_conda_env and is_correct_path:
        print("🎉 恭喜！Python环境配置完全正确！")
        print("\n📋 您现在可以:")
        print("1. 直接使用 'python' 命令运行Python 3.9")
        print("2. 使用 'python amazon_crawler.py' 运行爬虫")
        print("3. 使用 'pyinfo' 查看环境信息")
        print("4. 在项目目录中自动激活正确的conda环境")
    else:
        print("⚠️  配置可能有问题，请检查:")
        if not is_python3:
            print("  - Python版本不是3.x")
        if not is_conda_env:
            print("  - 未在amazon_crawler环境中")
        if not is_correct_path:
            print("  - Python路径不指向conda环境")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
