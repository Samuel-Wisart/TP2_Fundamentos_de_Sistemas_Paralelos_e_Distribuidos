PYTHON ?= python3
PROTO = rpcsvc.proto
STUBS = rpcsvc_pb2.py rpcsvc_pb2_grpc.py

.PHONY: clean stubs run_cli_pares run_serv_pares_1 run_serv_pares_2 run_serv_central run_cli_central

stubs: $(STUBS)

$(STUBS): $(PROTO)
	$(PYTHON) -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. $(PROTO)

run_cli_pares: stubs
	$(PYTHON) cln_par.py $(arg)

run_serv_pares_1: stubs
	$(PYTHON) svc_par.py 1 $(arg)

run_serv_pares_2: stubs
	$(PYTHON) svc_par.py 2 $(arg)

run_serv_central: stubs
	$(PYTHON) svc_cen.py $(arg)

run_cli_central: stubs
	$(PYTHON) cln_cen.py $(arg)

clean:
	$(RM) -r __pycache__ *.pyc rpcsvc_pb2.py rpcsvc_pb2_grpc.py