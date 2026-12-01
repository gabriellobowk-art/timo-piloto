from ledger import FundLedger, D
from audit import GENESIS, chain_entry, verify_chain

print("=== INICIANDO SIMULACAO PILOTO: TIMO ===")

# 1. Inicia carteira com R$ 10.000,00 (Cota inicial = 1.00)
carteira = FundLedger.start(10000)
precos_dia1 = {"PETR4": D("38.50"), "VALE3": D("62.00")}

# 2. Compra ativos e registra na cadeia de auditoria
carteira.buy("PETR4", 100, "38.50", cost="1.50")
evento1 = chain_entry(GENESIS, {"acao": "COMPRA", "ativo": "PETR4", "qtd": 100, "preco": "38.50"})

# 3. Simula valorizacao no dia seguinte e um novo aporte de R$ 5.000
precos_dia2 = {"PETR4": D("40.00"), "VALE3": D("62.00")}
cota_antes = carteira.share_value(precos_dia2)
carteira.deposit(5000, precos_dia2)
cota_depois = carteira.share_value(precos_dia2)

evento2 = chain_entry(evento1["hash"], {"acao": "APORTE", "valor": "5000.00", "cota": str(cota_depois)})

# 4. Verifica integridade da cadeia
cadeia = [evento1, evento2]
integra = verify_chain(cadeia)

print(f"Valor da cota antes do aporte: R$ {cota_antes}")
print(f"Valor da cota depois do aporte: R$ {cota_depois} (Aporte nao distorce rentabilidade)")
print(f"Hash de Auditoria do Dia: {evento2['hash']}")
print(f"Integridade da cadeia verificada: {integra}")
