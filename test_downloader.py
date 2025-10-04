#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub仓库下载器测试脚本
用于验证下载器功能是否正常工作
"""

import os
import sys
from pathlib import Path
from github_repo_downloader import GitHubRepoDownloader


def test_basic_functionality():
    """测试基本功能"""
    print("🧪 测试基本功能...")
    
    try:
        # 测试创建下载器实例
        downloader = GitHubRepoDownloader("README.md", "test_repos")
        print("✅ 下载器实例创建成功")
        
        # 测试提取仓库信息
        repos = downloader.extract_github_repos()
        print(f"✅ 成功提取 {len(repos)} 个仓库信息")
        
        # 验证仓库信息结构
        if repos:
            repo = repos[0]
            required_keys = ['owner', 'repo', 'url', 'category', 'description', 'language']
            for key in required_keys:
                if key not in repo:
                    raise ValueError(f"仓库信息缺少必要字段: {key}")
            print("✅ 仓库信息结构验证通过")
        
        return True
        
    except Exception as e:
        print(f"❌ 基本功能测试失败: {str(e)}")
        return False


def test_repo_filtering():
    """测试仓库过滤功能"""
    print("🧪 测试仓库过滤功能...")
    
    try:
        downloader = GitHubRepoDownloader("README.md", "test_filtered")
        repos = downloader.extract_github_repos()
        
        # 测试按分类过滤
        blockchain_repos = [r for r in repos if 'blockchain' in r['category'].lower()]
        print(f"✅ 找到 {len(blockchain_repos)} 个区块链相关仓库")
        
        # 测试按语言过滤
        python_repos = [r for r in repos if r['language'].lower() == 'python']
        print(f"✅ 找到 {len(python_repos)} 个Python仓库")
        
        return True
        
    except Exception as e:
        print(f"❌ 过滤功能测试失败: {str(e)}")
        return False


def test_directory_creation():
    """测试目录创建功能"""
    print("🧪 测试目录创建功能...")
    
    try:
        downloader = GitHubRepoDownloader("README.md", "test_dirs")
        repos = downloader.extract_github_repos()
        
        # 测试创建分类目录
        downloader.create_category_directories(repos)
        
        # 验证目录是否创建
        if downloader.output_dir.exists():
            print("✅ 输出目录创建成功")
            
            # 检查是否有分类子目录
            subdirs = [d for d in downloader.output_dir.iterdir() if d.is_dir()]
            print(f"✅ 创建了 {len(subdirs)} 个分类目录")
        else:
            raise Exception("输出目录未创建")
        
        return True
        
    except Exception as e:
        print(f"❌ 目录创建测试失败: {str(e)}")
        return False


def test_report_generation():
    """测试报告生成功能"""
    print("🧪 测试报告生成功能...")
    
    try:
        downloader = GitHubRepoDownloader("README.md", "test_report")
        repos = downloader.extract_github_repos()
        
        # 创建必要的目录
        downloader.create_category_directories(repos)
        
        # 生成报告
        downloader.generate_report()
        
        # 验证报告文件
        report_path = downloader.output_dir / 'download_report.json'
        if report_path.exists():
            print("✅ 报告文件生成成功")
            
            # 验证报告内容
            import json
            with open(report_path, 'r', encoding='utf-8') as f:
                report = json.load(f)
            
            required_fields = ['total_repositories', 'categories', 'languages', 'repositories']
            for field in required_fields:
                if field not in report:
                    raise ValueError(f"报告缺少必要字段: {field}")
            
            print(f"✅ 报告包含 {report['total_repositories']} 个仓库信息")
        else:
            raise Exception("报告文件未生成")
        
        return True
        
    except Exception as e:
        print(f"❌ 报告生成测试失败: {str(e)}")
        return False


def cleanup_test_files():
    """清理测试文件"""
    print("🧹 清理测试文件...")
    
    test_dirs = ["test_repos", "test_filtered", "test_dirs", "test_report"]
    
    for test_dir in test_dirs:
        if Path(test_dir).exists():
            import shutil
            shutil.rmtree(test_dir)
            print(f"✅ 清理目录: {test_dir}")


def main():
    """运行所有测试"""
    print("GitHub仓库下载器功能测试")
    print("=" * 40)
    print()
    
    # 检查README.md是否存在
    if not Path("README.md").exists():
        print("❌ 错误: 未找到README.md文件")
        print("请确保在正确的目录中运行此测试脚本")
        sys.exit(1)
    
    tests = [
        ("基本功能", test_basic_functionality),
        ("仓库过滤", test_repo_filtering),
        ("目录创建", test_directory_creation),
        ("报告生成", test_report_generation),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name}测试 ---")
        if test_func():
            passed += 1
            print(f"✅ {test_name}测试通过")
        else:
            print(f"❌ {test_name}测试失败")
    
    print(f"\n测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！下载器功能正常")
    else:
        print("⚠️  部分测试失败，请检查相关功能")
    
    # 询问是否清理测试文件
    try:
        cleanup = input("\n是否清理测试文件？(y/N): ").lower().strip()
        if cleanup in ['y', 'yes']:
            cleanup_test_files()
        else:
            print("测试文件保留，可手动清理")
    except KeyboardInterrupt:
        print("\n测试完成")


if __name__ == '__main__':
    main()
