# GitHub仓库自动下载器使用说明

## 功能介绍

这个工具可以自动解析 `README.md` 文档中的GitHub仓库链接，并按分类下载所有提到的仓库到本地。

## 主要特性

- 🔍 **自动解析**: 自动从README.md中提取GitHub仓库链接
- 📂 **分类组织**: 按项目分类自动创建目录结构
- 🌐 **多语言支持**: 识别并统计不同编程语言的仓库
- 📊 **详细报告**: 生成包含统计信息的JSON报告
- ⚡ **批量下载**: 支持批量下载所有仓库
- 🔄 **增量更新**: 支持跳过已存在的仓库或强制重新下载
- 🛡️ **错误处理**: 完善的错误处理和超时机制

## 环境要求

- Python 3.6+
- Git（用于克隆仓库）
- 网络连接

## 安装

1. 确保已安装Python和Git
2. 克隆或下载此项目
3. 无需安装额外依赖（使用Python标准库）

## 使用方法

### 基本用法

```bash
# 下载所有仓库到默认目录
python github_repo_downloader.py

# 指定README文件路径和输出目录
python github_repo_downloader.py --readme README.md --output my_repos
```

### 高级用法

```bash
# 强制重新下载已存在的仓库
python github_repo_downloader.py --force

# 限制下载数量（用于测试）
python github_repo_downloader.py --max-repos 10

# 仅生成报告，不下载仓库
python github_repo_downloader.py --report-only

# 组合使用多个参数
python github_repo_downloader.py --readme README.md --output repos --force --max-repos 20
```

### 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--readme` | README.md文件路径 | `README.md` |
| `--output` | 下载目录 | `repositories` |
| `--force` | 强制重新克隆已存在的仓库 | `False` |
| `--max-repos` | 最大下载数量 | `无限制` |
| `--report-only` | 仅生成报告，不下载 | `False` |

## 输出结构

下载完成后，目录结构如下：

```
repositories/
├── 3D_Renderer/
│   ├── tinyrenderer/
│   └── ...
├── Blockchain___Cryptocurrency/
│   ├── naivecoin/
│   ├── blockchain-in-js/
│   └── ...
├── Database/
│   ├── db_tutorial/
│   └── ...
└── download_report.json
```

## 报告文件

程序会生成 `download_report.json` 文件，包含以下信息：

- 总仓库数量
- 按分类统计
- 按编程语言统计
- 详细的仓库信息列表

## 使用示例

### 示例1：完整下载

```bash
python github_repo_downloader.py
```

输出：
```
🔍 正在解析README.md文档...
📊 找到 39 个GitHub仓库
✓ 创建分类目录: repositories/3D_Renderer
✓ 创建分类目录: repositories/Blockchain___Cryptocurrency
...

[1/39] 处理仓库: tinyrenderer
   分类: 3D Renderer
   语言: C++
📥 正在克隆: ssloy/tinyrenderer
✅ 成功克隆: tinyrenderer
```

### 示例2：测试模式（仅下载前5个）

```bash
python github_repo_downloader.py --max-repos 5
```

### 示例3：生成统计报告

```bash
python github_repo_downloader.py --report-only
```

输出：
```
📊 报告已生成: repositories/download_report.json

📈 统计信息:
总仓库数: 39

📂 分类统计:
  3D Renderer: 1 个
  Blockchain / Cryptocurrency: 4 个
  Database: 2 个
  ...

💻 语言统计:
  C++: 5 个
  JavaScript: 8 个
  Python: 6 个
  ...
```

## 注意事项

1. **网络连接**: 需要稳定的网络连接来克隆仓库
2. **磁盘空间**: 确保有足够的磁盘空间存储所有仓库
3. **Git配置**: 确保Git已正确配置
4. **权限问题**: 某些仓库可能需要特定的访问权限
5. **下载时间**: 大量仓库的下载可能需要较长时间

## 故障排除

### 常见问题

1. **Git未安装**
   ```
   错误: 'git' is not recognized as an internal or external command
   解决: 安装Git并确保添加到PATH
   ```

2. **网络超时**
   ```
   错误: 克隆超时
   解决: 检查网络连接，或使用 --max-repos 限制数量
   ```

3. **权限被拒绝**
   ```
   错误: Permission denied
   解决: 检查目标目录的写入权限
   ```

### 调试模式

如需查看详细错误信息，可以修改脚本添加更详细的日志输出。

## 自定义扩展

脚本采用模块化设计，可以轻松扩展：

- 添加新的仓库源支持
- 自定义下载逻辑
- 添加进度条显示
- 集成到CI/CD流程

## 许可证

本项目遵循MIT许可证。

