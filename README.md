# B2BFlow Python Challenge

## Objetivo

Desenvolver uma aplicação Python capaz de:

* Ler contatos armazenados no Supabase.
* Personalizar mensagens utilizando o nome do contato.
* Enviar mensagens via Z-API para WhatsApp.

## Tecnologias Utilizadas

* Python 3.12
* Supabase
* Z-API
* Requests
* Python Dotenv

## Estrutura da Tabela

Tabela: contatos

Campos:

* id
* nome
* telefone

## Configuração

Crie um arquivo `.env` baseado no `.env.example`.

Exemplo:

SUPABASE_URL=
SUPABASE_KEY=

ZAPI_INSTANCE_ID=
ZAPI_TOKEN=
ZAPI_CLIENT_TOKEN=

## Instalação

```bash
pip install -r requirements.txt
```

## Execução

```bash
python src/main.py
```

## Resultado Esperado

O sistema consulta até 3 contatos cadastrados no Supabase e envia para cada um a mensagem:

Olá, <nome_contato> tudo bem com você?
