#!/bin/bash

# GitHub仓库自动下载器 - Linux/Mac版本
# GitHub Repository Auto Downloader - Linux/Mac Version

set -e  # 遇到错误时退出

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印带颜色的消息
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查依赖
check_dependencies() {
    print_info "检查依赖..."
    
    # 检查Python
    if ! command -v python3 &> /dev/null; then
        if ! command -v python &> /dev/null; then
            print_error "未找到Python，请先安装Python 3.6+"
            exit 1
        else
            PYTHON_CMD="python"
        fi
    else
        PYTHON_CMD="python3"
    fi
    
    # 检查Git
    if ! command -v git &> /dev/null; then
        print_error "未找到Git，请先安装Git"
        exit 1
    fi
    
    # 检查README.md
    if [ ! -f "README.md" ]; then
        print_error "未找到README.md文件"
        exit 1
    fi
    
    print_success "依赖检查完成"
}

# 显示帮助信息
show_help() {
    echo "GitHub仓库自动下载器"
    echo "===================="
    echo ""
    echo "用法: $0 [选项]"
    echo ""
    echo "选项:"
    echo "  -h, --help          显示此帮助信息"
    echo "  -f, --force         强制重新下载已存在的仓库"
    echo "  -n, --max-repos N   限制下载数量为N个"
    echo "  -r, --report-only   仅生成报告，不下载"
    echo "  -o, --output DIR    指定输出目录 (默认: repositories)"
    echo "  --readme FILE       指定README文件路径 (默认: README.md)"
    echo ""
    echo "示例:"
    echo "  $0                  # 下载所有仓库"
    echo "  $0 -n 10            # 仅下载前10个仓库"
    echo "  $0 -f               # 强制重新下载"
    echo "  $0 -r               # 仅生成报告"
    echo "  $0 -o my_repos      # 下载到my_repos目录"
}

# 主函数
main() {
    # 默认参数
    FORCE=false
    MAX_REPOS=""
    REPORT_ONLY=false
    OUTPUT_DIR="repositories"
    README_FILE="README.md"
    
    # 解析命令行参数
    while [[ $# -gt 0 ]]; do
        case $1 in
            -h|--help)
                show_help
                exit 0
                ;;
            -f|--force)
                FORCE=true
                shift
                ;;
            -n|--max-repos)
                MAX_REPOS="$2"
                shift 2
                ;;
            -r|--report-only)
                REPORT_ONLY=true
                shift
                ;;
            -o|--output)
                OUTPUT_DIR="$2"
                shift 2
                ;;
            --readme)
                README_FILE="$2"
                shift 2
                ;;
            *)
                print_error "未知参数: $1"
                show_help
                exit 1
                ;;
        esac
    done
    
    # 检查依赖
    check_dependencies
    
    # 构建Python命令
    PYTHON_CMD="python3"
    if ! command -v python3 &> /dev/null; then
        PYTHON_CMD="python"
    fi
    
    # 构建参数
    PYTHON_ARGS="--readme $README_FILE --output $OUTPUT_DIR"
    
    if [ "$FORCE" = true ]; then
        PYTHON_ARGS="$PYTHON_ARGS --force"
    fi
    
    if [ -n "$MAX_REPOS" ]; then
        PYTHON_ARGS="$PYTHON_ARGS --max-repos $MAX_REPOS"
    fi
    
    if [ "$REPORT_ONLY" = true ]; then
        PYTHON_ARGS="$PYTHON_ARGS --report-only"
    fi
    
    print_info "开始执行下载任务..."
    print_info "Python命令: $PYTHON_CMD"
    print_info "参数: $PYTHON_ARGS"
    echo ""
    
    # 执行Python脚本
    $PYTHON_CMD github_repo_downloader.py $PYTHON_ARGS
    
    if [ $? -eq 0 ]; then
        print_success "任务完成！"
        
        if [ "$REPORT_ONLY" = false ]; then
            print_info "下载目录: $(realpath $OUTPUT_DIR)"
            
            # 显示目录大小
            if [ -d "$OUTPUT_DIR" ]; then
                SIZE=$(du -sh "$OUTPUT_DIR" 2>/dev/null | cut -f1 || echo "未知")
                print_info "目录大小: $SIZE"
            fi
        fi
    else
        print_error "任务执行失败！"
        exit 1
    fi
}

# 捕获中断信号
trap 'print_warning "用户中断操作"; exit 1' INT TERM

# 运行主函数
main "$@"
