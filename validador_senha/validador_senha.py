print(""" A senha será considerada forte se:

tiver pelo menos 8 caracteres

tiver 1 letra maiúscula

tiver 1 número

tiver 1 caractere especial (ex: @, #, $, %) """)

senha = input('Digite sua senha: ')

pelo_menos_oito = len(senha) >= 8
tem_maiusculo = any(c.isupper() for c in senha)
tem_numero = any(c.isdigit() for c in senha)
caracteres_especiais = "!@#$%&*()-_=+[]{};:,.<>?/|"
tem_especial = any(c in caracteres_especiais for c in senha)

if pelo_menos_oito and tem_numero and tem_maiusculo and  tem_especial:
    print('SENHA FORTE!')

elif pelo_menos_oito and tem_numero and tem_maiusculo:
    print('SENHA MÉDIA!')

elif pelo_menos_oito and tem_numero:
    print('SENHA FRACA!')

else:
    print('SENHA MUITO FRACA! USE NO MÍNIMO 8 CARACTERES, LETRAS MAISCÚLAS, NÚMEROS E CARACTERES ESPECIAIS!')
