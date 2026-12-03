# Portaria Digital

Projeto acadêmico de Coding — sistema de controle de encomendas em condomínios.

## Problema e objetivo
A portaria pode receber uma quantidade de volumes diferente daquela informada pela transportadora. O sistema registra as quantidades, sinaliza divergências e registra a retirada pelo morador.

## Execução
Requisitos: Python 3, sem bibliotecas externas. Abra esta pasta no VS Code e execute no terminal:

```bash
python main.py
```

Os dados são gravados automaticamente em `dados/encomendas.json`. Use somente dados fictícios na demonstração. O sistema é local, para um operador por vez; não integra transportadoras, não envia mensagens e não registra retiradas parciais de um mesmo cadastro.

## Organização
- `main.py`: menu e interação com o usuário.
- `encomendas.py`: regras de negócio, cadastro, busca e retirada.
- `repositorio.py`: persistência de dados em JSON.
- `tests/test_encomendas.py`: testes automatizados.
- `.gitignore`: exclui arquivos gerados e dados de moradores do Git.

## Testes

```bash
python -m unittest discover -s tests -v
```

Demonstração sugerida: cadastrar a casa 101 com 3 volumes informados e 2 recebidos, consultar a casa, confirmar retirada dos 2 volumes cadastrados, fechar e reabrir o programa para verificar a persistência.

## Conceitos aplicados
Funções, variáveis, listas, dicionários, condicionais, laços de repetição, módulos, tratamento de exceções, arquivos JSON e testes.

## Controle de versão e colaboração
Crie um repositório no GitHub (sem dados reais de moradores). Na pasta do projeto:

```bash
git init
git add .
git commit -m "Cria versão inicial do sistema"
git branch -M main
```

Crie um repositório vazio no GitHub, copie a URL HTTPS e execute (substituindo URL_DO_REPOSITORIO):

```bash
git remote add origin URL_DO_REPOSITORIO
git push -u origin main
```

Convide os colegas, se houver. Cada integrante deve fazer contribuições reais, por exemplo, melhorar validações, interface ou testes em uma branch e abrir um pull request. O histórico precisa refletir o trabalho efetivamente realizado; não há commits ou contribuições simuladas neste pacote.

## Integrantes
Preencher os nomes dos integrantes reais (até 3, conforme o enunciado).

## Limites
Protótipo acadêmico local. Não é um sistema de produção, nem prova independente de que uma entrega ocorreu. Antes de enviar, confira os materiais de referência e demais critérios da atividade no Teams.
