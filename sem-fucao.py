# "Você suportara o sol ardente, até que a palida alvorada rompa..." -phainom (Honkai star rail)

alunos = []

while True:

    

    print("Sistema do presidio")
    print("1- Cadastrar prisioneiro")
    print("2- Listar prisioneiros")
    print("3- Sair")

    opcao = input("Escolha uma opção: ")

    match opcao:
        case "1":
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

        case "2":
            for aluno in alunos:
                print(aluno)
            
        case "3":
            print("Okay")
            break
        case _:
            print("TFXUJYFDCUXGQUKFVCEQGIOXDNQEUOGBXCIOQBVIYUXCVBQUEXCVGYHQVGXCIOUVQYICXVLUI.QVBCYQVYUXVGYHQVYTXCYEQVDXYHQVQGXCUIGQIKXCBHQBGKCBUQVKXVBXCQVUYXGVUYGUISGBXIUGXQLUIGVXUCQ")
            print("====ERROR====")
            break