palavra = 'kennedy'
letras_acertadas = ['_','_','_','_','_','_','_']
acertou = False
limite_tentativas = len(palavra) + 6
tentativa = 1
enforcou = False

def mostrar_letras_acertadas():
    for letra in letras_acertadas:
        print(letra, end='')

print('tente adivinhar a palavra secreta')
while(not acertou and not enforcou):

    mostrar_letras_acertadas()

    print('')
    chute = input('digite uma letra: ')
    indice = 0
    for letra in palavra:
        if chute.upper == letra:
            letras_acertadas[indice] = letra
        indice = indice + 1

    if tentativa >= limite_tentativas:
        print('vocẽ perdeu :/ \nA palavra era:', palavra)
        enforcou = True

    if letras_acertadas.count('_') == 0:
        print('parabens, você acertou a palavra')
        mostrar_letras_acertadas()
        acertou = True

    tentativa = tentativa + 1

        # TABELA VERDADE
        # quero fazer um suco de banana e maçã
        # banana = true
        # maçã = true
        #          E          |      ou
        #  v v =  v           |   v  v =  v
        #  v f =  f           |   v  f =  v
        #  f v =  f           |   f  v =  v
        #  f f =  f           |   f  f =  f
        
