# hlw.ps1 — 学件坞本地检核器启动器（Windows PowerShell 5.1+ / PowerShell 7）
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File <skill>\tools\hlw.ps1 <command> ...
# 自动定位 Python（$env:HLW_PYTHON → PATH python → DSH 自带运行时）；meter 用 Node。
# 通过 ProcessStartInfo + UTF-8 读取子进程输出，避免控制台代码页导致中文乱码。
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$script = Join-Path $here 'hlw.py'
$meter = Join-Path $here 'hlw_meter.mjs'

function Find-Python {
    if ($env:HLW_PYTHON -and (Test-Path $env:HLW_PYTHON)) { return $env:HLW_PYTHON }
    $cmd = Get-Command python -ErrorAction SilentlyContinue
    if ($cmd -and $cmd.Source -and ($cmd.Source -notmatch 'WindowsApps')) { return $cmd.Source }
    $cands = @((Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'))
    foreach ($c in $cands) { if (Test-Path $c) { return $c } }
    $found = Get-ChildItem (Join-Path $env:USERPROFILE '.dsh\dsh-runtimes') -Recurse -Filter 'python.exe' -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($found) { return $found.FullName }
    $py = Get-Command py -ErrorAction SilentlyContinue
    if ($py) { return $py.Source }
    return $null
}
function Find-Node {
    if ($env:HLW_NODE -and (Test-Path $env:HLW_NODE)) { return $env:HLW_NODE }
    $cmd = Get-Command node -ErrorAction SilentlyContinue
    if ($cmd -and $cmd.Source) { return $cmd.Source }
    foreach ($c in @((Join-Path $env:ProgramFiles 'nodejs\node.exe'), (Join-Path ${env:ProgramFiles(x86)} 'nodejs\node.exe'))) { if ($c -and (Test-Path $c)) { return $c } }
    return $null
}
function Quote-Arg([string]$a) {
    if ($a -match '[\s"]') { return '"' + ($a -replace '"', '\"') + '"' }
    return $a
}
function Invoke-Captured([string]$exe, [string[]]$argv, [string]$envPythonIo) {
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = $exe
    $psi.Arguments = (($argv | ForEach-Object { Quote-Arg $_ }) -join ' ')
    $psi.UseShellExecute = $false
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $psi.CreateNoWindow = $true
    $psi.StandardOutputEncoding = [System.Text.Encoding]::UTF8
    $psi.StandardErrorEncoding = [System.Text.Encoding]::UTF8
    $psi.EnvironmentVariables['PYTHONIOENCODING'] = 'utf-8'
    $psi.EnvironmentVariables['PYTHONUTF8'] = '1'
    $p = [System.Diagnostics.Process]::Start($psi)
    $stdout = $p.StandardOutput.ReadToEnd()
    $stderr = $p.StandardError.ReadToEnd()
    $p.WaitForExit()
    if ($stdout) { [Console]::Out.Write($stdout) }
    if ($stderr) { [Console]::Error.Write($stderr) }
    return $p.ExitCode
}

$all = @($args)
if ($all.Count -ge 1 -and $all[0] -eq 'meter') {
    $node = Find-Node
    if (-not $node) {
        [Console]::Out.WriteLine('{"tool":"hlw","command":"meter","error":"未找到 node.exe；可设置环境变量 HLW_NODE 或安装 Node.js"}')
        exit 2
    }
    $rest = if ($all.Count -gt 1) { $all[1..($all.Count - 1)] } else { @() }
    $rc = Invoke-Captured $node (@($meter) + $rest) 'utf-8'
    exit $rc
}

$py = Find-Python
if (-not $py) {
    [Console]::Out.WriteLine('{"tool":"hlw","error":"未找到 Python；可设置环境变量 HLW_PYTHON 指向 python.exe"}')
    exit 2
}
if ($py -like '*\py.exe') {
    $rc = Invoke-Captured $py (@('-3', $script) + $all) 'utf-8'
} else {
    $rc = Invoke-Captured $py (@($script) + $all) 'utf-8'
}
exit $rc
