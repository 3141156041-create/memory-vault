#!/bin/bash
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/src"
if ! command -v python3 >/dev/null 2>&1; then
  echo "[需要 Python] 未检测到 python3，请先到 https://www.python.org/downloads/ 安装 Python 3.10+"
  echo "或直接下载本项目 Releases 里的 memory-vault-macos，双击即可，无需 Python。"
  read -p "按回车关闭..."
  exit 1
fi
if [ $# -eq 0 ]; then
  python3 -m memory_vault --help
  echo ""
  echo "提示：在终端运行 ./start-mac.command [参数]，或把参数加在后面。"
else
  python3 -m memory_vault "$@"
fi
read -p "按回车关闭..."
