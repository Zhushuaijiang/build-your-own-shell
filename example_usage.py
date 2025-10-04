#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub仓库下载器使用示例
演示如何使用GitHubRepoDownloader类的各种功能
"""

from github_repo_downloader import GitHubRepoDownloader
import json


def example_basic_usage():
    """基本使用示例"""
    print("=== 基本使用示例 ===")
    
    # 创建下载器实例
    downloader = GitHubRepoDownloader("README.md", "example_repos")
    
    # 提取仓库信息
    repos = downloader.extract_github_repos()
    print(f"找到 {len(repos)} 个仓库")
    
    # 显示前5个仓库的信息
    for i, repo in enumerate(repos[:5]):
        print(f"{i+1}. {repo['owner']}/{repo['repo']}")
        print(f"   分类: {repo['category']}")
        print(f"   语言: {repo['language']}")
        print(f"   描述: {repo['description']}")
        print()


def example_filter_by_category():
    """按分类过滤示例"""
    print("=== 按分类过滤示例 ===")
    
    downloader = GitHubRepoDownloader("README.md", "filtered_repos")
    repos = downloader.extract_github_repos()
    
    # 过滤特定分类
    blockchain_repos = [repo for repo in repos if "blockchain" in repo['category'].lower()]
    print(f"区块链相关仓库 ({len(blockchain_repos)} 个):")
    for repo in blockchain_repos:
        print(f"  - {repo['owner']}/{repo['repo']} ({repo['language']})")


def example_filter_by_language():
    """按编程语言过滤示例"""
    print("=== 按编程语言过滤示例 ===")
    
    downloader = GitHubRepoDownloader("README.md", "python_repos")
    repos = downloader.extract_github_repos()
    
    # 过滤Python项目
    python_repos = [repo for repo in repos if repo['language'].lower() == 'python']
    print(f"Python项目 ({len(python_repos)} 个):")
    for repo in python_repos:
        print(f"  - {repo['owner']}/{repo['repo']} ({repo['category']})")


def example_generate_statistics():
    """生成统计信息示例"""
    print("=== 生成统计信息示例 ===")
    
    downloader = GitHubRepoDownloader("README.md", "stats_repos")
    repos = downloader.extract_github_repos()
    
    # 按分类统计
    category_stats = {}
    language_stats = {}
    
    for repo in repos:
        category = repo['category']
        language = repo['language']
        
        category_stats[category] = category_stats.get(category, 0) + 1
        language_stats[language] = language_stats.get(language, 0) + 1
    
    print("分类统计:")
    for category, count in sorted(category_stats.items()):
        print(f"  {category}: {count} 个")
    
    print("\n语言统计:")
    for language, count in sorted(language_stats.items(), key=lambda x: x[1], reverse=True):
        print(f"  {language}: {count} 个")


def example_selective_download():
    """选择性下载示例"""
    print("=== 选择性下载示例 ===")
    
    downloader = GitHubRepoDownloader("README.md", "selective_repos")
    repos = downloader.extract_github_repos()
    
    # 只下载JavaScript项目
    js_repos = [repo for repo in repos if repo['language'].lower() == 'javascript']
    
    print(f"准备下载 {len(js_repos)} 个JavaScript项目...")
    
    # 创建分类目录
    downloader.create_category_directories(js_repos)
    
    # 下载前3个JavaScript项目作为示例
    for repo in js_repos[:3]:
        print(f"下载: {repo['repo']}")
        success = downloader.clone_repository(repo)
        if success:
            print(f"  ✅ 成功")
        else:
            print(f"  ❌ 失败")


def example_custom_processing():
    """自定义处理示例"""
    print("=== 自定义处理示例 ===")
    
    downloader = GitHubRepoDownloader("README.md", "custom_repos")
    repos = downloader.extract_github_repos()
    
    # 创建自定义的仓库信息摘要
    summary = []
    for repo in repos:
        summary.append({
            'name': repo['repo'],
            'full_url': repo['url'],
            'category': repo['category'],
            'language': repo['language'],
            'description': repo['description'][:100] + "..." if len(repo['description']) > 100 else repo['description']
        })
    
    # 保存摘要到文件
    with open('repo_summary.json', 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    
    print("仓库摘要已保存到 repo_summary.json")
    print(f"包含 {len(summary)} 个仓库的信息")


def main():
    """运行所有示例"""
    print("GitHub仓库下载器使用示例")
    print("=" * 40)
    print()
    
    try:
        example_basic_usage()
        print()
        
        example_filter_by_category()
        print()
        
        example_filter_by_language()
        print()
        
        example_generate_statistics()
        print()
        
        example_selective_download()
        print()
        
        example_custom_processing()
        print()
        
        print("所有示例执行完成！")
        
    except Exception as e:
        print(f"执行示例时出错: {str(e)}")


if __name__ == '__main__':
    main()
