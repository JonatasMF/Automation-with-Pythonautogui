# Automação com PyAutoGUI

Script que automatiza o preenchimento de formulários em um sistema web usando dados de um arquivo CSV.

## Instalação

```bash
pip install pyautogui pandas
```

## Arquivos

- **codex.py** - Script principal de automação
- **auxiliar.py** - Script para encontrar coordenadas na tela
- **produtos.csv** - Dados dos produtos

## Como usar

1. Execute `auxiliar.py` para descobrir as coordenadas dos campos:
```bash
python auxiliar.py
```

2. Atualize as configurações em `codex.py`:
   - `link_sistem` - URL do sistema
   - Credenciais (email e senha)
   - Coordenadas dos campos com `pg.click()`

3. Execute a automação:
```bash
python codex.py
```

## Observações

- Não mexa no mouse durante a execução
- Ajuste `pg.PAUSE` se precisar mais velocidade ou lentidão
- As coordenadas dependem da resolução da sua tela
