# Relatório do Projeto TP2 - RPC com gRPC

## Visão Geral
Implementação de um sistema de armazenamento distribuído de pares (chave,valor) usando gRPC em Python.

## Componentes Implementados

### Parte 1: Servidor de Pares Independente
- **svc_par.py (modo 1)**: Servidor de pares autônomo
- **cln_par.py**: Cliente para Parte 1
- Operações: Insert, Query, Activate (retorna 0), Terminate

### Parte 2: Arquitetura Centralizada
- **svc_cen.py**: Servidor centralizado com diretório de mapeamento
- **cln_cen.py**: Cliente para Parte 2
- **svc_par.py (modo 2)**: Servidor de pares com registro automático

## Características Principais

### Validação de Requisitos
✅ Inserção: retorna 0 (sucesso) ou -1 (chave já existe)
✅ Consulta: retorna valor ou string vazio se não encontrado
✅ Limite de valor: máximo 4096 caracteres (validado)
✅ Chaves negativas/zero: rejeitadas com retorno -1
✅ Ativação: Modo 1 retorna 0; Modo 2 registra no servidor central
✅ Término: retorna contagem de chaves e encerra com sucesso
✅ Colisões: último registro sobrescreve (conforme especificação)
✅ Output: nenhuma mensagem indesejada durante execução normal
✅ Ignorância de linhas inválidas: implementada

### Tratamento Robusto
- Thread-safe com locks para operações de dicionário
- Tratamento adequado de exceções em comunicação RPC
- Delay na finalização para permitir resposta ao cliente
- Suporte a comunicação multi-máquina (usa FQDN para identificação)

## Makefile
Todos os targets especificados estão implementados:
- `clean`: remove arquivos intermediários
- `stubs`: gera código de stubs do gRPC
- `run_cli_pares`: executa cliente Parte 1
- `run_serv_pares_1`: executa servidor Parte 1 (modo 1)
- `run_serv_pares_2`: executa servidor Parte 2 (modo 2)
- `run_serv_central`: executa servidor centralizado
- `run_cli_central`: executa cliente Parte 2

## Testes Realizados
✅ Parte 1: insert, query, ativação, término
✅ Parte 2: registro centralizado, consulta multi-nível
✅ Edge cases: chaves negativas, colisões, valores grandes
✅ Robustez: linhas vazias e comandos inválidos
✅ Output: verificado ausência de mensagens indesejadas
