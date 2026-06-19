"""
Utilitários para manipulação de identificadores de serviço.
Um service_id é um string no formato "hostname:port"
"""

import socket
from typing import Tuple


def parse_service_id(service_id: str) -> Tuple[str, int]:
    """
    Extrai hostname e porta de um service_id.
    Formato esperado: "hostname:port"
    """
    host, port_text = service_id.rsplit(":", 1)
    return host, int(port_text)


def make_service_id(port: int) -> str:
    """
    Constrói um service_id usando o hostname totalmente qualificado (FQDN)
    e a porta fornecida.
    """
    return f"{socket.getfqdn()}:{port}"