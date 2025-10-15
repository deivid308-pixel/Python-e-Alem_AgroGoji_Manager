
# AgroGoji Manager — FIAP (Entrega Oficial)

**Equipe:** Deivid Paula da Silva Oliveira · Laura de Andrade Castilho · Sidney de Lirio Cardoso  
**Tutor:** Andre Godoy · **Coordenadora:** Ana Cristina dos Santos  
**Data:** 14/10/2025

## 🎯 Tema do Agronegócio
Gestão de **Goji Berry** com foco em: cadastro de lotes, registro de **colheitas** (kg, °Brix, perdas) e **vendas**, gerando **produtividade (kg/ha)** e **margem** (receita – custos).

## ✅ Como atendemos ao que será avaliado
- **Linha lógica clara**: menu sequencial + código modular (`validators`, `models`, `reports`, `ui`, `files`, `db_connection`).
- **Clareza do agro**: este README e `document/PBL_README.md` descrevem o recorte (Goji Berry) e objetivos.
- **Relevância (Cap. 3–6)**: subalgoritmos, estruturas, arquivos (JSON/TXT), conexão Oracle.
- **Inovação**: °Brix combinado a produtividade; relatório de **margem**; execução portátil; ponte `runner.py` para R.
- **Consistência de entrada**: `validators.py` impede tipos indesejados e garante faixas/datas válidas.
- **Usabilidade**: apresentação tabular (`ui.py`) e mensagens objetivas no prompt; exportações limpas.
- **Template**: `.github/`, `assets/`, `config/`, `document/`, `scripts/`, `src/`, `tests/`, `README.md`.

## 🔧 Execução (SQL da FIAP)
1. Preencha credenciais do seu usuário FIAP:
   ```bash
   cp config/.env.example config/.env   # edite ORA_USER/ORA_PASS
   ```
2. Ajuste o **dsn** em `config/config.json` para o formato `host:porta/SERVICE` do **SQL da FIAP**.
3. Ambiente Python:
   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   python src/main.py
   ```

## 🧪 Testes (sem banco)
```bash
pytest -q
```

## 📄 Evidências
- `assets/exports/relatorios_exemplo.json` e `assets/exports/log_exemplo.txt` (amostras dos resultados). 
- Scripts `scripts/sql_fiap/test_connection.sql` e `scripts/sql_fiap/create_schema.sql` (comandos-base usados).

## 📚 Documentação
- `document/PBL_README.md`: mapeia Cap. 3–6 para o projeto.
- `document/REFERENCIAS.md`: referências didáticas e leituras complementares.

## Observação sobre a entrega
Poste **apenas o código** neste template no GitHub do grupo/representante e **não altere após o prazo**.

## Licença
MODELO GIT FIAP — CC BY 4.0.
