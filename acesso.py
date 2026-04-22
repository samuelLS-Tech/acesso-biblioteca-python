# acesso 
idade = int(input("Digite sua idade: "))
cracha = input("Possui cracha? (sim/não): "). lower () == "sim" 
nivel = int(input("Digite o nível de acesso (1, 2 ou 3):"))
horario = input("Está em horário de trabalho? (sim/não): "). lower () == 'sim'
bloqueado = input("Está bloqueado no sistema? (sim/não): "). lower () == "sim"

if bloqueado: 
    print("Acesso negado.")
elif idade < 16:
    print("Acesso negado.")

elif idade >= 16 and idade < 18: 
    if (cracha and horario):
        if nivel == 2 or nivel == 3:
            print("Acesso restrito.")
        else:
           print("Acesso negado.")
    else:
        print("Acesso liberado.")
else:
    if (cracha and horario) or nivel == 3:
        print("Acesso liberado.")
    else: 
        print("Acesso negado.")
