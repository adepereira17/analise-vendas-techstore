import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.processamento import carregar_dados, filtrar_vendas, exibir_resumo_processamento
from src.calculos import calcular_total, calcular_media, calcular_estatisticas, analisar_produto
from src.relatorios import gerar_relatorio_simples, exportar_relatorio, comparar_periodos

DADOS_CARREGADOS = []
ARQUIVO_ATUAL = ""

def exibir_menu():
    print("\n" + "="*60)
    print("SISTEMA DE ANÁLISE DE VENDAS - TECHSTORE")
    print("="*60)
    print("\n1. Carregar dados de vendas")
    print("2. Gerar relatório simples")
    print("3. Calcular estatísticas")
    print("4. Analisar produto específico")
    print("5. Comparar períodos")
    print("6. Exportar relatório")
    print("7. Filtrar vendas")
    print("8. Mostrar resumo do sistema")
    print("9. Demonstrar conceitos aprendidos")
    print("0. Sair")
    print("-"*60)

def carregar_dados_interativo():
    global DADOS_CARREGADOS, ARQUIVO_ATUAL

    caminho = "./data/vendas.json"

    if os.path.exists(caminho):
        DADOS_CARREGADOS = carregar_dados(caminho)
        ARQUIVO_ATUAL = caminho
    else:
        print("Arquivo padrão não encontrado. Usando dados de exemplo...")
        DADOS_CARREGADOS = [
            {"id": 1, "produto": "Notebook", "quantidade": 2, "preco": 3500.00, "data": "2024-01-15"},
            {"id": 2, "produto": "Mouse", "quantidade": 5, "preco": 89.90, "data": "2024-01-15"},
            {"id": 3, "produto": "Teclado", "quantidade": 3, "preco": 149.90, "data": "2024-01-16"}
        ]
        ARQUIVO_ATUAL = "dados_exemplos"

        if DADOS_CARREGADOS:
            exibir_resumo_processamento(DADOS_CARREGADOS)

def demonstrar_conceitos():
    print("\n" + "="*60)
    print("DEMONSTRAÇÃO DOS CONCEITOS DO MÓDULO IV")
    print("="*60)

    print("\n1. FUNÇÕES COM E SEM RETORNO:")
    print("   - calcular_total() -> retorna float")
    print("   - exibir_resumo_processamento() -> sem retorno")

    print("\n2. PARÂMETROS E ARGUMENTOS")
    print("   - calcular_media(vendas, formato='monetario')")
    print("   - Parâmetro: 'formato' na definição")
    print("   - Argumento: 'monetario' na chamada")

    print("\n3. ESCOPO DE VARIÁVEIS:")
    print("   - Global: DADOS_CARREGADOS (acessível em todas funções)")
    print("   - Local: 'caminho' dentro de carregar_dados_interativo()")

    print("\n4. PARÂMETROS *args:")
    print("   - filtrar_vendas(vendas, *criterios)")
    print("   - Aceita número variável de funções de filtro")

    print("\n5. PARÂMETROS **kwargs:")
    print("   - gerar_relatorio_simples (vendas, titulo='Meu Relatório', limite=10)")
    print("   - Opções flexíveis como argumentos nomeados")

    print("\n6. VALORES PADRÃO:")
    print("   - calcular_media(vendas, formato='decimal', casas_decimais=2)")
    print("   - Parâmetros opcionais com valores pré-definidos")

    print("\n7. FUNÇÕES LAMBDA:")
    print("   - Uso em filtrar_vendas() para operações simples de filtro")
    print("   - Sintaxe: lambda x: x > 100")

    print("\n MÓDULOS E PACOTES:")
    print("   - Pacote: src/ (com __init__.py)")
    print("   - Módulos: processamento.py, calculos.py, relatorios.py")
    print("   - Importação: from src.calculos import calcular_total")

    input("\nPressione Enter para continuar...")

