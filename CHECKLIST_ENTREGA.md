# CHECKLIST DE ENTREGA - TP2 RPC com gRPC

## ✅ Requisitos Funcionais

### Parte 1: Servidor de Pares
- [x] Insert: retorna 0 (sucesso) ou -1 (já existe)
- [x] Query: retorna valor ou string vazio
- [x] Activate: modo 1 retorna 0
- [x] Terminate: retorna contagem de chaves e encerra

### Parte 2: Servidor Centralizado
- [x] Register: registra chaves associadas a servidor
- [x] Map: localiza servidor que contém chave
- [x] Terminate: retorna contagem de chaves registradas

### Servidor de Pares Modo 2
- [x] Activate: conecta ao servidor central e registra chaves

## ✅ Requisitos Não-Funcionais

### Linguagem
- [x] Python 3 (sem bibliotecas extras além de grpcio, grpcio-tools)

### Nomes e Execução
- [x] svc_par.py: servidor de pares
- [x] cln_par.py: cliente Parte 1
- [x] svc_cen.py: servidor centralizado
- [x] cln_cen.py: cliente Parte 2
- [x] Makefile com todos os targets especificados

### Formato de Saída
- [x] Insert/Query: formato correto
- [x] Ativação: valor inteiro
- [x] Término: contagem de chaves
- [x] Cliente central: "service_id:valor" ou vazio
- [x] Nenhuma mensagem na stdout durante execução normal

### Robustez
- [x] Linhas inválidas/vazias ignoradas
- [x] Tratamento de exceções
- [x] Thread-safe
- [x] Suporte multi-máquina (FQDN)

### Documentação
- [x] Código comentado (especialmente sem relatório)
- [x] Relatório incluído (RELATORIO.md)

## ✅ Testes Realizados

- [x] Inserção simples
- [x] Consulta de chave existente/inexistente
- [x] Tentativa de inserir chave duplicada (-1)
- [x] Chaves negativas/zero (rejeitadas)
- [x] Valores grandes
- [x] Término de servidor
- [x] Registro centralizado
- [x] Consulta multi-nível
- [x] Colisão de chaves (último vence)
- [x] Linhas vazias e inválidas ignoradas

## 📦 Arquivos de Entrega

```
svc_par.py              - Servidor de pares (Partes 1 e 2)
cln_par.py              - Cliente Parte 1
svc_cen.py              - Servidor centralizado
cln_cen.py              - Cliente Parte 2
rpcsvc.proto            - Definição de protocolo
rpc_utils.py            - Utilitários
requirements.txt        - Dependências
Makefile                - Instruções de build
RELATORIO.md            - Documentação do projeto
```

## 🚀 Como Usar

```bash
# Build
make stubs

# Executar Parte 1
make run_serv_pares_1 arg=5555
make run_cli_pares arg=localhost:5555

# Executar Parte 2
make run_serv_central arg=6666
make run_serv_pares_2 arg=5555
make run_cli_central arg=localhost:6666
```

## ✅ PROJETO ENTREGÁVEL: SIM
