<#
.SYNOPSIS
  Grok Marketing Skills installer for Windows — Grok Build and Grok Bot.

.EXAMPLE
  irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1 | iex

.EXAMPLE
  & ([scriptblock]::Create((irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1))) -Target grok-bot -Lang en

.EXAMPLE
  .\install.ps1 -Target all -Lang pt-BR -Scope project
#>
[CmdletBinding()]
param(
  [ValidateSet('grok-build', 'grok-bot', 'all')] [string] $Target = 'grok-build',
  [ValidateSet('pt-BR', 'en')] [string] $Lang = 'pt-BR',
  [ValidateSet('user', 'project')] [string] $Scope = 'user',
  [string] $Ref = 'main',
  [switch] $Uninstall
)
$ErrorActionPreference = 'Stop'

$RepoUrl      = 'https://github.com/cliquixcode/grok-marketing-skills.git'
$GmsHome      = if ($env:GMS_HOME) { $env:GMS_HOME } else { Join-Path $HOME '.grok-marketing-skills' }
$GmsBin       = if ($env:GMS_BIN)  { $env:GMS_BIN }  else { Join-Path $GmsHome 'bin' }
$ManifestName = '.grok-marketing-skills.manifest'
$SkillsDest   = if ($Scope -eq 'project') { Join-Path (Get-Location) '.grok\skills' } else { Join-Path $HOME '.grok\skills' }

function Write-Ok($msg)   { Write-Host "✓ $msg" -ForegroundColor Green }
function Write-Info($msg) { Write-Host "› $msg" }
function Write-Warn($msg) { Write-Host "! $msg" -ForegroundColor Yellow }

function Resolve-Source {
  if ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot "skills\$Lang")) -and (Test-Path (Join-Path $PSScriptRoot 'catalog.json'))) {
    return $PSScriptRoot
  }
  if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw 'git is required (https://git-scm.com/downloads)' }
  if (Test-Path (Join-Path $GmsHome '.git')) {
    Write-Info "Updating $GmsHome ($Ref)"
    git -C $GmsHome fetch --quiet --depth 1 origin $Ref
    git -C $GmsHome checkout --quiet -B $Ref FETCH_HEAD
  } else {
    Write-Info "Cloning $RepoUrl into $GmsHome"
    git clone --quiet --depth 1 --branch $Ref $RepoUrl $GmsHome
  }
  return $GmsHome
}

function Remove-ManagedSkills {
  $manifest = Join-Path $SkillsDest $ManifestName
  if (-not (Test-Path $manifest)) { return }
  Get-Content $manifest | Where-Object { $_ -and $_ -notmatch '[\\/]' } | ForEach-Object {
    $path = Join-Path $SkillsDest $_
    if (Test-Path $path) { Remove-Item -Recurse -Force $path }
  }
  Remove-Item -Force $manifest
}

function Install-GrokBuild($Src) {
  New-Item -ItemType Directory -Force $SkillsDest | Out-Null
  Remove-ManagedSkills
  $names = @()
  Get-ChildItem -Directory (Join-Path $Src "skills\$Lang") | ForEach-Object {
    $dest = Join-Path $SkillsDest $_.Name
    if (Test-Path $dest) { Write-Warn "skipping $($_.Name): already exists and is not managed by this installer"; return }
    Copy-Item -Recurse $_.FullName $dest
    $names += $_.Name
  }
  Set-Content -Path (Join-Path $SkillsDest $ManifestName) -Value $names
  Write-Ok "Grok Build: $($names.Count) skills ($Lang) installed in $SkillsDest"
  Write-Info "Start Grok Build (grok) and type / to see them, e.g. /$($names[0])"
}

function Install-GrokBot($Src) {
  $python = Get-Command python3, python, py -ErrorAction SilentlyContinue | Select-Object -First 1
  if (-not $python) { throw 'Python 3.10+ is required for Grok Bot' }
  $envFile = Join-Path $Src 'bot\.env'
  if (-not (Test-Path $envFile)) {
    (Get-Content (Join-Path $Src 'bot\.env.example')) -replace '^GROK_SKILLS_LANG=.*', "GROK_SKILLS_LANG=$Lang" | Set-Content $envFile
    Write-Warn "Fill in XAI_API_KEY in $envFile"
  }
  New-Item -ItemType Directory -Force $GmsBin | Out-Null
  $launcher = Join-Path $GmsBin 'grok-marketing.cmd'
  Set-Content -Path $launcher -Value "@echo off`r`n`"$($python.Source)`" `"$(Join-Path $Src 'bot\grok_bot.py')`" %*"
  Write-Ok "Grok Bot: launcher installed at $launcher"
  if (($env:PATH -split ';') -notcontains $GmsBin) {
    Write-Warn "Add $GmsBin to your PATH: [Environment]::SetEnvironmentVariable('PATH', `"$GmsBin;`$env:PATH`", 'User')"
  }
  Write-Info 'Try: grok-marketing --list'
}

if ($Uninstall) {
  if ($Target -in 'grok-build', 'all') { Remove-ManagedSkills; Write-Ok "Grok Build: skills removed from $SkillsDest" }
  if ($Target -in 'grok-bot', 'all')   { Remove-Item -Force -ErrorAction SilentlyContinue (Join-Path $GmsBin 'grok-marketing.cmd'); Write-Ok 'Grok Bot: launcher removed' }
  return
}

$src = Resolve-Source
if ($Target -in 'grok-build', 'all') { Install-GrokBuild $src }
if ($Target -in 'grok-bot', 'all')   { Install-GrokBot $src }
