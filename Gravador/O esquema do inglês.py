import random
q = 0 
eps = ('-' *5)
ing = ['Hig','Any','Travel','Anymore','Ordinary','Rubber']
trad = ['ALTURA','QUALQUER','VIAJAR','ATUALMENTE','COMUM','BORRACHA']
while True:
    num = len(ing)
    numa = random.randint(0,num-1)
    print (f'{eps}{ing[numa]}{eps}')
    res = str(input('Qual é a resposta ')).upper()
    if res == trad[numa]:
        print ('Você acertou')
        q += 1 
        print (f'Você esta com {q} vitória(s) consecutivas')
    else:
        print(f'Você errou e teve um total de {q} vitória(s)')
        print (f'A resposta é {trad[numa]}')
        q = 0 
        