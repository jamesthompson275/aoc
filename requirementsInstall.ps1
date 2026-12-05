param(
    [switch]$Force
)

$python = "$PSScriptRoot\.venv\Scripts\python.exe"

if ($Force) {
    $packages = & $python -m pip list --format=freeze --exclude pip | ForEach-Object { ($_ -split '==')[0] }
    if ($packages) {
        & $python -m pip uninstall -y @packages
    }
}

& $python -m pip install -r "$PSScriptRoot\requirements.txt"
