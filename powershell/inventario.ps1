# Inventário rápido da estação Windows
# Uso: .\inventario.ps1 [-SalvarCsv]
param([switch]$SalvarCsv)

$os = Get-CimInstance Win32_OperatingSystem
$cpu = Get-CimInstance Win32_Processor | Select-Object -First 1
$disco = Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='C:'"

$inventario = [PSCustomObject]@{
    ColetadoEm       = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Hostname         = $env:COMPUTERNAME
    Usuario          = $env:USERNAME
    Sistema          = $os.Caption
    Versao           = $os.Version
    Processador      = $cpu.Name
    Nucleos          = $cpu.NumberOfCores
    MemoriaGB        = [math]::Round($os.TotalVisibleMemorySize / 1MB, 2)
    DiscoTotalGB     = [math]::Round($disco.Size / 1GB, 2)
    DiscoLivreGB     = [math]::Round($disco.FreeSpace / 1GB, 2)
}

$inventario | Format-List

if ($SalvarCsv) {
    $arquivo = "inventario-$env:COMPUTERNAME.csv"
    $inventario | Export-Csv $arquivo -NoTypeInformation -Encoding UTF8
    Write-Host "Salvo em $arquivo"
}
