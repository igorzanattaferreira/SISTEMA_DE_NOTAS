alunos = {}

def adicionar_aluno(nome, nota):
    alunos[nome] = nota
    print(f"O {nome} adicionado com nota {nota: .1f}.")

def listar_alunos():
    if not alunos: 
        print("Nenhum aluno cadastrado.")
        return
    print("\n --- Lista de Alunos ---")
    for nome, nota in alunos.items():
        status = "Aprovado" if nota >= 6 else "Reprovado"
        print(f"{nome}: {nota} - {status}")

def media_turma():
    if not alunos:
        print("Sem dados. ")
        return
    media = sum(alunos.values()) / len(alunos)
    print(f"\nA média da turma é: {media: .1f}")
    
def menu():
    while True:
        print("\n --- menu ---")
        print("1. Adicionar aluno")
        print("2. Listar alunos")
        print("3. Ver média da turma")
        print("4. Sair")
        
        opção = input("Escolha: ")
        
        if opção == '1':
            nome = input("Nome (0-10): ")
            nota = float(input("Nota (0-10): "))
            adicionar_aluno(nome, nota)
        elif opção == '2':
            listar_alunos()
        elif opção == '3':
            media_turma()
        elif opção == '0':
            print("Até mais! 🖖")
            break
        else:
            print("Opção inválida.")
menu()