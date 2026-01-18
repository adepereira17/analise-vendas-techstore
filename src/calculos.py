def calcular_total(vendas):
    total = 0

    for venda in vendas:
        if 'quantidade' in venda and 'preco' in venda:
            total += venda['quantidade'] * venda['preco']

    return total

def calcular_media(vendas, formato="decimal", casas_decimais=2):
    if not vendas:
        return 0
    
    total = calcular_total(vendas)
    media = total / len(vendas)

    if formato == "monetario":
        return f"R$ {media:,.{casas_decimais}f}"
    elif formato == "inteiro":
        return int(round(media, 0))
    else:
        return round(media, casas_decimais)
    
def calcular_estatisticas(*valores, **opcoes):
    if not valores:
        return {}
    
    incluir_zeros = opcoes.get('incluir_zero', True)
    arredondar = opcoes.get('arredondar', 2)

    if not incluir_zeros:
        valores = [v for v in valores if v != 0]

    if not valores:
        return {}
    
    estatisticas = {
        'quantidade': len(valores),
        'soma': sum(valores),
        'media': sum(valores) / len(valores),
        'maximo': max(valores),
        'minimo': min(valores)
    }

    if arredondar:
        for key in ['soma', 'media', 'maximo', 'minimo']:
            estatisticas[key] = round(estatisticas[key], arredondar)

    for key, value in opcoes.items():
        if key not in ['incluir_zeros', 'arredondar']:
            estatisticas[f"extra_{key}"] = value

    return estatisticas

def analisar_produto(vendas, produto=None):
    analise = {}

    for venda in vendas:
        nome_produto = venda.get('produto', 'Desconhecido')

        if produto and nome_produto != produto:
            continue

        if nome_produto not in analise:
            analise[nome_produto] = {
                'quantidade_total': 0,
                'valor_total': 0,
                'vendas': 0
            }

        quantidade = venda.get('quantidade', 0)
        preco = venda.get('preco', 0)

        analise[nome_produto]['quantidade_total'] += quantidade
        analise[nome_produto]['valor_total'] += quantidade * preco
        analise[nome_produto]['vendas'] += 1

    return analise

ULTIMO_CALCULO = None

def atualizar_ultimo_calculo(resultado):
    global ULTIMO_CALCULO
    local_var = "Esta é uma variável local"
    UTLIMO_CALCULO = resultado
    return local_var

