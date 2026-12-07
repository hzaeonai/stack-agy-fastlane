#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
PLUGIN_SRC="${REPO_DIR}/plugin"
TARGET_DIR="${HOME}/.gemini/config/plugins"
TARGET_LINK="${TARGET_DIR}/stack-agy-fastlane"

mkdir -p "${TARGET_DIR}"

if [ -L "${TARGET_LINK}" ]; then
  rm "${TARGET_LINK}"
elif [ -e "${TARGET_LINK}" ]; then
  echo "目标已存在且非软链接，请先手动处理：${TARGET_LINK}" >&2
  exit 1
fi

ln -s "${PLUGIN_SRC}" "${TARGET_LINK}"
echo "已挂载插件软链接：${TARGET_LINK} -> ${PLUGIN_SRC}"
python3 "${REPO_DIR}/scripts/check_budget.py"
echo "提示：纯规则插件自动热加载，将在下一回合对话生效；可在自定义（Customizations）页面随时启停。"
