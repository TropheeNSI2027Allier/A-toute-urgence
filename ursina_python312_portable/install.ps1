$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$PyDir = Join-Path $Root "python"
$Zip = Join-Path $Root "python-3.12.10-embed-amd64.zip"
$PyExe = Join-Path $PyDir "python.exe"
$PythonUrl = "https://www.python.org/ftp/python/3.12.10/python-3.12.10-embed-amd64.zip"
$PipUrl = "https://bootstrap.pypa.io/get-pip.py"

try {
    Write-Host "[1/5] Telechargement de Python 3.12.10 portable..."
    if (!(Test-Path $Zip)) {
        Invoke-WebRequest -Uri $PythonUrl -OutFile $Zip
    }

    Write-Host "[2/5] Extraction de Python..."
    if (!(Test-Path $PyExe)) {
        New-Item -ItemType Directory -Force -Path $PyDir | Out-Null
        Expand-Archive -Path $Zip -DestinationPath $PyDir -Force
    }

    Write-Host "[3/5] Activation des packages locaux..."
    $Pth = Join-Path $PyDir "python312._pth"
    $Lines = Get-Content $Pth
    if ($Lines -notcontains "Lib\site-packages") { Add-Content -Path $Pth -Value "Lib\site-packages" }
    $Lines = Get-Content $Pth
    $Lines = $Lines | ForEach-Object { if ($_ -eq "#import site") { "import site" } else { $_ } }
    Set-Content -Path $Pth -Value $Lines -Encoding ASCII

    Write-Host "[4/5] Installation de pip..."
    $GetPip = Join-Path $Root "get-pip.py"
    Invoke-WebRequest -Uri $PipUrl -OutFile $GetPip
    & $PyExe $GetPip --no-warn-script-location
    if ($LASTEXITCODE -ne 0) { throw "Echec de l'installation de pip." }

    Write-Host "[5/5] Installation d'Ursina et des dependances..."
    & $PyExe -m pip install --upgrade pip
    if ($LASTEXITCODE -ne 0) { throw "Echec de la mise a jour de pip." }
    & $PyExe -m pip install "ursina==8.3.0"
    if ($LASTEXITCODE -ne 0) { throw "Echec de l'installation d'Ursina." }

    Write-Host ""
    Write-Host "OK - Python portable et Ursina sont installes dans ce dossier."
    Remove-Item $GetPip -ErrorAction SilentlyContinue
}
catch {
    Write-Host ""
    Write-Host "ERREUR : $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "Verifie que PowerShell peut acceder a python.org et pypi.org."
    exit 1
}
