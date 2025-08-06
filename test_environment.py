#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试conda环境和依赖包
"""

import sys
import importlib

def test_package(package_name, version=None):
    """测试包是否可以导入"""
    try:
        module = importlib.import_module(package_name)
        if version:
            actual_version = getattr(module, '__version__', 'unknown')
            print(f"✅ {package_name}: {actual_version}")
            if actual_version != version:
                print(f"   ⚠️  期望版本: {version}, 实际版本: {actual_version}")
        else:
            print(f"✅ {package_name}: 已安装")
        return True
    except ImportError as e:
        print(f"❌ {package_name}: 导入失败 - {e}")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("🐍 Conda环境测试")
    print("=" * 50)
    
    # 检查Python版本
    print(f"📊 Python版本: {sys.version}")
    print(f"📁 Python路径: {sys.executable}")
    
    # 测试核心包
    packages = [
        ("requests", "2.31.0"),
        ("bs4", None),  # beautifulsoup4
        ("selenium", "4.15.2"),
        ("pandas", "2.1.3"),
        ("lxml", "4.9.3"),
        ("fake_useragent", "1.4.0"),
        ("webdriver_manager", "4.0.1"),
        ("PIL", None),  # Pillow
        ("tqdm", "4.66.1"),
        ("dotenv", None),  # python-dotenv
    ]
    
    print("\n📦 测试依赖包:")
    success_count = 0
    for package, version in packages:
        if test_package(package, version):
            success_count += 1
    
    print(f"\n📊 测试结果: {success_count}/{len(packages)} 个包安装成功")
    
    if success_count == len(packages):
        print("🎉 所有依赖包安装成功！环境配置完成！")
        print("\n📋 下一步:")
        print("1. 运行爬虫: python amazon_crawler.py")
        print("2. 或运行: python run_crawler.py")
    else:
        print("⚠️  部分包安装失败，请检查安装过程")
    
    print("=" * 50)

if __name__ == "__main__":
    main()
