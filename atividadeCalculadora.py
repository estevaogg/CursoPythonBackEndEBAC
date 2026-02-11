def calculadora(valor1, valor2):
    operacoes = ["Soma", "Subtração", "Divisão", "Multiplicação"]
    funcoes = [lambda a, b: a + b, lambda a, b: a - b, lambda a, b: a / b, lambda a, b: a * b]

    menu = [f"{i + 1} - {nome}" for i, nome in enumerate(operacoes)]

    for opcao in menu:
        print(opcao)

    try:
        escolha = int(input("Qual operação realizar: "))

        if escolha >= 1 and escolha <= len(menu):
            try:
                resultado = funcoes[escolha - 1](valor1, valor2)
                print(f"Resultado: {resultado}")
            except ZeroDivisionError:
                print("Erro: divisão por zero não é permitida.")
        else:
            print("Opção inválida.")

    except ValueError:
        print("Digite um número válido.")


def pedir_numeros():
    while True:
        try:
            valor1 = int(input("Digite o primeiro número: "))
            valor2 = int(input("Digite o segundo número: "))
        except ValueError:
            print("Isso não é permitido, por favor insira novamente.")
            continue

        calculadora(valor1, valor2)

        continuar = input("Deseja fazer outro cálculo? (S/N): ").lower()
        if continuar != "s":
            print("Acabou a execução.")
            break


pedir_numeros()
