numero_alunos = int(input("Digite o número de alunos: "))
soma_media = 0

for i in range(numero_alunos):
    print(f"\nAluno {i + 1}")
    
    nome = input("Digite o nome do aluno: ")

    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))

    media = (nota1 + nota2 + nota3) / 3
    soma_media += media

    if media >= 7.0:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"


    print("\n--- Resultado do Aluno ---")
    print(f"Nome: {nome}")
    print(f"Notas: {nota1}, {nota2}, {nota3}")
    print(f"Média: {media:.2f}")
    print(f"Situação: {situacao}")
    
media_turma = soma_media / numero_alunos

print("\n=== RESULTADO FINAL DA TURMA ===")
print(f"Média geral da turma: {media_turma: .2f}")