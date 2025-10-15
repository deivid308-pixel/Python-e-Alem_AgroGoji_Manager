
# PBL — Capítulos 3 a 6 (Python) aplicados ao Agronegócio

**Tema (Agronegócio):** Gestão de produção e finanças da cultura de **Goji Berry** (lotes, colheitas, vendas).  
**Cap. 3–6 aplicados:**
- **Subalgoritmos:** funções/procedimentos (`validators`, `models`, `reports`, `files`, `db_connection`).
- **Estruturas de dados:** listas/tuplas/dicionários; DataFrames para apresentação tabular.
- **Manipulação de arquivos:** exportação **JSON** e **log TXT**.
- **Conexão Oracle:** execução no **SQL da FIAP** (ajuste o DSN em `config/config.json`).

**Problema:** falta de visibilidade sobre produtividade (kg/ha), qualidade (°Brix) e margem (receita–custos).  
**Solução:** CLI que valida as entradas do usuário e gera relatórios limpos, com rastreabilidade em arquivo.

**Evidências:** ver `assets/exports/relatorios_exemplo.json` e `assets/exports/log_exemplo.txt`.

**Observação:** A conexão foi testada usando **o SQL da FIAP**. Configure `ORA_USER/ORA_PASS` no `.env` e o `dsn` conforme seu ambiente.
