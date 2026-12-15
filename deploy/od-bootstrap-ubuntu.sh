#!/usr/bin/env bash

set -Eeuo pipefail

if [[ "$(id -u)" -ne 0 ]]; then
    echo "错误：请通过 sudo 运行该脚本。" >&2
    exit 1
fi

DEPLOY_SCRIPT_SOURCE="${1:-}"
if [[ -z "${DEPLOY_SCRIPT_SOURCE}" || ! -f "${DEPLOY_SCRIPT_SOURCE}" ]]; then
    echo "错误：没有找到服务器发布脚本。" >&2
    exit 1
fi

echo "安装 Nginx、解压工具和课程账号工具……"
apt-get update
DEBIAN_FRONTEND=noninteractive apt-get install -y nginx unzip apache2-utils curl

install -m 0755 "${DEPLOY_SCRIPT_SOURCE}" /usr/local/sbin/od-deploy-site
install -d -o www-data -g www-data -m 0755 /var/www/od-releases

if [[ ! -f /etc/nginx/.od_course_htpasswd ]]; then
    echo
    echo "创建课程访问账号 od_member。"
    echo "接下来输入的是学生访问 Unit 4-18 的密码，不是服务器 root 密码。"
    htpasswd -c /etc/nginx/.od_course_htpasswd od_member
fi
chown root:www-data /etc/nginx/.od_course_htpasswd
chmod 0640 /etc/nginx/.od_course_htpasswd

cat > /etc/nginx/sites-available/od-site <<'NGINX'
server {
    listen 80 default_server;
    listen [::]:80 default_server;

    server_name _;
    root /var/www/od-site;
    index index.html;
    charset utf-8;
    autoindex off;

    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    # 每个 Level 的 Unit 1-3 免费；Unit 4-18 需要课程账号。
    # 这一层会同时保护 HTML、图片以及用户直接输入的 URL。
    location ~ ^/units/od[1-4]/unit-(0[4-9]|1[0-8])(?:/|$) {
        auth_basic "OD Member Course";
        auth_basic_user_file /etc/nginx/.od_course_htpasswd;
        try_files $uri $uri/ =404;
    }

    location / {
        try_files $uri $uri/ =404;
    }

    location ~ /\. {
        deny all;
    }
}
NGINX

rm -f /etc/nginx/sites-enabled/default
ln -sfn /etc/nginx/sites-available/od-site /etc/nginx/sites-enabled/od-site

nginx -t
systemctl enable --now nginx

if command -v ufw >/dev/null 2>&1 && ufw status | grep -q '^Status: active'; then
    ufw allow 80/tcp
    ufw allow 443/tcp
fi

echo
echo "服务器初始化完成。"
echo "请同时在阿里云控制台防火墙/安全组中放行 TCP 80；有域名和 HTTPS 后再放行 TCP 443。"
