def gerar_cabecalho(titulo, largura=60):
    linha = "=" * largura
    titulo_centralizado = titulo.center(largura)

    return f"\n{linha}\n{titulo_centralizado}\n{linha}"

def gerar_relatorio_simples(vendas, **opcoes):
    titulo = opcoes.get('titulo', 'Relatório de Vendas')
    mostrar_detalhes = opcoes.get('mostrar_detalhes', True)
    limite = opcoes.get('limite', 5)

    from src.calculos import calcular_total, calcular_media

    relatorio = []
    relatorio.append(gerar_cabecalho(titulo))

    total_vendas = len(vendas)
    valor_total = calcular_total(vendas)
    valor_medio = calcular_media(vendas, formato="monetario")

    relatorio.append(f"TOTAL DE VENDAS: {total_vendas}")
    relatorio.append(f"VALOR TOTAL: R$ {valor_total:,.2f}")
    relatorio.append(f"VALOR MÉDIO: {valor_medio}")
    relatorio.append("-" * 40)

    if mostrar_detalhes and vendas:
        relatorio.append("\n ÚLTIMAS VENDAS:")
        for i, venda in enumerate(vendas[:limite], 1):
            produto = venda.get('produto', 'Desconhecido')
            quantidade = venda.get('quantidade', 0)
            preco = venda.get('preco', 0)
            total = quantidade * preco

            linha = f"   {i}. {produto:20} "
            linha += f"{quantidade:3} x R$ {preco:7.2f} "
            linha += f"= R$ {total:8.2f}"
            relatorio.append(linha)

        if len(vendas) > limite:
            relatorio.append(f"  ... e mais {len(vendas) - limite} vendas")
        
        return "\n".join(relatorio)
    
def exportar_relatorio(vendas, caminho="relatorio.txt", **kwargs):
    try:
        relatorio = gerar_relatorio_simples(vendas, **kwargs)

        with open(caminho, 'w', encoding='utf-8') as arquivo:
            arquivo.write(relatorio)
            arquivo.write(f"\n\nGerado em: {__import__('datetime').datetime.now()}")
            print(f"Relatório exportado: {caminho}")
            return True
        
    except Exception as e:
        print(f"Erro ao exportar: {e}")
        return False
    
def comparar_periodos(vendas_periodo1, vendas_periodo2, nome_periodo1="Período 1", nome_periodo2="Período 2"):
    from src.calculos import calcular_total, calcular_media

    total1 = calcular_total(vendas_periodo1)
    total2 = calcular_total(vendas_periodo2)

    media1 = calcular_media(vendas_periodo1)
    media2 = calcular_media(vendas_periodo2)

    variacao = ((total2 - total1) / total1 * 100) if total1 > 0 else 0

    relatorio = []
    relatorio.append(gerar_cabecalho("ANÁLISE COMPARATIVA"))

    relatorio.append(f"\n {nome_periodo1}:")
    relatorio.append(f"   Vendas: {len(vendas_periodo1)}")
    relatorio.append(f"   Total: R$ {total1:,.2f}")
    relatorio.append(f"   Média: R$ {media1:,.2f}")

    relatorio.append(f"\n {nome_periodo2}")
    relatorio.append(f"   Vendas: {len(vendas_periodo2)}")
    relatorio.append(f"   Total: R$ {total2:,.2f}")
    relatorio.append(f"   Média: R$ {media1:,.2f}")

    relatorio.append("\n COMPARAÇÃO:")
    relatorio.append(f"   Variação total: {variacao:+.1f}%")
    relatorio.append(f"   Diferança média: R$ {media2 - media1:+,.2f}")

    return "\n".join(relatorio)