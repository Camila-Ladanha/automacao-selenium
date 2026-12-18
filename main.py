from selenium import webdriver # abre o comando do navegador pelo Python
from selenium.webdriver.common.by import By # Localiza um elemento na pagina
from selenium.webdriver.support.ui import WebDriverWait  #espera até que algo aconteça
from selenium.webdriver.support import expected_conditions as EC

# Abre o navegador no Chrome e baixa o Selenium necessário
driver = webdriver.Chrome()
driver.maximize_window() # Maximiza a janela

try:
    # 1) Abrir a página
    driver.get("https://demoqa.com/text-box")

    # 2) Preencher o formulário
    driver.find_element(By.ID, "userName").send_keys("Maria Silva")
    driver.find_element(By.ID, "userEmail").send_keys("maria@email.com")
    driver.find_element(By.ID, "currentAddress").send_keys("Rua A, 123")
    driver.find_element(By.ID, "permanentAddress").send_keys("Rua B, 456")

    # 3) Enviar (rola até o botão para não ficar escondido por anúncios)
    botao = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView(true);", botao)
    botao.click()   #Clica no botão para enviar o formulário

    # 4) Verificar o resultado (espera até 10 segundos)
    resultado = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "output"))
    )

    if "Maria Silva" in resultado.text:
        print("Formulário enviado corretamente!")
    else:
        print("Houve um problema no envio:", resultado.text)

    driver.save_screenshot("resultado.png")

except Exception as erro:
    print("Deu problema na automação:", erro)

finally:
    driver.quit()