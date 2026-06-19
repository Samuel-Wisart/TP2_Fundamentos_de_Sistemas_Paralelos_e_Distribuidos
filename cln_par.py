"""
Cliente para o serviço de Pares.
Comandos suportados:
- I,chave,valor: insere um par (retorna 0 ou -1)
- C,chave: consulta valor (retorna o valor ou vazio)
- A,service_id: ativa o servidor passando service_id (retorna inteiro)
- T: termina o servidor (retorna número de chaves)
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
    stub = rpcsvc_pb2_grpc.PairStoreStub(channel)

    for raw_line in sys.stdin:
        line = raw_line.rstrip("\r\n")
        if line == "T":
            response = stub.Terminate(rpcsvc_pb2.Empty())
            sys.stdout.write(f"{response.value}\n")
            sys.stdout.flush()
            channel.close()
            return 0

        if line.startswith("I,"):
            parts = line.split(",", 2)
            if len(parts) != 3:
                continue
            try:
                key = int(parts[1])
            except ValueError:
                continue
            response = stub.Insert(rpcsvc_pb2.PairInsertRequest(key=key, value=parts[2]))
            sys.stdout.write(f"{response.value}\n")
            sys.stdout.flush()
            continue

        if line.startswith("C,"):
            parts = line.split(",", 1)
            if len(parts) != 2:
                continue
            try:
                key = int(parts[1])
            except ValueError:
                continue
            response = stub.Query(rpcsvc_pb2.KeyRequest(key=key))
            sys.stdout.write(f"{response.value}\n")
            sys.stdout.flush()
            continue

        if line.startswith("A,"):
            parts = line.split(",", 1)
            if len(parts) != 2:
                continue
            response = stub.Activate(rpcsvc_pb2.ActivateRequest(service_id=parts[1]))
            sys.stdout.write(f"{response.value}\n")
            sys.stdout.flush()
            continue

    channel.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))