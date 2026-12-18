Automação de formulário com Selenium

É um script em Python que usa o Selenium para preencher um formulário web, envia-lo e informar se o envio foi realizado corretamente

Funções do Script: 
- Abre o Chrome e acessa o formulario de testes ( https://demoqa.com/text-box ).
- Preenche o nome, e-mail e endereços.
- Clica no botão de envio.
- Aguarda a area de resultados e confere se os dados enviados aparecem nela
- exibe no terminal se o envio foi correto ou ão
- Salva um print da tela como evidência

  Foram utilizados:
  - Python
  - Selenium
  - Google Chrome
 
  Para executar é necessário:
  - Realizar o clone de repositorio: git clone https://github.com/Camila-Ladanha/automacao-selenium.git
  - Instalar as dependências: pip install -r requirements.txt
  - Executar o python main.py
 
  Algumas observações:
  - É necessário ter o Google chrome instalado
  - E o bloco "finally" garante que o navegador sempre seja fechado. 
