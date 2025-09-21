---
README - Analisador Léxico Mini_Pascal em Python
---

Descrição do Projeto

Este programa é um analisador léxico para uma linguagem simplificada baseada em Pascal chamada Mini_Pascal Ele lê um arquivo de código-fonte identifica e classifica os lexemas como palavras números símbolos entre outros em tokens e gera um arquivo de saída listando esses tokens

---

Requisitos

Para rodar o programa você precisa ter o Python 3 instalado na sua máquina O sistema operacional utilizado foi Windows mas o programa deve funcionar em outros sistemas também

---

Como executar o programa

Primeiro prepare o arquivo de código-fonte Criando um arquivo chamado codigo.txt na mesma pasta onde está o programa analizadorLexico.py Dentro dele coloque o código Mini_Pascal que deseja analisar Por exemplo

program exemplo var x integer begin x := 10 writeln("Resultado:", x) end.

Depois abra o terminal No Windows você pode usar o Prompt de Comando ou PowerShell Navegue até a pasta onde estão os arquivos digitando algo como cd C:\Users\SeuUsuario\Caminho\Para\Pasta

Em seguida execute o analisador digitando python analizadorLexico.py no terminal Se tudo estiver correto o programa mostrará mensagens indicando o início e o fim da análise

Por fim verifique o resultado Na mesma pasta será criado um arquivo chamado saida.txt Esse arquivo contém a lista de tokens reconhecidos no formato <lexema, token> um por linha Por exemplo <program, PALAVRA_RESERVADA> <exemplo, IDENTIFICADOR> <;, SIMBOLO_ESPECIAL> e assim por diante

---

Testando com exemplos prontos

Para facilitar você pode usar um arquivo chamado codigo_testes.txt que contém vários exemplos de programas Mini_Pascal inclusive com erros Basta copiar o exemplo desejado desse arquivo e colar no seu codigo.txt para depois executar novamente o programa

---

Tratamento de erros

O analisador detecta erros como comentários não fechados constantes char inválidas strings não fechadas e símbolos desconhecidos Esses erros aparecem no arquivo saida.txt com o token ERRO acompanhado da descrição do problema

---

Observações

O programa ignora espaços tabs quebras de linha e comentários de bloco O analisador léxico é a primeira etapa para construir um compilador e pode ser integrado com o analisador sintático posteriormente Este projeto foi desenvolvido para fins educacionais

---

Dúvidas e suporte

Se tiver dificuldades para rodar o programa verifique se o Python está instalado corretamente digitando python --version no terminal Confirme também que os arquivos estão na mesma pasta Se precisar peça ajuda para quem forneceu o programa

---

