#!/usr/bin/env bash

set -Eeuo pipefail

if [[ "$(id -u)" -ne 0 ]]; then
    echo "错误：请通过 sudo 运行该脚本。" >&2
    exit 1
fi

ARCHIVE="${1:-}"
if [[ -z "${ARCHIVE}" || ! -f "${ARCHIVE}" ]]; then
    echo "错误：发布压缩包不存在：${ARCHIVE}" >&2
    exit 1
fi

for command_name in unzip nginx systemctl curl; do
    if ! command -v "${command_name}" >/dev/null 2>&1; then
        echo "错误：缺少命令 ${command_name}" >&2
        exit 1
    fi
done

RELEASES_ROOT="/var/www/od-releases"
RELEASE_ID="$(date -u +%Y%m%d-%H%M%S)-$$"
RELEASE_DIR="${RELEASES_ROOT}/${RELEASE_ID}"
INCOMING_DIR="$(mktemp -d "${RELEASES_ROOT}/.incoming.XXXXXX")"
NEXT_LINK="/var/www/.od-site-next"
CURRENT_LINK="/var/www/od-site"

cleanup() {
    rm -rf -- "${INCOMING_DIR}"
    rm -f -- "${NEXT_LINK}"
}
trap cleanup EXIT

echo "检查压缩包……"
unzip -tq "${ARCHIVE}" >/dev/null
unzip -oq "${ARCHIVE}" -d "${INCOMING_DIR}"

if [[ -f "${INCOMING_DIR}/public/index.html" ]]; then
    SOURCE_DIR="${INCOMING_DIR}/public"
elif [[ -f "${INCOMING_DIR}/index.html" ]]; then
    SOURCE_DIR="${INCOMING_DIR}"
else
    echo "错误：压缩包根目录中没有 index.html 或 public/index.html。" >&2
    exit 1
fi

for required_path in index.html levels units; do
    if [[ ! -e "${SOURCE_DIR}/${required_path}" ]]; then
        echo "错误：发布内容缺少 ${required_path}。" >&2
        exit 1
    fi
done

install -d -o www-data -g www-data -m 0755 "${RELEASE_DIR}"
cp -a "${SOURCE_DIR}/." "${RELEASE_DIR}/"
chown -R www-data:www-data "${RELEASE_DIR}"
find "${RELEASE_DIR}" -type d -exec chmod 0755 {} +
find "${RELEASE_DIR}" -type f -exec chmod 0644 {} +

nginx -t

PREVIOUS_RELEASE=""
if [[ -L "${CURRENT_LINK}" ]]; then
    PREVIOUS_RELEASE="$(readlink -f "${CURRENT_LINK}" || true)"
fi

ln -s "${RELEASE_DIR}" "${NEXT_LINK}"
mv -Tf "${NEXT_LINK}" "${CURRENT_LINK}"
systemctl reload nginx

HTTP_STATUS="$(curl --silent --output /dev/null --write-out '%{http_code}' http://127.0.0.1/ || true)"
if [[ "${HTTP_STATUS}" != "200" ]]; then
    echo "新版本本机检查失败，HTTP 状态码：${HTTP_STATUS}" >&2

    if [[ -n "${PREVIOUS_RELEASE}" && "${PREVIOUS_RELEASE}" == "${RELEASES_ROOT}/"* && -d "${PREVIOUS_RELEASE}" ]]; then
        ln -s "${PREVIOUS_RELEASE}" "${NEXT_LINK}"
        mv -Tf "${NEXT_LINK}" "${CURRENT_LINK}"
        systemctl reload nginx
        echo "已自动恢复上一版本：${PREVIOUS_RELEASE}" >&2
    fi
    exit 1
fi

rm -f -- "${ARCHIVE}"

echo
echo "发布成功。"
echo "新版本：${RELEASE_DIR}"
if [[ -n "${PREVIOUS_RELEASE}" ]]; then
    echo "上一版本：${PREVIOUS_RELEASE}"
fi
echo "本机检查：HTTP ${HTTP_STATUS}"
