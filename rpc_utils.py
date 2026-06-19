import socket
from typing import Tuple


def parse_service_id(service_id: str) -> Tuple[str, int]:
    host, port_text = service_id.rsplit(":", 1)
    return host, int(port_text)


def make_service_id(port: int) -> str:
    return f"{socket.getfqdn()}:{port}"