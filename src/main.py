from supabase_service import buscar_contatos
from zapi_service import enviar_mensagem

contatos = buscar_contatos()

for contato in contatos:

    nome = contato["nome"]
    telefone = contato["telefone"]

    mensagem = f"Olá, {nome} tudo bem com você?"

    try:

        resposta = enviar_mensagem(
            telefone,
            mensagem
        )

        if resposta.status_code == 200:

            print(
                f"[OK] Mensagem enviada para {nome}"
            )

        else:

            print(
                f"[ERRO] {nome} | "
                f"Status: {resposta.status_code}"
            )

            print(
                f"Resposta da API: "
                f"{resposta.text}"
            )

    except Exception as erro:

        print(
            f"[EXCEPTION] {nome} | "
            f"Erro: {erro}"
        )