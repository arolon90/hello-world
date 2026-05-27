from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

# Configuración
URL_LOGIN = "https://siedi.sepsa.com.py/SiediWeb-war/login.xhtml"  # ajusta si es diferente
USUARIO = "tu_usuario"   # <-- cambia esto
CLAVE   = "tu_clave"     # <-- cambia esto

def abrir_buzones_entrada():
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless")  # descomenta para ejecutar sin ventana
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 15)

    try:
        # 1. Abrir la página de login
        driver.get(URL_LOGIN)
        print("Abriendo página de login...")

        # 2. Ingresar usuario y contraseña
        wait.until(EC.presence_of_element_located((By.NAME, "j_username")))
        driver.find_element(By.NAME, "j_username").send_keys(USUARIO)
        driver.find_element(By.NAME, "j_password").send_keys(CLAVE)

        # 3. Hacer clic en el botón de login
        driver.find_element(By.CSS_SELECTOR, "input[type='submit'], button[type='submit']").click()
        print("Iniciando sesión...")

        # 4. Esperar a que cargue el home
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".navbar-nav")))
        print("Sesión iniciada. Cargando home...")
        time.sleep(2)

        # 5. Desplegar el menú Buzones con JavaScript (evita problemas de hover CSS)
        menu_buzones = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//ul[contains(@class,'navbar-nav')]//a[contains(text(),'Buzones')]")
            )
        )
        driver.execute_script("arguments[0].click();", menu_buzones)
        print("Menú Buzones desplegado...")
        time.sleep(1)

        # 6. Hacer clic en "Entrada" con JavaScript directamente
        entrada = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//ul[contains(@class,'sub-menu')]//a[contains(text(),'Entrada')]")
            )
        )
        driver.execute_script("arguments[0].click();", entrada)
        print("Clic en Entrada realizado!")

        # 7. Esperar a que cargue la bandeja de entrada
        time.sleep(3)
        print(f"Página actual: {driver.current_url}")
        print("Listo! Estás en Buzones > Entrada.")

        input("Presiona Enter para cerrar el navegador...")

    except Exception as e:
        print(f"Error: {e}")
        driver.save_screenshot("error_screenshot.png")
        print("Captura guardada en error_screenshot.png")

    finally:
        driver.quit()

if __name__ == "__main__":
    abrir_buzones_entrada()
