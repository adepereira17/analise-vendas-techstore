import json

def carregar_dados(caminho_arquivo):
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
            print(f"Dados carregados: {len(dados)} registros.")
            return dados
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {caminho_arquivo}.")
        return []
    except json.JSONDecodeError:
        print("Erro ao decodificar JSON.")
        return []
    
def validar_venda(venda):
    campos_obrigatorios = ['id', 'produto', 'quantidade', 'preco']

    for campo in campos_obrigatorios:
        if campo not in venda:
            print(f"Campo faltando: {campo}!")
            return False 
        
    if venda['quantidate'] <= 0:
        return False
    
    if venda['preco'] <= 0:
        return False
    
    return True

def filtrar_vendas(vendas, *criterios):
    if not criterios:
        return vendas
    
    vendas_filtradas = vendas

    for criterio in criterios:
        filtro_simples = lambda v: criterio(v)
        vendas_filtradas = list(filter(filtro_simples, vendas_filtradas))

    return vendas_filtradas

def exibir_resumo_processamento(vendas):
    total_vendas = len(vendas)
    produtos_unicos = len(set(v['produto'] for v in vendas))

    print("\n" + "="*50)
    print("RESUMO DO PROCESSAMENTO")
    print("="*50)
    print(f"Total de vendas: {total_vendas}")
    print(f"Produtos diferentes: {produtos_unicos}")

    if vendas:
        datas = [v.get('data', 'N/A') for v in vendas]
        print(f"Período: {min(datas)} até {max(datas)}")
    
    print("="*50)