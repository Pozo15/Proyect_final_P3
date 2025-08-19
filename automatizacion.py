from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


driver = webdriver.Chrome(executable_path='/ruta/a/chromedriver') 


driver.get("https://www.pagina.com/login")


time.sleep(2)


usuario_input = driver.find_element(By.ID, "usuario")  '
password_input = driver.find_element(By.ID, "contraseña")  


usuario_input.send_keys("usuario_test")
password_input.send_keys("contraseña_test")


login_button = driver.find_element(By.ID, "iniciar-sesion")
login_button.click()


time.sleep(3)


try:
    saludo = driver.find_element(By.XPATH, "//h1[text()='Bienvenido, usuario_test']")
    print("Prueba exitosa: inicio de sesión correcto.")
except Exception as e:
    print("Prueba fallida: no se encontró el saludo.")


driver.quit()
