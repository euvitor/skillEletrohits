<#
.SYNOPSIS
    Sincronizador de Skills Multi-IA para Windows (PowerShell) com suporte a Álbuns e Camadas.
.DESCRIPTION
    Vincula as pastas completas das skills (SKILL.md + references/ + assets/ + scripts/) ao
    Antigravity, Android Studio, IntelliJ IDEA, Claude Code, Cursor (.cursor\skills) e Junie
    sem exigir privilégios de administrador (via Junctions).
.EXAMPLE
    .\sync.ps1
    .\sync.ps1 -Album vol-1,vol-3
    .\sync.ps1 -Project "C:\dev\meu-projeto"
#>

param (
    [string]$Project = "",
    [string]$Album = "",
    [switch]$Help
)

if ($Help) {
    Write-Host "Uso: .\sync.ps1 [OPCOES]"
    Write-Host ""
    Write-Host "Opcoes:"
    Write-Host "  (sem argumentos)       Sincroniza todos os albuns globalmente"
    Write-Host "  -Album <ALBUM>         Sincroniza um ou mais albuns separados por virgula (ex: vol-1,vol-3)"
    Write-Host "  -Project <PATH>        Sincroniza dentro do diretorio de um projeto especifico"
    Write-Host "  -Help                  Exibe esta mensagem de ajuda"
    exit 0
}

$ErrorActionPreference = "Stop"
$SourceDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsRoot = Join-Path $SourceDir "skills"

$AlbumFilters = @()
if (-not [string]::IsNullOrWhiteSpace($Album)) {
    $AlbumFilters = $Album.Split(",") | ForEach-Object { $_.Trim() } | Where-Object { -not [string]::IsNullOrWhiteSpace($_) }
}

# Resolver albuns selecionados
$AlbumDirs = Get-ChildItem -Path $SkillsRoot -Directory | Where-Object {
    if ($AlbumFilters.Count -eq 0) {
        $true
    } else {
        $dirName = $_.Name
        $matched = $false
        foreach ($flt in $AlbumFilters) {
            if (($dirName -eq $flt) -or ($dirName -like "$flt-*")) {
                $matched = $true
                break
            }
        }
        $matched
    }
}

if (-not $AlbumDirs -or $AlbumDirs.Count -eq 0) {
    Write-Host "Erro: Nenhum album encontrado para o filtro '$Album'." -ForegroundColor Red
    exit 1
}

Write-Host "Sincronizando biblioteca de skills (v3 - Progressive Disclosure)..." -ForegroundColor Cyan
Write-Host "Origem: $SkillsRoot"
if ($AlbumFilters.Count -gt 0) {
    Write-Host "Album(ns) filtrado(s): $($AlbumFilters -join ', ')" -ForegroundColor Yellow
}

function Get-SelectedSkills {
    $Skills = @()
    foreach ($AlbumDir in $AlbumDirs) {
        Get-ChildItem -Path $AlbumDir.FullName -Directory | ForEach-Object {
            if (Test-Path (Join-Path $_.FullName "SKILL.md")) {
                $Skills += $_
            }
        }
    }
    return $Skills
}

function Remove-BrokenJunctions {
    param ([string]$TargetRoot)
    if (Test-Path $TargetRoot) {
        Get-ChildItem -Path $TargetRoot -Force | ForEach-Object {
            if ($_.Attributes -band [System.IO.FileAttributes]::ReparsePoint) {
                $targetPath = $_.Target
                if ($targetPath -and (-not (Test-Path $targetPath))) {
                    $_.Delete()
                }
            }
        }
    }
}

function Link-SkillDirectory {
    param (
        [string]$TargetRoot
    )
    if (-not (Test-Path $TargetRoot)) {
        New-Item -ItemType Directory -Force -Path $TargetRoot | Out-Null
    }
    foreach ($Skill in (Get-SelectedSkills)) {
        $Dest = Join-Path $TargetRoot $Skill.Name
        if (Test-Path $Dest) {
            $Item = Get-Item $Dest -Force
            if ($Item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) {
                $Item.Delete()
            } else {
                Remove-Item -Path $Dest -Recurse -Force
            }
        }
        # Junctions funcionam no Windows sem exigir modo Administrador
        New-Item -ItemType Junction -Path $Dest -Target $Skill.FullName | Out-Null
    }
    Remove-BrokenJunctions $TargetRoot
}

