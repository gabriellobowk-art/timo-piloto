# TIMO — Infraestrutura de Track Record Verificável (Piloto v2.0)

Prototipo de infraestrutura para registro auditável de estratégias quantitativas na B3, utilizando contabilidade por cotas (NAV) e cadeia de hashes SHA-256.

## 🎯 Problema e Proposta de Valor
O mercado financeiro carece de formas simples e baratas de comprovar que uma estratégia foi definida *antes* da movimentação do mercado, sem edição retroativa de resultados. O TIMO atua como uma camada de auditoria imutável (prova de processo).

## 🏗️ Arquitetura do MVP (Fase Piloto)
- **Motor & Contabilidade (`ledger.py`):** Cálculo de patrimônio líquido e valor de cota (TWR), garantindo que aportes e resgates não distorçam a rentabilidade.
- **Núcleo Auditável (`audit.py`):** Encadeamento criptográfico (SHA-256) com JSON canônico para impedir alterações silenciosas no histórico.
- **Orquestração & Banco (Planejado v2):** PostgreSQL (ledger append-only) + GitHub Actions para fechamento diário.

## 🚀 Como executar o teste local
```bash
python main.py
```

## 📌 Status do Projeto
- **Fase atual:** Piloto / Validação técnica (Gate 1).
- **Próximos passos:** Integração com banco PostgreSQL e dados históricos *point-in-time*.
