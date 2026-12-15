[CmdletBinding()]
param(
    [string]$ServerIp,
    [string]$SshUser = "admin",
    [switch]$Setup,
    [switch]$SkipValidation
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$ConfigPath = Join-Path $ProjectRoot ".deploy.local.json"
$PublicPath = Join-Path $ProjectRoot "public"
$CachePath = Join-Path $ProjectRoot ".deploy-cache"
$BootstrapPath = Join-Path $ProjectRoot "deploy\od-bootstrap-ubuntu.sh"
$ReleaseScriptPath = Join-Path $ProjectRoot "deploy\od-deploy-release.sh"

function Resolve-NativeTool {
    param([Parameter(Mandatory = $true)][string]$Name)

    $command = Get-Command $Name -ErrorAction SilentlyContinue
    if ($command) {
        return $command.Source
    }

    $windowsSystemTool = "C:\Windows\System32\$Name.exe"
    if (Test-Path -LiteralPath $windowsSystemTool) {
        return $windowsSystemTool
    }

    $windowsOpenSsh = "C:\Windows\System32\OpenSSH\$Name.exe"
    if (Test-Path -LiteralPath $windowsOpenSsh) {
        return $windowsOpenSsh
    }

    throw "未找到 $Name。请在 Windows 可选功能中安装 OpenSSH 客户端。"
}

function Invoke-Native {
    param(
        [Parameter(Mandatory = $true)][string]$FilePath,
        [Parameter(Mandatory = $true)][string[]]$Arguments
    )

    & $FilePath @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$FilePath 执行失败，退出码：$LASTEXITCODE"
    }
}

if (Test-Path -LiteralPath $ConfigPath) {
    $savedConfig = Get-Content -Raw -Encoding UTF8 $ConfigPath | ConvertFrom-Json
    if (-not $ServerIp -and $savedConfig.ServerIp) {
        $ServerIp = [string]$savedConfig.ServerIp
    }
    if (-not $PSBoundParameters.ContainsKey("SshUser") -and $savedConfig.SshUser) {
        $SshUser = [string]$savedConfig.SshUser
    }
}

if (-not $ServerIp) {
    throw "首次运行请提供公网 IP，例如：.\deploy.ps1 -Setup -ServerIp '8.8.8.8'"
}

if ($ServerIp -notmatch '^[A-Za-z0-9.-]+$') {
    throw "服务器地址格式无效：$ServerIp"
}

if (
    $ServerIp -match '^10\.' -or
    $ServerIp -match '^127\.' -or
    $ServerIp -match '^169\.254\.' -or
    $ServerIp -match '^192\.168\.' -or
    $ServerIp -match '^172\.(1[6-9]|2[0-9]|3[01])\.'
) {
    throw "检测到内网 IP：$ServerIp。请填写阿里云实例详情中的公网 IPv4。"
}

if ($SshUser -notmatch '^[a-z_][a-z0-9_-]*$') {
    throw "SSH 用户名格式无效：$SshUser"
}

if (-not (Test-Path -LiteralPath (Join-Path $PublicPath "index.html"))) {
    throw "没有找到 public\index.html，请从项目根目录运行脚本。"
}

$localConfig = [ordered]@{
    ServerIp = $ServerIp
    SshUser  = $SshUser
}
$localConfig | ConvertTo-Json | Set-Content -Encoding UTF8 $ConfigPath

$ssh = Resolve-NativeTool -Name "ssh"
$scp = Resolve-NativeTool -Name "scp"
$tar = Resolve-NativeTool -Name "tar"
$target = "${SshUser}@${ServerIp}"

Write-Host ""
Write-Host "OD 网站自动发布" -ForegroundColor Cyan
Write-Host "服务器：$target"

if ($Setup) {
    if (-not (Test-Path -LiteralPath $BootstrapPath) -or -not (Test-Path -LiteralPath $ReleaseScriptPath)) {
        throw "缺少 deploy 目录中的服务器安装脚本。"
    }

    Write-Host ""
    Write-Host "[1/4] 初始化 Ubuntu 服务器" -ForegroundColor Yellow
    Invoke-Native -FilePath $scp -Arguments @(
        $BootstrapPath,
        $ReleaseScriptPath,
        "${target}:/tmp/"
    )
    Invoke-Native -FilePath $ssh -Arguments @(
        "-t",
        $target,
        "sudo bash /tmp/od-bootstrap-ubuntu.sh /tmp/od-deploy-release.sh"
    )
} else {
    Write-Host ""
    Write-Host "[1/4] 跳过服务器初始化（如需首次初始化，请加 -Setup）" -ForegroundColor DarkGray
}

if (-not $SkipValidation) {
    Write-Host "[2/4] 校验 Unit 页面和资源" -ForegroundColor Yellow
    Push-Location $ProjectRoot
    try {
        Invoke-Native -FilePath "python" -Arguments @("tools\validate_units.py")
    } finally {
        Pop-Location
    }
} else {
    Write-Host "[2/4] 已按参数跳过本地校验" -ForegroundColor DarkGray
}

Write-Host "[3/4] 打包 public 目录" -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path $CachePath | Out-Null
$archivePath = Join-Path $CachePath "od-site.zip"
if (Test-Path -LiteralPath $archivePath) {
    Remove-Item -LiteralPath $archivePath -Force
}
Invoke-Native -FilePath $tar -Arguments @(
    "-a",
    "-c",
    "-f",
    $archivePath,
    "-C",
    $PublicPath,
    "."
)

$archiveSizeMb = [math]::Round((Get-Item -LiteralPath $archivePath).Length / 1MB, 2)
Write-Host "压缩包大小：$archiveSizeMb MB"

Write-Host "[4/4] 上传并原子发布" -ForegroundColor Yellow
$remoteArchive = "/tmp/od-site-$([DateTime]::UtcNow.ToString('yyyyMMdd-HHmmss')).zip"
Invoke-Native -FilePath $scp -Arguments @(
    $archivePath,
    "${target}:$remoteArchive"
)
Invoke-Native -FilePath $ssh -Arguments @(
    "-t",
    $target,
    "sudo /usr/local/sbin/od-deploy-site '$remoteArchive'"
)

Write-Host ""
Write-Host "发布完成：http://$ServerIp/" -ForegroundColor Green
Write-Host "后续更新只需在项目根目录运行：.\deploy.ps1" -ForegroundColor Green
