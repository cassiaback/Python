palavras = ['python', 'java', 'c', 'javascript', 'go']
palavras_grandes = []
palavras_pequenas = []

for palavras in palavras:
    if len (palavras) > 4:
        palavras_grandes.append(palavras)
    else:
        palavras_pequenas.append(palavras)

print('Palavras grandes:', palavras_grandes)
print('Palavras pequenas:', palavras_pequenas)