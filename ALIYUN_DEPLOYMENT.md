# 阿里云 Ubuntu 一键部署指南

本项目是纯静态网站，只发布 `public/`。不需要安装 PHP、MySQL、Node.js、Docker 或宝塔。

## 一、先在阿里云控制台确认

1. 找到服务器的**公网 IPv4**。终端中显示的 `172.24.x.x` 是内网地址，不能用于本地部署。
2. 在轻量应用服务器防火墙或 ECS 安全组中放行：
   - TCP `22`：SSH 和自动上传。
   - TCP `80`：当前无域名时使用公网 IP 访问。
   - TCP `443`：域名备案并配置 HTTPS 后使用，现在可以暂不开放。
3. 确保本地知道 `admin` 用户的登录密码，或者已经配置 SSH 密钥。

## 二、首次初始化并上线

在本地 Windows PowerShell 中执行：

```powershell
cd D:\OD\OD\OD
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
.\deploy.ps1 -Setup -ServerIp "你的公网IP"
```

首次运行会：

1. 保存公网 IP 和 SSH 用户到本地 `.deploy.local.json`。
2. 安装 Nginx、`unzip` 和课程账号工具。
3. 提示创建课程访问账号 `od_member` 的密码。
4. 校验全部 Unit 页面与资源。
5. 打包并上传 `public/`。
6. 以原子切换方式发布，并检查首页是否返回 HTTP 200。

课程访问密码与服务器密码是两套不同密码。不要把服务器 `admin`/`root` 密码发给学生。

部署完成后访问：

```text
http://你的公网IP/
```

验收：

- `/units/od3/unit-01/` 应直接打开。
- `/units/od3/unit-04/` 应弹出课程账号密码窗口。
- 使用 `od_member` 和刚才设置的课程密码后，Unit 4 应正常打开。

## 三、以后更新网站

完成本地网页修改后，只需在项目根目录执行：

```powershell
.\deploy.ps1
```

脚本会自动校验、打包、上传和发布。每次发布保存在服务器：

```text
/var/www/od-releases/
```

旧版本不会立即删除，方便故障时恢复。网站当前版本由下面的软链接指向：

```text
/var/www/od-site
```

网站当前约 46MB，压缩后更小，因此整站自动上传足够简单可靠。它还能正确删除新版中已经废弃的旧文件，避免手工覆盖留下残余文件。

脚本使用 Windows 自带的 `tar.exe` 生成 ZIP，确保压缩包内部使用 Linux 可识别的正斜杠路径。

## 四、增加或修改课程账号

进入阿里云网页终端后执行：

```bash
sudo htpasswd /etc/nginx/.od_course_htpasswd od_student_002
```

修改已有账号密码也使用同一条命令。更新密码文件后不需要重启 Nginx。

## 五、常用排查

```bash
sudo nginx -t
sudo systemctl status nginx --no-pager
curl -I http://127.0.0.1/
sudo tail -n 100 /var/log/nginx/error.log
```

如果本地部署脚本提示无法连接：

1. 确认使用的是公网 IP，不是 `172.24.x.x` 内网 IP。
2. 确认阿里云防火墙/安全组已开放 TCP 22。
3. 确认 SSH 用户是 `admin`；如实际为 `root`，首次运行改为：

```powershell
.\deploy.ps1 -Setup -ServerIp "你的公网IP" -SshUser root
```

## 六、域名审核通过以后

完成域名实名认证和 ICP 备案后，再进行：

1. 域名 A 记录指向服务器公网 IP。
2. 将 Nginx `server_name` 改为正式域名。
3. 安装 HTTPS 证书并开放 TCP 443。
4. 开启 HTTP 到 HTTPS 跳转。

域名未完成备案前，先使用公网 IP 完成服务器部署和功能测试即可。
