from musicas import (
    cadastrar_musica,
    mostrar_constelacao,
    buscar_por_artista,
    buscar_por_emocao,
    buscar_por_fase
)

from arquivo import salvar_musicas, carregar_musicas


constelacao = []

while True:
    print("\nMenu Constelação:")
    print("1 - Cadastrar música.")
    print("2 - Mostrar músicas.")
    print("3 - Buscar por artista.")
    print("4 - Buscar por Emoção.")
    print("5 - Buscar por Fase.")
    print("6 - Salvar músicas.")
    print("7 - Carregar músicas.")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_musica(constelacao)
        print("Música adicionada com sucesso!")

    elif opcao == "2":
        mostrar_constelacao(constelacao)

    elif opcao == "3":
        buscar_por_artista(constelacao)

    elif opcao == "4":
        buscar_por_emocao(constelacao)

    elif opcao == "5":
        buscar_por_fase(constelacao)

    elif opcao == "6":
        salvar_musicas(constelacao)

    elif opcao == "7":
        constelacao = carregar_musicas()

    elif opcao == "0":
        print("Encerrando...")
        break

    else:
        print("Opção inválida! Tente novamente.")
