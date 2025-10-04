#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub仓库自动下载器
基于README.md文档自动下载其中提到的GitHub仓库
"""

import re
import os
import sys
import json
import subprocess
import argparse
from pathlib import Path
from typing import List, Dict, Tuple
from urllib.parse import urlparse
import time


class GitHubRepoDownloader:
    def __init__(self, readme_path: str = "README.md", output_dir: str = "repositories"):
        """
        初始化下载器
        
        Args:
            readme_path: README.md文件路径
            output_dir: 下载目录
        """
        self.readme_path = Path(readme_path)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # GitHub仓库链接正则表达式
        self.github_pattern = re.compile(
            r'https://github\.com/([^/]+)/([^/\)\s]+)',
            re.IGNORECASE
        )
        
        # 分类模式
        self.category_pattern = re.compile(r'^#### Build your own `([^`]+)`', re.MULTILINE)
        
    def extract_github_repos(self) -> List[Dict[str, str]]:
        """
        从README.md中提取GitHub仓库信息
        
        Returns:
            包含仓库信息的字典列表
        """
        if not self.readme_path.exists():
            raise FileNotFoundError(f"README.md文件不存在: {self.readme_path}")
            
        with open(self.readme_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        repos = []
        current_category = "未分类"
        
        # 按行处理，保持分类信息
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            # 检查是否是分类标题
            category_match = self.category_pattern.match(line)
            if category_match:
                current_category = category_match.group(1)
                continue
            
            # 查找GitHub链接
            github_matches = self.github_pattern.findall(line)
            for owner, repo_name in github_matches:
                # 清理仓库名（移除可能的查询参数和锚点）
                repo_name = repo_name.split('?')[0].split('#')[0]
                
                repo_info = {
                    'owner': owner,
                    'repo': repo_name,
                    'url': f'https://github.com/{owner}/{repo_name}',
                    'category': current_category,
                    'description': self._extract_description(line),
                    'language': self._extract_language(line)
                }
                
                # 避免重复添加
                if not any(r['url'] == repo_info['url'] for r in repos):
                    repos.append(repo_info)
        
        return repos
    
    def _extract_description(self, line: str) -> str:
        """从链接行中提取描述信息"""
        # 尝试提取链接文本
        desc_match = re.search(r'\[([^\]]+)\]', line)
        if desc_match:
            return desc_match.group(1)
        return ""
    
    def _extract_language(self, line: str) -> str:
        """从链接行中提取编程语言"""
        lang_match = re.search(r'\*\*([^*]+)\*\*:', line)
        if lang_match:
            return lang_match.group(1)
        return "未知"
    
    def create_category_directories(self, repos: List[Dict[str, str]]) -> None:
        """创建分类目录"""
        categories = set(repo['category'] for repo in repos)
        
        for category in categories:
            category_dir = self.output_dir / self._sanitize_filename(category)
            category_dir.mkdir(exist_ok=True)
            print(f"✓ 创建分类目录: {category_dir}")
    
    def _sanitize_filename(self, filename: str) -> str:
        """清理文件名，移除非法字符"""
        # 移除或替换非法字符
        illegal_chars = '<>:"/\\|?*'
        for char in illegal_chars:
            filename = filename.replace(char, '_')
        return filename.strip()
    
    def clone_repository(self, repo_info: Dict[str, str], force_clone: bool = False) -> bool:
        """
        克隆单个仓库
        
        Args:
            repo_info: 仓库信息字典
            force_clone: 是否强制重新克隆
            
        Returns:
            是否克隆成功
        """
        category_dir = self.output_dir / self._sanitize_filename(repo_info['category'])
        repo_dir = category_dir / repo_info['repo']
        
        # 如果目录已存在且不是强制克隆，跳过
        if repo_dir.exists() and not force_clone:
            print(f"⏭️  跳过已存在的仓库: {repo_info['repo']}")
            return True
        
        # 如果目录存在且是强制克隆，删除旧目录
        if repo_dir.exists() and force_clone:
            import shutil
            shutil.rmtree(repo_dir)
            print(f"🗑️  删除旧目录: {repo_dir}")
        
        print(f"📥 正在克隆: {repo_info['owner']}/{repo_info['repo']}")
        
        try:
            # 使用git clone命令
            cmd = ['git', 'clone', repo_info['url'], str(repo_dir)]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                print(f"✅ 成功克隆: {repo_info['repo']}")
                return True
            else:
                print(f"❌ 克隆失败: {repo_info['repo']}")
                print(f"错误信息: {result.stderr}")
                return False
                
        except subprocess.TimeoutExpired:
            print(f"⏰ 克隆超时: {repo_info['repo']}")
            return False
        except Exception as e:
            print(f"❌ 克隆异常: {repo_info['repo']} - {str(e)}")
            return False
    
    def download_all_repos(self, force_clone: bool = False, max_repos: int = None) -> None:
        """
        下载所有仓库
        
        Args:
            force_clone: 是否强制重新克隆
            max_repos: 最大下载数量（用于测试）
        """
        print("🔍 正在解析README.md文档...")
        repos = self.extract_github_repos()
        
        print(f"📊 找到 {len(repos)} 个GitHub仓库")
        
        # 创建分类目录
        self.create_category_directories(repos)
        
        # 限制下载数量（如果指定）
        if max_repos:
            repos = repos[:max_repos]
            print(f"🔢 限制下载数量为: {max_repos}")
        
        # 统计信息
        success_count = 0
        failed_count = 0
        
        # 下载仓库
        for i, repo_info in enumerate(repos, 1):
            print(f"\n[{i}/{len(repos)}] 处理仓库: {repo_info['repo']}")
            print(f"   分类: {repo_info['category']}")
            print(f"   语言: {repo_info['language']}")
            
            if self.clone_repository(repo_info, force_clone):
                success_count += 1
            else:
                failed_count += 1
            
            # 添加延迟避免过于频繁的请求
            time.sleep(1)
        
        # 输出统计结果
        print(f"\n📈 下载完成!")
        print(f"✅ 成功: {success_count} 个")
        print(f"❌ 失败: {failed_count} 个")
        print(f"📁 下载目录: {self.output_dir.absolute()}")
    
    def generate_report(self) -> None:
        """生成下载报告"""
        repos = self.extract_github_repos()
        
        # 按分类统计
        category_stats = {}
        language_stats = {}
        
        for repo in repos:
            category = repo['category']
            language = repo['language']
            
            category_stats[category] = category_stats.get(category, 0) + 1
            language_stats[language] = language_stats.get(language, 0) + 1
        
        # 生成报告
        report = {
            'total_repositories': len(repos),
            'categories': category_stats,
            'languages': language_stats,
            'repositories': repos
        }
        
        # 保存JSON报告
        report_path = self.output_dir / 'download_report.json'
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        print(f"📊 报告已生成: {report_path}")
        
        # 打印统计信息
        print(f"\n📈 统计信息:")
        print(f"总仓库数: {len(repos)}")
        print(f"\n📂 分类统计:")
        for category, count in sorted(category_stats.items()):
            print(f"  {category}: {count} 个")
        
        print(f"\n💻 语言统计:")
        for language, count in sorted(language_stats.items()):
            print(f"  {language}: {count} 个")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='GitHub仓库自动下载器')
    parser.add_argument('--readme', default='README.md', help='README.md文件路径')
    parser.add_argument('--output', default='repositories', help='下载目录')
    parser.add_argument('--force', action='store_true', help='强制重新克隆已存在的仓库')
    parser.add_argument('--max-repos', type=int, help='最大下载数量（用于测试）')
    parser.add_argument('--report-only', action='store_true', help='仅生成报告，不下载')
    
    args = parser.parse_args()
    
    try:
        downloader = GitHubRepoDownloader(args.readme, args.output)
        
        if args.report_only:
            downloader.generate_report()
        else:
            downloader.download_all_repos(args.force, args.max_repos)
            downloader.generate_report()
            
    except Exception as e:
        print(f"❌ 错误: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()

