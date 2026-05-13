import json
import os

# Nome do arquivo onde os dados serão salvos
ARQUIVO_DADOS = "hospedes.json"

def carregar_dados():
    """Lê o arquivo JSON e carrega na lista de hóspedes."""
    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def salvar_dados():
    """Salva a lista atual de hóspedes no arquivo JSON."""
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
        json.dump(hospedes, f, indent=4, ensure_ascii=False)

# Inicializa a lista carregando os dados do arquivo
hospedes = carregar_dados()

def mostrar_menu():
    print("\n===== POUSADA SÃO GONÇALO - SISTEMA DIGITAL =====")
    print("1. Cadastrar hóspede")
    print("2. Listar hóspedes")
    print("3. Alterar dados")
    print("4. Excluir hóspede")
    print("5. Sair")

def label_para_exibir(chave):
    return chave.replace('_', ' ').title()

def cadastrar_hospede():
    print("\n--- Novo Cadastro ---")
    hospede = {
        "nome": input("Nome completo: ").strip(),
        "cpf": input("CPF: ").strip(),
        "telefone": input("Telefone: ").strip(),
        "cidade": input("Cidade/UF: ").strip(),
        "email": input("E-mail: ").strip()
        # Adicione outros campos se desejar, seguindo este padrão
    }
    hospedes.append(hospede)
    salvar_dados() # MÁGICA: Salva no arquivo imediatamente
    print(f"\n✔ Hóspede '{hospede['nome']}' salvo com sucesso!")

def listar_hospedes():
    if not hospedes:
        print("\n[!] Nenhum hóspede no sistema.")
        return
    print("\n=== Relatório de Hóspedes Registrados ===")
    for i, h in enumerate(hospedes, start=1):
        print(f"{i}. {h['nome']} | CPF: {h['cpf']} | Tel: {h['telefone']}")

def excluir_hospede():
    listar_hospedes()
    if not hospedes: return
    try:
        idx = int(input("\nNúmero para excluir: ")) - 1
        removido = hospedes.pop(idx)
        salvar_dados() # Atualiza o arquivo após excluir
        print(f"✔ '{removido['nome']}' removido.")
    except:
        print("Erro na seleção.")

# Loop Principal
while True:
    mostrar_menu()
    op = input("Escolha: ")
    if op == "1": cadastrar_hospede()
    elif op == "2": listar_hospedes()
    elif op == "4": excluir_hospede()
    elif op == "5": 
        print("Sistema encerrado."); break
    else: print("Opção inválida.")