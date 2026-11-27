# Review-Compiler · 手动安装到 Pi 的 skills 目录
# 用法：powershell -ExecutionPolicy Bypass -File tools\install_skill.ps1
# 若已用 pi install 安装（推荐），则无需运行本脚本。
#       可选参数 -Target，默认装到 Pi 的全局 skills 目录

param(
  [string]$Target = "D:\PI\agent\skills",
  [string]$Name   = "review-compiler"
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

$here = Split-Path -Parent $PSScriptRoot
$src  = Join-Path $here "skills\review-compiler"
if (-not (Test-Path (Join-Path $src "SKILL.md"))) { throw "找不到 $src\SKILL.md" }

$dst = Join-Path $Target $Name
if (Test-Path $dst) {
  $bak = "$dst.bak-" + (Get-Date -Format "yyyyMMdd-HHmmss")
  Copy-Item $dst $bak -Recurse -Force
  Write-Host "已备份旧版 -> $bak"
  Remove-Item $dst -Recurse -Force
}
New-Item -ItemType Directory -Path $Target -Force | Out-Null
Copy-Item $src $dst -Recurse -Force
Write-Host "已安装：$dst"
Write-Host ("包含 {0} 个文件，{1:N0} KB" -f (Get-ChildItem $dst -Recurse -File).Count,
  ((Get-ChildItem $dst -Recurse -File | Measure-Object Length -Sum).Sum / 1KB))
Write-Host "下次会话即可用「帮我做个XX题库」触发 review-compiler"
