# Lista-aniversariantes-m-s-via-email
Sistema que envia automaticamente e-mails para os aniversariantes do mês posterior.

## O que o programa faz
- Lê a lista de aniversariantes a partir de `aniversariantes.csv`.
- Filtra os aniversariantes do mês seguinte e prepara mensagens personalizadas.
- Envia e-mails usando as configurações definidas em `constantes.py`.

## Arquivos principais
- [main.py](main.py): ponto de entrada do programa.
- [constantes.py](constantes.py): variáveis de configuração (servidor SMTP, credenciais, remetente, etc.).
- [aniversariantes.csv](aniversariantes.csv): arquivo com a lista de nomes e e-mails.
- [controls/aniversariantes.py](controls/aniversariantes.py): lógica de processamento dos aniversariantes.
- [controls/data.py](controls/data.py): funções de leitura/validação do CSV.
- [models/bd_models.py](models/bd_models.py): modelos/integração com banco de dados (se aplicável).
- [models/emial_model.py](models/emial_model.py): modelo de e-mail (geração do conteúdo).
- [services/queries_service.py](services/queries_service.py): consultas auxiliares e serviços.

## Requisitos
- Python 3.8+ (teste com a versão do seu ambiente — por exemplo, Python 3.13 funciona).
- Dependências do projeto: se houver bibliotecas externas, adicione um `requirements.txt` e instale com `pip install -r requirements.txt`.

## Como configurar
1. Abra `constantes.py` e configure os parâmetros de envio (SMTP, usuário, senha, porta, remetente) e qualquer outra configuração necessária (banco de dados, diretórios).
2. Verifique o formato de `aniversariantes.csv` — ele deve conter ao menos nome e e-mail (confira as funções em [controls/data.py](controls/data.py) para o formato exato).
3. (Opcional) Crie um ambiente virtual e instale dependências:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate    # Windows PowerShell
pip install -r requirements.txt  # se existir
```

## Como rodar
1. Teste localmente executando:

```bash
python main.py
```

2. Para automatizar, agende a execução (`python main.py`) semanalmente ou mensalmente usando o agendador do sistema (Task Scheduler no Windows ou cron no Linux).

## Observações
- Se o envio falhar, verifique as credenciais SMTP em `constantes.py` e os logs gerados.
- Para ajustar o comportamento (ex.: template de e-mail, regras de filtro), edite os módulos em `models/` e `controls/`.


