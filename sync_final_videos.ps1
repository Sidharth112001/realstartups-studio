# Downloads finished cloud-rendered videos from Sidharth112001/realstartups-studio Releases
# Straight into D:\eleven Labs\Final Videos\<Project Name>\
# Zero video tools needed on Windows!

$Owner      = "Sidharth112001"
$Repo       = "realstartups-studio"
$BaseFolder = "D:\eleven Labs\Final Videos"
$Token      = ""

$Headers = @{
    "User-Agent" = "realstartups-studio-windows-sync"
    "Accept"     = "application/vnd.github+json"
}
if ($Token) {
    $Headers["Authorization"] = "Bearer $Token"
}

try {
    $Releases = Invoke-RestMethod -Uri "https://api.github.com/repos/$Owner/$Repo/releases?per_page=25" -Headers $Headers
} catch {
    Write-Host "Could not reach GitHub Releases: $_"
    exit 1
}

$Downloaded = 0
foreach ($Rel in $Releases) {
    if ($Rel.tag_name -notlike "video-*") { continue }

    $FolderName = if ($Rel.name) { $Rel.name } else { ($Rel.tag_name -replace '^video-', '') -replace '_', ' ' }
    $FolderName = $FolderName -replace '[\\/:*?"<>|]', ''
    $DestDir = Join-Path $BaseFolder $FolderName
    New-Item -ItemType Directory -Path $DestDir -Force | Out-Null

    foreach ($Asset in $Rel.assets) {
        $DestFile = Join-Path $DestDir $Asset.name
        if (Test-Path $DestFile) { continue }

        Write-Host "Downloading $($Asset.name) -> $DestDir"
        if ($Token) {
            $DlHeaders = $Headers.Clone()
            $DlHeaders["Accept"] = "application/octet-stream"
            Invoke-WebRequest -Uri $Asset.url -Headers $DlHeaders -OutFile $DestFile
        } else {
            Invoke-WebRequest -Uri $Asset.browser_download_url -OutFile $DestFile
        }
        $Downloaded++
    }
}

Write-Host "Sync complete. New files downloaded: $Downloaded"
