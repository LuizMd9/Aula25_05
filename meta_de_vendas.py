venda = [250, 330, 440, 540, 350, 250, 368, 40, 250, 30, 30]
vendedores = ['maria', 'mara', 'joâo', 'silva', 'santos', 'mario', 'carlos', 'marly', 'xuxa', 'chica', 'zinha']

meta = 50

i = 0

while i < len(venda):
    if venda[i] >= meta:
        print(f"Vendedor(a) que bateu a meta: {vendedores[i]} (Vendas: {venda[i]})")
    i += 1
    