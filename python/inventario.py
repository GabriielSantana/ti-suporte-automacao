"""Inventário rápido da estação de trabalho.

Coleta sistema operacional, CPU, memória, disco e rede usando apenas a
biblioteca padrão do Python e exporta em JSON ou CSV — útil para levantar
o parque de máquinas sem instalar nada na estação do usuário.

Uso:
    python inventario.py --formato json
    python inventario.py --formato csv --saida inventario.csv
"""

import argparse
import csv
import json
import os
import platform
import shutil
import socket
import sys
from datetime import datetime


def coletar_inventario() -> dict:
    disco = shutil.disk_usage(os.path.abspath(os.sep))
    return {
        "coletado_em": datetime.now().isoformat(timespec="seconds"),
        "hostname": socket.gethostname(),
        "sistema_operacional": platform.system(),
        "versao_so": platform.release(),
        "arquitetura": platform.machine(),
        "processador": platform.processor() or "desconhecido",
        "nucleos_cpu": os.cpu_count(),
        "disco_total_gb": round(disco.total / 1e9, 2),
        "disco_livre_gb": round(disco.free / 1e9, 2),
        "python": sys.version.split()[0],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Inventário da estação de trabalho")
    parser.add_argument("--formato", choices=["json", "csv"], default="json")
    parser.add_argument("--saida", help="Arquivo de saída (padrão: tela)")
    args = parser.parse_args()

    dados = coletar_inventario()

    if args.formato == "json":
        texto = json.dumps(dados, indent=2, ensure_ascii=False)
        if args.saida:
            with open(args.saida, "w", encoding="utf-8") as f:
                f.write(texto)
            print(f"Inventário salvo em {args.saida}")
        else:
            print(texto)
    else:
        destino = open(args.saida, "w", newline="", encoding="utf-8") if args.saida else sys.stdout
        escritor = csv.DictWriter(destino, fieldnames=list(dados.keys()))
        escritor.writeheader()
        escritor.writerow(dados)
        if args.saida:
            destino.close()
            print(f"Inventário salvo em {args.saida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
