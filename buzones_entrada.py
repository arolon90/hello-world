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
        driver.save_screenshot("paso1_home.png")
        print(">> Captura guardada: paso1_home.png")

        # 5. Resaltar y hacer clic en "Buzones"
        menu_buzones = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//ul[contains(@class,'navbar-nav')]//a[contains(text(),'Buzones')]")
            )
        )
        # Resalta el elemento en amarillo para verlo en la captura
        driver.execute_script("arguments[0].style.border='3px solid red'; arguments[0].style.background='yellow';", menu_buzones)
        driver.save_screenshot("paso2_buzones_encontrado.png")
        print(">> Captura guardada: paso2_buzones_encontrado.png")

        driver.execute_script("arguments[0].click();", menu_buzones)
        print("Clic en Buzones hecho...")
        time.sleep(1)
        driver.save_screenshot("paso3_despues_clic_buzones.png")
        print(">> Captura guardada: paso3_despues_clic_buzones.png")

        # 6. Forzar visibilidad del submenú y hacer clic en "Entrada"
        driver.execute_script("""
            var submenus = document.querySelectorAll('.sub-menu');
            submenus.forEach(function(m){ m.style.display='block'; m.style.visibility='visible'; });
        """)
        time.sleep(0.5)

        entrada = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//ul[contains(@class,'sub-menu')]//a[contains(text(),'Entrada')]")
            )
        )
        driver.execute_script("arguments[0].style.border='3px solid blue'; arguments[0].style.background='cyan';", entrada)
        driver.save_screenshot("paso4_entrada_encontrada.png")
        print(">> Captura guardada: paso4_entrada_encontrada.png")

        driver.execute_script("arguments[0].click();", entrada)
        print("Clic en Entrada realizado!")

        # 7. Esperar a que cargue la bandeja de entrada
        time.sleep(3)
        driver.save_screenshot("paso5_resultado_final.png")
        print(">> Captura guardada: paso5_resultado_final.png")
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
