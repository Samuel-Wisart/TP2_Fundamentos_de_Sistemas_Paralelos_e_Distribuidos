"""
Servidor Centralizado para mapeamento de chaves a servidores de pares.
Implementa um diretório que associa cada chave ao servidor que a armazena.
Operações:
- Register: registra uma lista de chaves associadas a um servidor de pares
- Map: consulta qual servidor contém uma chave
- Terminate: encerra o servidor centralizado
"""

import sys
import threading
from concurrent import futures

import grpc

import rpcsvc_pb2
import rpcsvc_pb2_grpc


class CentralizerService(rpcsvc_pb2_grpc.CentralizerServicer):
    """
    Mantém um diretório centralizado de chaves.
    Cada chave é mapeada para o identificador do servidor que a contém.
    Quando há colisão (mesma chave registrada por múltiplos servidores),
    o último registro sobrescreve os anteriores.
    """
    def __init__(self):
        self._directory = {}
        self._lock = threading.Lock()
        self._server = None

    def set_server(self, server):
        self._server = server

    def Register(self, request, context):
        with self._lock:
            for key in request.keys:
                self._directory[key] = request.service_id
        return rpcsvc_pb2.IntReply(value=len(request.keys))

    def Map(self, request, context):
        with self._lock:
            service_id = self._directory.get(request.key, "")
        return rpcsvc_pb2.StringReply(value=service_id)

    def Terminate(self, request, context):
        count = self._count_keys()
        self._schedule_shutdown()
        return rpcsvc_pb2.IntReply(value=count)

    def _count_keys(self):
        with self._lock:
            return len(self._directory)

    def _schedule_shutdown(self):
        if self._server is None:
            return

        def stop_server():
            self._server.stop(0)

        threading.Timer(0.5, stop_server).start()


def main(argv):
    if len(argv) != 2:
        return 1

    try:
        port = int(argv[1])
    except ValueError:
        return 1

    service = CentralizerService()
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    rpcsvc_pb2_grpc.add_CentralizerServicer_to_server(service, server)
    service.set_server(server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    server.wait_for_termination()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))