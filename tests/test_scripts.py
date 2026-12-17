"""Testes dos scripts de suporte (somente biblioteca padrão).

Rodar: python -m unittest discover -s tests -v
"""

import socket
import sys
import unittest
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

import diagnostico_rede
import inventario


class TestInventario(unittest.TestCase):
    def test_campos_esperados(self):
        dados = inventario.coletar_inventario()
        for campo in [
            "coletado_em", "hostname", "sistema_operacional", "versao_so",
            "arquitetura", "nucleos_cpu", "disco_total_gb", "disco_livre_gb",
        ]:
            self.assertIn(campo, dados)

    def test_disco_coerente(self):
        dados = inventario.coletar_inventario()
        self.assertGreater(dados["disco_total_gb"], 0)
        self.assertLessEqual(dados["disco_livre_gb"], dados["disco_total_gb"])

    def test_cpu_positiva(self):
        self.assertGreaterEqual(inventario.coletar_inventario()["nucleos_cpu"], 1)


class TestDiagnosticoRede(unittest.TestCase):
    def test_dns_localhost(self):
        self.assertIsNotNone(diagnostico_rede.testar_dns("localhost"))

    def test_dns_invalido(self):
        # Mock: alguns resolvedores respondem até para nomes inválidos,
        # então simulamos a falha de DNS em vez de depender da rede.
        with patch.object(
            diagnostico_rede.socket, "gethostbyname",
            side_effect=socket.gaierror,
        ):
            self.assertIsNone(diagnostico_rede.testar_dns("qualquer-host"))

    def test_porta_fechada(self):
        # Reserva uma porta livre e fecha: conectar nela deve falhar.
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            porta = s.getsockname()[1]
        aberto, _ = diagnostico_rede.testar_porta("127.0.0.1", porta, timeout=1)
        self.assertFalse(aberto)

    def test_porta_aberta(self):
        with socket.socket() as servidor:
            servidor.bind(("127.0.0.1", 0))
            servidor.listen(1)
            porta = servidor.getsockname()[1]
            aberto, ms = diagnostico_rede.testar_porta("127.0.0.1", porta, timeout=2)
        self.assertTrue(aberto)
        self.assertGreaterEqual(ms, 0)


if __name__ == "__main__":
    unittest.main()
