
# ======================================== 
#       AMANHA TEREMOS AULA! 
# Logica de Programacao com Python 
# ======================================== 

# Informações da Turma e Instituição 
IES = "Centro De Computação Senac" 
UNIDADE = "Chapada" 
CODIGO_TURMA = "ADS1P-2026" 
PERIODO = "Primeiro Período" 
TURNO = "Noturno" 
HORARIO_AULA = "18:30 - 22:00" 
QUANTIDADE_ALUNOS = 37 # Aproximadamente

# Conteúdos e Cronograma da Aula (usando uma lista de dicionários para melhor organização) 
conteudos_cronograma = [ 
    {"conteudo": "Introdução ao Python", "horario_inicio": "18:30"}, 
    {"conteudo": "Estruturas de Repetição", "horario_inicio": "19:10"}, 
    {"conteudo": "Vetores (Listas)", "horario_inicio": "19:50"}, 
    {"conteudo": "Matrizes", "horario_inicio": "20:40"}, 
    {"conteudo": "Resolução de Problemas", "horario_inicio": "21:20"}, 
] 

print("=" * 40) 
print(f"{'AMANHA TEREMOS AULA!':^40}") 
print(f"{'Lógica de Programação com Python':^40}") 
print("=" * 40) 
print() 

# Exibindo informações da Turma e Instituição 
print("Informações da Turma:") 
print(f"IES: {IES} - Unidade: {UNIDADE}") 
print(f"Turma: {CODIGO_TURMA} | Período: {PERIODO}") 
print(f"Turno: {TURNO} | Horário de Aula: {HORARIO_AULA}") 
print(f"Quantidade de Alunos: {QUANTIDADE_ALUNOS}") 
print() 

print("Conteúdos da aula:") 
for i, item in enumerate(conteudos_cronograma): 
    print(f"{i + 1} - {item['conteudo']}") 

print() 
print("Cronograma Detalhado:") 
for item in conteudos_cronograma: 
    print(f"Conteúdo: {item['conteudo']:<25} | Horário: {item['horario_inicio']}") 

print() 
print("Mensagem para a turma:") 
for _ in range(1): # Usando _ pois a variável de iteração não é usada 
    print("Amanhã teremos aula! Preparem-se para programar!")