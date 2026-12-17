# Teste de conectividade com relatório para abertura de chamado
# Uso: .\teste-conectividade.ps1 -HostAlvo "exemplo.com" [-Portas 80,443]
param(
    [Parameter(Mandatory = $true)][string]$HostAlvo,
    [int[]]$Portas = @(80, 443)
)

Write-Host "== DNS =="
try {
    $dns = Resolve-DnsName $HostAlvo -ErrorAction Stop | Select-Object -First 1
    Write-Host "[OK] $HostAlvo -> $($dns.IPAddress)"
} catch {
    Write-Host "[FALHA] DNS não resolveu $HostAlvo. Verifique servidor DNS."
    exit 1
}

Write-Host "== Ping =="
$ping = Test-Connection $HostAlvo -Count 4 -Quiet
Write-Host $(if ($ping) { "[OK] Host responde ao ping" } else { "[AVISO] Sem resposta de ping (pode ser firewall ICMP)" })

Write-Host "== Portas =="
foreach ($porta in $Portas) {
    $teste = Test-NetConnection $HostAlvo -Port $porta -WarningAction SilentlyContinue
    if ($teste.TcpTestSucceeded) {
        Write-Host "[OK] Porta $porta aberta"
    } else {
        Write-Host "[FALHA] Porta $porta fechada/filtrada (serviço ou firewall)"
    }
}