def main():
    print("Iniciando Sistema de Análise de Vendas TechStore...")
    print(f"Versão do sistema: {__import__('src').__version__}")

    while True:
        exibir_menu()

        try:
            opcao = input("\nEscolha uma opção (0-9): ").strip()

            if(opcao == "0"):
                print("\nEncerrando sistema. Até logo!")
                break
            
            elif opcao == "1":
                carregar_dados_interativo()
            
            elif opcao == "2":
                if not DADOS_CARREGADOS:
                    print("Carregue os dados primeiro (opção 1)")
                    continue

                relatorio = gerar_relatorio_simples(
                    DADOS_CARREGADOS,
                    titulo="Relatório Completo TechStore",
                    mostrar_detalhes=True,
                    limite=10
                )
                print(relatorio)
            
            elif opcao == "3":
                if not DADOS_CARREGADOS:
                    print("Carregue os dados primeiro (opção 1)")
                    continue

                valores = [v['quantidade'] * v['preco'] for v in DADOS_CARREGADOS]

                estatisticas = calcular_estatisticas(*valores, incluir_zeros=True, arredondar=2, observacao="Cálculo completo")

                print("\nESTATÍSTICA DAS VENDAS")
                print("-"*40)
                for chave, valor in estatisticas.items():
                    if chave in ['soma', 'media', 'maximo', 'minimo']:
                        print(f"{chave.title():10}: R$ {valor:,.2f}")
                    else:
                        print(f"{chave.title():10}: {valor}")
            
            elif opcao == "4":
                if not DADOS_CARREGADOS:
                    print("Carregue os dados primeiro (opção 1)")
                    continue

                produto = input("Digite o nome do produto (ou Enter para todos):").strip()

                if produto:
                    analise = analisar_produto(DADOS_CARREGADOS, produto=produto)
                    titulo = f"Análise do produto: {produto}"
                else:
                    analise = analisar_produto(DADOS_CARREGADOS)
                    titulo = "Análise de todos os produtos"
                
                print(f"\n{titulo}")
                print("-"*60)
                print(f"{'Produto':<25} {'Vendas':<8} {'Qtd Total':<12} {'Valor Total':<12}")
                print("-"*60)

                for produto, dados in analise.items():
                    print(f"{produto:<25} {dados['vendas']:<8} {dados['quantidade_total']:<12} R$ {dados['valor_total']:<10.2f}")
            
            elif opcao == "5":
                if not DADOS_CARREGADOS:
                    print("Carregue os dados primeiro (opção 1)")
                    continue
                
                meio = len(DADOS_CARREGADOS) // 2
                periodo1 = DADOS_CARREGADOS[:meio]
                periodo2 = DADOS_CARREGADOS[meio:]

                comparacao = comparar_periodos(periodo1, periodo2, nome_periodo1="Primeira Metade", nome_periodo2="Segunda Metade")
                print(comparacao)
            
            elif opcao == "6":
                if not DADOS_CARREGADOS:
                    print("Carregue os dados primeiro (opção 1)")
                    continue

                caminho = input("Caminho do arquivo (Enter para relatório.txt): ").strip()
                if not caminho:
                    caminho = "relatorio.txt"

                sucesso = exportar_relatorio(DADOS_CARREGADOS, caminho=caminho, titulo="Relatório Exportado TechStore")

                if sucesso:
                    print(f"Relatório salvo em: {os.path.abspath(caminho)}")
            
            elif opcao == "7":
                if not DADOS_CARREGADOS:
                    print("Carregue os dados primeiro (opção 1)")
                    continue

                print("\n FILTRAR VENDAS")
                print("1. Por valor mínimo")
                print("2. Por produto")
                print("3. Por quantidade mínima")

                sub_opcao = input("Escolha tipo de filtro: ").strip()

                if sub_opcao == "1":
                    minimo = float(input("Valor mínimo por venda: "))
                    criterio = lambda v: v['quantidade'] * v['preco'] >= minimo
                    vendas_filtradas = filtrar_vendas(DADOS_CARREGADOS, criterio)
                
                elif sub_opcao == "2":
                    produto = input("Nome do produto: ").strip()
                    criterio = lambda v: v['produto'].lower() == produto.lower()
                    vendas_filtradas = filtrar_vendas(DADOS_CARREGADOS, criterio)

                elif sub_opcao == "3":
                    quantidade = int(input("Quantidade mínima: "))
                    criterio = lambda v: v['quantidade'] >= quantidade
                    vendas_filtradas = filtrar_vendas(DADOS_CARREGADOS, criterio)

                else:
                    print("Opção inválida!")
                    continue

                print(f"\nEncontradas {len(vendas_filtradas)} vendas")

                if vendas_filtradas:
                    print(gerar_relatorio_simples(vendas_filtradas, titulo="Vendas Filtradas"))

            elif opcao == "8":
                print(f"\nRESUMO DO SITEMA:")
                print(f"Arquivo carregado: {ARQUIVO_ATUAL}")
                print(f"Total de registros: {len(DADOS_CARREGADOS)}")

                if DADOS_CARREGADOS:
                    print(f"Valor total: R$ {calcular_total(DADOS_CARREGADOS):,.2f}")
                    print(f"Valor médio: {calcular_media(DADOS_CARREGADOS, formato='monetario')}")
            
            elif opcao == "9":
                demonstrar_conceitos()

            else:
                print("Opção inválida! Escolha de 0 a 9.")
    
        except ValueError as e:
            print(f"Erro de valor: {e}")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    main()