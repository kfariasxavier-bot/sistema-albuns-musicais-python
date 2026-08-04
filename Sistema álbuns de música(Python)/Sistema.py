import json

import datetime

import os

CAMINHO = os.path.join(os.path.dirname(__file__), "Álbuns salvos.json")

def encontrar_album(valor_busca, lista, campo="nome"):
    valor_busca = valor_busca.upper()

    encontrados = []

    for album in lista:
        if album[campo].upper() == valor_busca:
            encontrados.append(album)

    if len(encontrados) == 0:
        print("Álbum não encontrado.")
        return None

    return encontrados



def adicionar_album(numero, lista):

    if numero <= 0:
        print("Por favor digite um número válido.")
    else:
        for i in range(numero):
            cadastro_albuns = {
                "nome": input("Digite o nome do álbum: "),
                "artista": input("Digite o nome do artista: "),
                "genero": input("Digite o gênero musical do álbum: "),
                "escutado": False,
                "historico": None,
                "nota": 0
            }
            lista.append(cadastro_albuns)
        print("O álbum foi salvo com sucesso.")
    return None


def mostrar_album(lista):
    for albuns_salvos in lista:
        print()

        for chave, valor in albuns_salvos.items():

            if chave == "escutado" and valor == False:
                valor = "Não"

            elif chave == "escutado" and valor == True:
                valor = "Já escutado."

            elif chave == "historico":
                chave = "Histórico"

            elif chave == "genero":
                chave = "Gênero"

            elif chave == "nota" and valor == 0:
                valor = "Sem nota."

            print(f"{chave.capitalize()}: {valor}")

        print("-" * 40)




def listar_album(listas):
    if len(listas) == 0:
        print("Nenhum álbum salvo, por favor adicione algum álbum usando o comando ADD.")
    else:
        print("Detalhes dos álbuns: ")
        mostrar_album(listas)

def sobre():
    print("Este é um software para gerenciar álbuns de música que ainda quero escutar.")

def carregar_dados(arquivo):
    try:
        with open(arquivo, "r") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("O arquivo está corrompido ou vazio. \n Usando um arquivo vazio no lugar.")
        return []

def salvar_dados(lista):
    with open(CAMINHO, "w") as salvar_albuns:
        json.dump(lista, salvar_albuns, indent=4)



def status(lista):
    escutado = 0
    nao_escutado = 0
    for album in lista:
        if album["escutado"]:
            escutado += 1
        elif not album["escutado"]:
            nao_escutado += 1
    print(f"Você já ouviu {escutado} álbuns")
    print(f"Você tem {nao_escutado} álbuns para escutar")



def checar(lista):
    if len(lista) == 0:
        print("Nenhum álbum salvo.")
    else:
        while True:
            filtragem_check = input("O que gostaria de checar? (Digite por número) \n 1.Nome do álbum. \n 2.Nome do artista. \n 3.Gênero musical. \n 4.Sair \n ")
            filtragem_check = filtragem_check.lower()
            filtros_validos = ["1", "2", "3", "4"]
            if filtragem_check not in filtros_validos:
                print("Digite uma opção válida.")
            elif filtragem_check == "1":
                nome_do_album_check = input("Qual o nome do álbum que quer checar? ")
                mostrar_album_check = encontrar_album(nome_do_album_check, lista)
                if mostrar_album_check is not None:
                    mostrar_album(mostrar_album_check)
            elif filtragem_check == "2":
                nome_do_artista_check = input("Qual o nome do artista que quer checar? ")
                mostrar_artista_check = encontrar_album(nome_do_artista_check, lista, campo="artista")
                if mostrar_artista_check is not None:
                    mostrar_album(mostrar_artista_check)
            elif filtragem_check == "3":
                genero_musical_check = input("Qual o gênero musical? ")
                mostrar_genero_check = encontrar_album(genero_musical_check, lista, campo="genero")
                if mostrar_genero_check is not None:
                    mostrar_album(mostrar_genero_check)
            elif filtragem_check == "4":
                break



lis = carregar_dados(CAMINHO)









while True:
    comando = input("Digite um comando: ")
    comando = comando.upper()
    if comando == "ABOUT":
        sobre()

    elif comando == "QUIT":
        print("Você está saindo do software...")
        print("Até logo!")
        break
    elif comando == "ADD":
        while True:
            try:
                num_albuns = int(input("Quantos álbuns gostaria de adicionar? "))
                adicionar_album(num_albuns, lis)
                break
            except ValueError:
                print("Valor inválido, por favor digite um número válido.")
        salvar_dados(lis)

    elif comando == "LIST":
        listar_album(lis)

    elif comando == "UPDATE":
            album_att = input("Digite o nome do álbum que quer atualizar: ")
            album_att = album_att.upper()
            album = encontrar_album(album_att, lis)

            if album is None:
                continue

            album = album[0]
            att = input(f"O que gostaria de atualizar? ")
            att = att.lower()
            campos_validos = ["nome", "escutado", "artista", "genero"]
            if att.lower() not in campos_validos:
                print("Digite algo válido.")
            elif att.lower() == "nome":
                novo_nome = input("Qual o novo nome? ")
                album["nome"] = novo_nome
            elif att.lower() == "artista":
                novo_artista = input("Qual o novo artista? ")
                album["artista"] = novo_artista
            elif att.lower() == "genero":
                novo_genero = input("Qual o novo gênero? ")
                album["genero"] = novo_genero
            elif att == "escutado":
                conclusao = input("Você terminou de ouvir o álbum? ")
                conclusao = conclusao.upper()
                if conclusao == "SIM":
                    album["escutado"] = True
                    while True:
                        try:
                            nota = float(input("Digite uma nota de 0.5 a 10: "))

                            if 0.5 <= nota <= 10:
                                album["nota"] = nota
                                break

                            print("Digite uma nota válida.")

                        except ValueError:
                            print("Digite apenas números.")
                    album["nota"] = nota
            else:
                continue

            data_att = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            album["historico"] = data_att


    elif comando == "DELETE":
        dele_album = input("Qual álbum deseja apagar? ")
        dele_album = dele_album.upper()
        apagar_album = encontrar_album(dele_album, lis)
        if apagar_album is None:
            continue
        album = apagar_album[0]
        apagar = input("Você tem certeza que deseja apagar? ")
        if apagar.lower() == "sim":
                    lis.remove(album)
                    print("O álbum foi apagado.")
        else:
            continue


    elif comando == "STATS":
        status(lis)


    elif comando == "CHECK":
        checar(lis)



    else:
        print("Por favor digite um comando válido.")


