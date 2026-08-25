# Fix CSV Delimiters

Este é um script simples em Python para corrigir arquivos CSV onde campos de texto livre (como observações médicas) contêm acidentalmente o mesmo caractere usado como delimitador (ex: `;`), o que acaba quebrando o schema das colunas durante a leitura em ferramentas de análise de dados.

O script isola as colunas estruturadas, identifica o bloco de texto problemático e o envolve com aspas duplas (`""`), permitindo que bibliotecas como Pandas, Spark ou até o Excel leiam o arquivo sem criar colunas extras.

## 🛠️ Tecnologias e Pré-requisitos
- Python 3.8 ou superior.

## ⚙️ Instalação e Configuração (Ambiente Virtual)

É uma boa prática isolar os pacotes do projeto usando um ambiente virtual.

1. **Clone este repositório:**
   ```bash
   git clone https://github.com/SEU_USUARIO/fix-csv-delimiters.git
   cd fix-csv-delimiters
   ```

2. **Crie o ambiente virtual:**
   - No Windows:
     ```bash
     python -m venv venv
     ```
   - No Linux/Mac:
     ```bash
     python3 -m venv venv
     ```

3. **Ative o ambiente virtual:**
   - No Windows:
     ```bash
     venv\Scripts\activate
     ```
   - No Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure as variáveis de ambiente:**
   - Faça uma cópia do arquivo `.env.example` e renomeie para `.env`.
   - Edite o `.env` colocando os caminhos corretos dos seus arquivos CSV de entrada e saída.

## 🚀 Como Executar

Com o ambiente virtual ativado e o `.env` configurado, basta rodar o script:

```bash
python main.py
```

O arquivo corrigido será gerado no caminho especificado na variável `CAMINHO_CORRIGIDO`.
