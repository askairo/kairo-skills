param(
  [Parameter(Mandatory)][string]$ProjectName,
  [Parameter(Mandatory)][string]$Objective,
  [Parameter(Mandatory)][string]$RepoUrl,
  [Parameter(Mandatory)][string]$LocalRepoPath,
  [string]$Owner = '待确认',
  [string]$DocsRoot = '',
  [string]$ConfigPath = '',
  [switch]$SaveConfig
)

$ErrorActionPreference = 'Stop'
if ($ProjectName -match '[/\\]' -or $ProjectName.Trim() -in @('', '.', '..') -or
    $ProjectName.IndexOfAny([IO.Path]::GetInvalidFileNameChars()) -ge 0) {
  throw 'ProjectName must be a single directory name.'
}
if (!$ConfigPath) {
  $ConfigPath = Join-Path ([Environment]::GetFolderPath('UserProfile')) '.agents/local-config/p-bootstrap/paths.yaml'
}
if ($SaveConfig -and !$DocsRoot) { throw 'Cannot save config without -DocsRoot.' }
if (!$DocsRoot -and (Test-Path -LiteralPath $ConfigPath)) {
  foreach ($line in Get-Content -LiteralPath $ConfigPath) {
    if ($line -match '^\s*root:\s*(.+?)\s*$') {
      $DocsRoot = $Matches[1].Trim('"').Trim("'").Replace("''", "'")
      break
    }
  }
}
if (!$DocsRoot -or ![IO.Path]::IsPathFullyQualified($DocsRoot)) {
  throw 'Provide an absolute -DocsRoot or configure docs.root.'
}
$projectDir = Join-Path $DocsRoot $ProjectName
[IO.Directory]::CreateDirectory($projectDir) | Out-Null
if ($SaveConfig) {
  [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName([IO.Path]::GetFullPath($ConfigPath))) | Out-Null
  $quotedRoot = $DocsRoot.Replace("'", "''")
  Set-Content -LiteralPath $ConfigPath -Value "version: 1`ndocs:`n  root: '$quotedRoot'" -Encoding utf8
}

$values = @{
  ProjectName = $ProjectName
  Objective = $Objective
  RepoUrl = $RepoUrl
  LocalRepoPath = $LocalRepoPath
  Owner = $Owner
  ProjectDir = $projectDir
  Date = Get-Date -Format 'yyyy-MM-dd'
}
foreach ($name in '00-overview', '10-roadmap') {
  $path = Join-Path $projectDir "$name.md"
  if (Test-Path -LiteralPath $path -PathType Leaf) {
    Write-Host "Preserved: $path"
    continue
  }
  $template = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot "../references/$name.template.md")
  $text = [regex]::Replace($template, '{{(\w+)}}', {
    param($token)
    $key = $token.Groups[1].Value
    if (!$values.ContainsKey($key)) { throw "Unknown template field: $key" }
    $values[$key]
  })
  $stream = [IO.File]::Open($path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
  try {
    $bytes = [Text.Encoding]::UTF8.GetBytes($text)
    $stream.Write($bytes, 0, $bytes.Length)
  } finally { $stream.Dispose() }
  Write-Host "Generated: $path"
}
