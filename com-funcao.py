# "Você suportara o sol ardente, até que a palida alvorada rompa..." -phainom (Honkai star rail)
alunos = []

def menu_opcoes():
    
    print("Sistema do presidio")
    print("1- Cadastrar prisioneiro")
    print("2- Listar prisioneiros")
    print("3- Sair")
    print("4- ver total de alunos registrados")

def cd_alunos():
    nome = input("digite o nome do prisio- aluno, aluno: ")
    nota1 = float(input("digite a primeira nota: "))
    nota2 = float(input("digite a segunda nota: "))

    media = (nota1 + nota2) / 2

    if media >= 7:
                situacao = "Aprovado"
    else:
        situacao = "Olha pra você, quem sempre conta vantagem, saia daqui e não volte nunca mais!"

    alunos.append(f"{nome} - {situacao}")
    print(f"aluno cadastrado")

def list_alunos():
    if len(alunos) > 0:
        for aluno in alunos:
            print(aluno)
    else:
        print("não tem nada aqui")

def total_alunos():
    if len(alunos) > 0:
        print(total)
    else:
         print("Você não registrou nenhum aluno")

while True:

    menu_opcoes()

    total = len(alunos)

    opcao = input("Escolha uma opção: ")

    match opcao:
        case "1":cd_alunos()

        case "2":list_alunos()
            
        case "3":
            print("Okay")
            break
        
        case "4":total_alunos()
        case _:
            print("TFXUJYFDCUXGQUKFVCEQGIOXDNQEUOGBXCIOQBVIYUXCVBQUEXCVGYHQVGXCIOUVQYICXVLUI.QVBCYQVYUXVGYHQVYTXCYEQVDXYHQVQGXCUIGQIKXCBHQBGKCBUQVKXVBXCQVUYXGVUYGUISGBXIUGXQLUIGVXUCQ")
            print("====ERROR====")
            break