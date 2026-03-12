#!/bin/bash
# 创蓝 253 MCP Server - Docker 构建脚本
# 使用场景：构建生产环境 Docker 镜像

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

echo_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

echo_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查 Docker 是否安装
check_docker() {
    if ! command -v docker &> /dev/null; then
        echo_error "Docker 未安装，请先安装 Docker"
        exit 1
    fi
    echo_info "Docker 版本：$(docker --version)"
}

# 检查 Docker Compose 是否安装
check_docker_compose() {
    if ! command -v docker compose &> /dev/null; then
        echo_warn "Docker Compose 未安装，部分功能不可用"
    fi
}

# 构建镜像
build_image() {
    local version=${1:-latest}
    local image_name="chuanglan-mcp:${version}"

    echo_info "开始构建镜像：$image_name"

    cd "$PROJECT_ROOT"

    docker build \
        --build-arg PYTHON_VERSION=3.10 \
        -t "$image_name" \
        -f "$SCRIPT_DIR/Dockerfile" \
        "$PROJECT_ROOT"

    echo_info "镜像构建成功：$image_name"
}

# 推送镜像到 registry
push_image() {
    local image_name=$1
    local registry=${2:-}

    if [ -z "$registry" ]; then
        echo_error "请指定镜像仓库地址"
        exit 1
    fi

    local full_name="${registry}/${image_name}"

    echo_info "推送镜像到：$full_name"
    docker tag "$image_name" "$full_name"
    docker push "$full_name"

    echo_info "镜像推送成功：$full_name"
}

# 清理旧镜像
cleanup() {
    echo_info "清理悬空镜像..."
    docker image prune -f
}

# 显示帮助
show_help() {
    cat << EOF
创蓝 253 MCP Server - Docker 构建脚本

用法：$0 <命令> [选项]

命令:
    build       构建 Docker 镜像
    push        推送 Docker 镜像
    cleanup     清理悬空镜像
    help        显示帮助信息

选项:
    -v, --version <版本>    镜像版本号 (默认：latest)
    -r, --registry <地址>   镜像仓库地址

示例:
    $0 build                      # 构建 latest 版本
    $0 build -v 1.0.0            # 构建 1.0.0 版本
    $0 push -r registry.example.com -v 1.0.0  # 推送镜像
    $0 cleanup                   # 清理镜像

EOF
}

# 主函数
main() {
    if [ $# -eq 0 ]; then
        show_help
        exit 0
    fi

    local command=$1
    shift

    case "$command" in
        build)
            check_docker
            check_docker_compose
            local version="latest"
            while [[ $# -gt 0 ]]; do
                case $1 in
                    -v|--version)
                        version="$2"
                        shift 2
                        ;;
                    *)
                        echo_error "未知选项：$1"
                        exit 1
                        ;;
                esac
            done
            build_image "$version"
            ;;
        push)
            check_docker
            local image_name=""
            local registry=""
            local version="latest"
            while [[ $# -gt 0 ]]; do
                case $1 in
                    -r|--registry)
                        registry="$2"
                        shift 2
                        ;;
                    -v|--version)
                        version="$2"
                        shift 2
                        ;;
                    *)
                        echo_error "未知选项：$1"
                        exit 1
                        ;;
                esac
            done
            if [ -z "$registry" ]; then
                echo_error "请指定镜像仓库地址 (-r)"
                exit 1
            fi
            image_name="chuanglan-mcp:${version}"
            push_image "$image_name" "$registry"
            ;;
        cleanup)
            cleanup
            ;;
        help|--help|-h)
            show_help
            ;;
        *)
            echo_error "未知命令：$command"
            show_help
            exit 1
            ;;
    esac
}

main "$@"
