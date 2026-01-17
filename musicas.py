def cadastrar_musica(lista):
    print("\n Cadastro de uma nova música.")

    titulo = input("Título da música: ")
    artista = input("Artista: ")
    emocao = input("O que você sente ao ouvir? ")
    fase = input("Que fase da sua vida ela representa? ")

    musica = {
        "titulo": titulo,
        "artista": artista,
        "emocao": emocao,
        "fase": fase
    }

    lista.append(musica)
    print("Música adicionada à sua constelação.")


def mostrar_constelacao(lista):
    print("Sua constelação de músicas:")

    if len(lista) == 0:
        print("Não foram adicionadas músicas na sua constelação.")
        return

    for musica in lista:
        print("-------------------")
        print("Título:", musica["titulo"])
        print("Artista:", musica["artista"])
        print("Emoção:", musica["emocao"])
        print("Fase da vida:", musica["fase"])


def buscar_por_artista(lista):
    if len(lista) == 0:
        print("Não foram adicionadas músicas na sua constelação.")
        return

    artista_procurado = input("Digite o nome do artista: ")

    encontrou = False

    for musica in lista:
        if musica["artista"] == artista_procurado:
            print(musica["titulo"])
            encontrou = True

    if not encontrou:
        print("Nenhuma música desse artista foi encontrada.")


def buscar_por_emocao(lista):
    if len(lista) == 0:
        print("Não foram adicionadas músicas na sua constelação.")
        return

    emocao_procurada = input("Por qual emoção você quer procurar? ")

    encontrou = False

    for musica in lista:
        if musica["emocao"] == emocao_procurada:
            print(musica["titulo"])
            encontrou = True

    if not encontrou:
        print("Emoção não encontrada.")


def buscar_por_fase(lista):
    if len(lista) == 0:
        print("Não foram adicionadas músicas na sua constelação.")
        return

    fase_procurada = input("Para que fase da vida essa música te leva? ")

    encontrou = False

    for musica in lista:
        if musica["fase"] == fase_procurada:
            print(musica["titulo"])
            encontrou = True

    if not encontrou:
        print("Essa fase não foi citada anteriormente.")
