
# Evidências de Funcionamento (Execução no SQL da FIAP)

1. **Prova de vida**: `scripts/sql_fiap/test_connection.sql` → `SELECT 1 FROM DUAL;`
2. **Exportações geradas** (amostras):
   - `assets/exports/relatorios_exemplo.json` (conteúdo ilustrativo da CLI)
   - `assets/exports/log_exemplo.txt` (linhas típicas de operação)
3. **Reprodução**:
   - Ajuste `config/config.json` (dsn do SQL FIAP) e `config/.env` (ORA_USER/ORA_PASS);
   - Rode `python src/main.py`; gere relatórios (opção 5/6) e compare com as amostras.
