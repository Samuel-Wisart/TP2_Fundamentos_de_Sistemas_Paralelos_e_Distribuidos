"""
Cliente para o servidor Centralizado.
Implementa consulta de dois níveis:
1. Consulta o servidor central para localizar o servidor que contém a chave
2. Se encontrado, consulta o servidor de pares para obter o valor
Comandos suportados:
- C,chave: consulta (retorna "service_id:valor" se encontrado)
- T: termina (retorna número de chaves registradas)
Linhas inválidas são ignoradas.
"""

import sys

import grpc

import rpc_utils
import rpcsvc_pb2
import rpcsvc_pb2_grpc


def main(argv):
    if len(argv) != 2:
        return 1

    try:
        host, port = rpc_utils.parse_service_id(argv[1])
    except Exception:
        return 1

    channel = grpc.insecure_channel(f"{host}:{port}")
    stub = rpcsvc_pb2_grpc.CentralizerStub(channel)

    for raw_line in sys.stdin:
        line = raw_line.rstrip("\r\n")
        if line == "T":
            response = stub.Terminate(rpcsvc_pb2.Empty())
            sys.stdout.write(f"{response.value}\n")
            sys.stdout.flush()
            channel.close()
            return 0

        if line.startswith("C,"):
            parts = line.split(",", 1)
            if len(parts) != 2:
                continue
            try:
                key = int(parts[1])
            except ValueError:
                continue
            response = stub.Map(rpcsvc_pb2.KeyRequest(key=key))
            if response.value:
                pair_channel = grpc.insecure_channel(response.value)
                pair_stub = rpcsvc_pb2_grpc.PairStoreStub(pair_channel)
                pair_response = pair_stub.Query(rpcsvc_pb2.KeyRequest(key=key))
                sys.stdout.write(f"{response.value}:{pair_response.value}\n")
                sys.stdout.flush()
                pair_channel.close()
            continue

    channel.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))