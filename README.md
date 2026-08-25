# Fix CSV Delimiters

Um script em Python projetado para resolver um problema recorrente em pipelines de dados: arquivos CSV cujos campos de texto livre (como prescrições e observações médicas) contêm o mesmo caractere delimitador (ex: `;`), quebrando o *schema* e desalinhandos as colunas durante a leitura em ferramentas como Pandas, Spark, SQL ou Excel.

O script identifica o número de colunas esperadas por linha, isola os campos estruturados de início e fim, junta o texto problemático do meio e o envolve entre aspas duplas (`""`), tornando o arquivo perfeitamente legível para qualquer leitor CSV padrão.

## 🛠️ Tecnologias e Pré-requisitos
- Python 3.8+
- `python-dotenv`

## ⚙️ Instalação e Configuração

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/SEU_USUARIO/fix-csv-delimiters.git
   cd fix-csv-delimiters
   ```

2. **Crie e ative o ambiente virtual:**
   - **Windows:**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - **Linux / Mac:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as Variáveis de Ambiente:**
   Copie o arquivo `.env.example` para `.env`:
   ```bash
   cp .env.example .env
   ```
   Ajuste as variáveis no `.env` conforme a sua necessidade (por padrão ele já vem apontando para o arquivo de teste `sample_data.csv`).

## 🚀 Como Executar

Com o ambiente virtual ativado:

```bash
python main.py
```

Você verá a confirmação do arquivo corrigido gerado no caminho configurado!

## 🧪 Testando com o arquivo de exemplo

O projeto já inclui o arquivo `sample_data.csv` com 3 linhas de teste contendo exatamente o caso real de ponto e vírgula inserido no texto de observações. Ao rodar a aplicação, o resultado corrigido será salvo em `sample_data_corrigido.csv`.
