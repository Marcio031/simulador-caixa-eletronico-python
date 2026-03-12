
print("\tCAIXA ELETRONICO") 
print()

contas = {
    "marco": {"senha": 11111, "saldo": 500},
    "paulo": {"senha": 22222, "saldo": 15000},
    "senna": {"senha": 33333, "saldo": 100000}
}

##
def caixa_eletronico():
 senha = int(input("Senha: "))
 usuario_log = None

 for usuario in contas:
        if contas[usuario]["senha"] == senha:
            usuario_log = usuario
            break

 if not usuario_log:
        print("Senha inválida")
        return
 
 if usuario_log:
  saldo_user= contas[usuario_log]["saldo"]
  print(f"Bem-vindo, {usuario_log}")
  print(f"Seu saldo é R${saldo_user}")

  notas_sacadas=int(input("Digite o valor desejado: R$"))
  if notas_sacadas % 10 != 0 or notas_sacadas <= 0:
    print("Valor inválido! Digite um valor múltiplo de 10.")
    return
  if notas_sacadas >5000:
    print("Valor maior do o que permitido ")
    return
  if notas_sacadas > saldo_user:
    print("Valor maior do o que permitido ")
    return
  notas_100= notas_sacadas//100
  resto=notas_sacadas%100

  notas_50= resto//50
  resto=resto%50

  notas_20= resto//20
  resto=resto%20

  notas_10= resto//10
  resto=resto%10

  print("\nNotas entregues:")
  print(f"R$100: {notas_100}")
  print(f"R$50 : {notas_50}")
  print(f"R$20 : {notas_20}")
  print(f"R$10 : {notas_10}")

  tot_notas= notas_100+notas_50+notas_20+notas_10
  contas[usuario_log]["saldo"]-=notas_sacadas
  print(f"O total de notas a receber e de: {tot_notas} notas")
  print(f"O seu saldo restante e de: R${contas[usuario_log]["saldo"]}")
 
while True:
    print("\tMENU")
    print("1 - Sacar")
    print("2 - Sair")

    opcoes = int(input("Escolha: "))

    if opcoes == 1:
        caixa_eletronico()
    elif opcoes == 2:
        print("OBRIGADO PELA CONFIANÇA")
        break
    else:
        print("Opção inválida!")

    sacar_novamete = input("voltar ao menu: ").lower()

    if sacar_novamete != "sim":
     print("OBRIGADO PELA A CONFIANÇA")
     break
