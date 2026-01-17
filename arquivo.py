import json

NOME_ARQUIVO = "musicas.json"


def salvar_musicas(lista):
    with open(NOME_ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, ensure_ascii=False, indent=4)

    print(f"Músicas salvas com sucesso em {NOME_ARQUIVO}!")


def carregar_musicas():
    try:
        with open(NOME_ARQUIVO, "r", encoding="utf-8") as arquivo:
            lista = json.load(arquivo)

        print(f"Músicas carregadas com sucesso de {NOME_ARQUIVO}!")
        return lista

    except FileNotFoundError:
        print("Nenhum arquivo encontrado. Começando com lista vazia.")
        return []

    except json.JSONDecodeError:
        print("O arquivo está vazio ou corrompido. Começando com lista vazia.")
        return []
