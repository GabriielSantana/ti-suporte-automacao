"""Diagnóstico básico de rede para suporte.

Testa, nesta ordem: resolução de DNS, alcance do host (TCP) e portas
específicas. A ordem importa: se o DNS falha, o problema é nome/servidor
DNS; se o DNS resolve mas a porta não responde, o problema está no
serviço ou no firewall — isso já corta metade das hipóteses do chamado.

Uso:
    python diagnostico_rede.py exemplo.com
    python diagnostico_rede.py 192.168.0.1 --portas 80,443,3389
"""

import argparse
import socket
import time


def testar_dns(host: str) -> str | None:
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        return None


def testar_porta(host: str, porta: int, timeout: float = 3.0) -> tuple[bool, float]:
    inicio = time.perf_counter()
    try:
        with socket.create_connection((host, porta), timeout=timeout):
            return True, (time.perf_counter() - inicio) * 1000
    except OSError:
        return False, (time.perf_counter() - inicio) * 1000


def main() -> int:
    parser = argparse.ArgumentParser(description="Diagnóstico de rede (DNS + portas)")
    parser.add_argument("host", help="Nome ou IP do host alvo")
    parser.add_argument("--portas", default="80,443", help="Portas separadas por vírgula")
    args = parser.parse_args()

    print(f"Host alvo: {args.host}")

    ip = testar_dns(args.host)
    if ip is None:
        print("[FALHA] DNS não resolveu o nome. Verifique servidor DNS e grafia do host.")
        return 1
    print(f"[OK] DNS resolveu para {ip}")

    falhas = 0
    for texto in args.portas.split(","):
        porta = int(texto.strip())
        aberto, ms = testar_porta(args.host, porta)
        if aberto:
            print(f"[OK] Porta {porta} respondeu em {ms:.0f} ms")
        else:
            falhas += 1
            print(f"[FALHA] Porta {porta} não respondeu (serviço parado ou firewall)")

    if falhas:
        print("Diagnóstico: rede e DNS ok; investigar serviço/firewall das portas com falha.")
        return 2
    print("Diagnóstico: host acessível e portas respondendo.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
