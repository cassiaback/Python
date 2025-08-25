alunos_notas = {
'cassia': [9.0, 7.5, 8.0, 9.5],
'geovana': [10.0, 8.5, 9.0, 7.0],
'clara': [4.0, 7.0, 8.5, 5.5],
'lisa': [7.5, 8.0, 6.5, 9.5]
}

for aluno, notas in alunos_notas.items():
    media = round(sum(notas)/len(notas))

    if media >= 7:
        print('\n ')
        print(f'Aluno {aluno} esta com média {media}, notas: {notas} \n                   APROVADO')

    elif media >4 or media <7:
        print(' ')
        print(f'Aluno {aluno} esta com média {media}, notas: {notas} \n                  RECUPERAÇÃO')

    else:
        print(' ')
        print(f'Aluno {aluno} está com média {media}, notas: {notas} \n                    REPROVADO')
print('\n ')