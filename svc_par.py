"""
Servidor de Pares (chave,valor) usando gRPC
Suporta dois modos de operação:
- Modo 1: Servidor independente com ativação que retorna apenas 0
- Modo 2: Servidor que se registra em um servidor centralizado quando ativado
"""

import sys
import threading
from concurrent import futures

import grpc

import rpc_utils

import rpcsvc_pb2
import rpcsvc_pb2_grpc


class PairStoreService(rpcsvc_pb2_grpc.PairStoreServicer):
    """
    Implementa o serviço de armazenamento de pares (chave,valor).
    - Insert: armazena um par, retorna 0 se sucesso, -1 se chave já existe
    - Query: retorna valor associado à chave, ou "" se não existe
    - Activate: em modo 1 retorna 0; em modo 2 registra chaves no servidor central
    - Terminate: retorna número de chaves e encerra o servidor
    """
    def __init__(self, mode: int, port: int):
        self._mode = mode
        self._port = port
        self._data = {}
        self._lock = threading.Lock()
        self._server = None

    def set_server(self, server):
        self._server = server

    def Insert(self, request, context):
        if request.key <= 0:
            return rpcsvc_pb2.IntReply(value=-1)
        with self._lock:
            if request.key in self._data:
                return rpcsvc_pb2.IntReply(value=-1)
            self._data[request.key] = request.value
        return rpcsvc_pb2.IntReply(value=0)

    def Query(self, request, context):
        with self._lock:
            value = self._data.get(request.key, "")
        return rpcsvc_pb2.StringReply(value=value)

    def Activate(self, request, context):
        if self._mode == 1:
            return rpcsvc_pb2.IntReply(value=0)

        keys = self._snapshot_keys()
        try:
            host, port = rpc_utils.parse_service_id(request.service_id)
            channel = grpc.insecure_channel(f"{host}:{port}")
            stub = rpcsvc_pb2_grpc.CentralizerStub(channel)
            response = stub.Register(
                rpcsvc_pb2.RegisterRequest(
                    service_id=rpc_utils.make_service_id(self._port),
                    keys=keys,
                )
            )
            channel.close()
            return rpcsvc_pb2.IntReply(value=response.value)
        except Exception:
            return rpcsvc_pb2.IntReply(value=0)

    def Terminate(self, request, context):
        count = self._count_keys()
        self._schedule_shutdown()
        return rpcsvc_pb2.IntReply(value=count)

    def _count_keys(self):
        with self._lock:
            return len(self._data)

    def _snapshot_keys(self):
        with self._lock:
            return list(self._data.keys())

    def _schedule_shutdown(self):
        if self._server is None:
            return

        def stop_server():
            self._server.stop(0)

        threading.Timer(0.5, stop_server).start()


def main(argv):
    if len(argv) != 3:
        return 1

    try:
        mode = int(argv[1])
        port = int(argv[2])
    except ValueError:
        return 1

    if mode not in (1, 2):
        return 1

    service = PairStoreService(mode, port)
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    rpcsvc_pb2_grpc.add_PairStoreServicer_to_server(service, server)
    service.set_server(server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    server.wait_for_termination()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))