# 1. Modo Projeto Especifico
if (-not [string]::IsNullOrWhiteSpace($Project)) {
    if (-not (Test-Path $Project)) {
        Write-Host "Erro: Diretorio do projeto '$Project' nao encontrado." -ForegroundColor Red
        exit 1
    }

    Write-Host "Configurando para o projeto: $Project" -ForegroundColor Yellow

    Link-SkillDirectory (Join-Path $Project ".agents\skills")
    Write-Host "  [OK] Workspace (.agents\skills\) configurado." -ForegroundColor Green

    Link-SkillDirectory (Join-Path $Project ".android-studio\skills")
    Write-Host "  [OK] Android Studio Workspace (.android-studio\skills\) configurado." -ForegroundColor Green

    Link-SkillDirectory (Join-Path $Project ".junie\skills")
    Write-Host "  [OK] IntelliJ / JetBrains (.junie\skills\) configurado." -ForegroundColor Green

    Link-SkillDirectory (Join-Path $Project ".cursor\skills")
    Write-Host "  [OK] Cursor (.cursor\skills\) configurado." -ForegroundColor Green

    Write-Host "Concluido com sucesso no projeto!" -ForegroundColor Cyan
    exit 0
}

# 2. Modo Global
$UserHome = $env:USERPROFILE

Link-SkillDirectory (Join-Path $UserHome ".gemini\config\skills")
Write-Host "  [OK] Antigravity Global (~\.gemini\config\skills) configurado." -ForegroundColor Green

Link-SkillDirectory (Join-Path $UserHome ".android-studio\skills")
Write-Host "  [OK] Android Studio Global (~\.android-studio\skills) configurado." -ForegroundColor Green

Link-SkillDirectory (Join-Path $UserHome ".agents\skills")
Write-Host "  [OK] Agentes Multi-IDE Global (~\.agents\skills) configurado." -ForegroundColor Green

$JetBrainsCache = Join-Path $env:LOCALAPPDATA "JetBrains"
if (Test-Path $JetBrainsCache) {
    Get-ChildItem -Path $JetBrainsCache -Directory | ForEach-Object {
        $AgentsDir = Join-Path $_.FullName "aia\agents"
        if (Test-Path $AgentsDir) {
            Link-SkillDirectory (Join-Path $AgentsDir ".agents\skills")
            Link-SkillDirectory (Join-Path $AgentsDir "views\other\.agents\skills")
            Write-Host "  [OK] IntelliJ IDEA / JetBrains ($($_.Name)) configurado." -ForegroundColor Green
        }
    }
}

Link-SkillDirectory (Join-Path $UserHome ".junie\skills")
Write-Host "  [OK] IntelliJ / JetBrains Junie (~\.junie\skills) configurado." -ForegroundColor Green

Link-SkillDirectory (Join-Path $UserHome ".claude\skills")
Write-Host "  [OK] Claude Code (~\.claude\skills) configurado." -ForegroundColor Green

Link-SkillDirectory (Join-Path $UserHome ".cursor\skills")
Write-Host "  [OK] Cursor Global (~\.cursor\skills) configurado." -ForegroundColor Green

# 3. Atualizar Catalogo Dinamico no README.md (se Python estiver disponivel)
$CatalogScript = Join-Path $SourceDir "scripts\update-catalog.py"
if ((Test-Path $CatalogScript) -and (Get-Command python -ErrorAction SilentlyContinue)) {
    python $CatalogScript
}

Write-Host ""
Write-Host "Pronto! Todas as skills foram vinculadas com suporte completo a camadas." -ForegroundColor Cyan
