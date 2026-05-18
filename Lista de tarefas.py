from datetime import datetime

tarefas = []

while True:
    print("-"*30)
    print("(1) Adicionar uma tarefa")
    print("(2) Ver tarefas")
    print("(3) Marcar tarefa concluida")
    print("(4) Sair")

    menu = int(input("Escolha uma opção "))

    hoje = datetime.now().date()

    if menu == 1:

        nome = input("Digite a tarefa: ")
        data = input("Digite a data da tarefa: ")

        nova_tarefa = {
            "nome": nome,
            "data": data,
            "status": "Pendente"
        }

        tarefas.append(nova_tarefa)



    elif menu == 2:
        print("\n===== TAREFAS =====")

        if not tarefas:
            print("Nenhuma tarefa cadastrada.")

        for i, tarefa in enumerate(tarefas, start=1):
            try:
                data_tarefa = datetime.strptime(tarefa['data'], "%d/%m/%Y").date()
                if tarefa['status'] == "Pendente" and data_tarefa < hoje:
                    status_atual = "Vencida"

                else:
                    status_atual = tarefa['status']

            except ValueError:

                status_atual = f"{tarefa['status']} (Data inválida! Use DD/MM/AAAA)"

            print(f"{i} - {tarefa['nome']}")
            print(f"Data: {tarefa['data']}")
            print(f"Status: {status_atual}")

            print("-" * 30)

    elif menu == 3:

            print("===== TAREFAS =====")
            if not tarefas:
                print("Nenhuma tarefa para concluir.")
                continue

            for i, tarefa in enumerate(tarefas, start=1):

                data_tarefa = datetime.strptime(tarefa['data'], "%d/%m/%Y").date()

                if tarefa['status'] == "Pendente" and data_tarefa < hoje:
                    status_atual = "Vencida"
                else:
                    status_atual = tarefa['status']

                print(f"{i} - {tarefa['nome']} ({tarefa['status']})")

            concluir = int(input("Digite o número da tarefa concluída: ")) - 1

            tarefas[concluir]["status"] = "Concluída"

            print("Tarefa concluída!")

    elif menu == 4:
        print("Saindo da tarefa")
        break
