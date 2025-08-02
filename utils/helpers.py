import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def wait_for_element_by_xpath(driver, xpath):
    """
    Aguarda por até 30 segundos um elemento carregar, identificando-o pelo xpath
    Args:
        driver (webdriver): webdriver do navegador em execução
        xpath (string): xpath do elemento a ser identificado
    """

    logging.info("Aguardando elemento " + xpath)
    WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, xpath)))
    logging.info("Elemento carregou")

def wait_for_element_by_name(driver, name):
    """
    Aguarda por até 30 segundos um elemento carregar, identificando-o pelo nome
    Args:
        driver (webdriver): webdriver do navegador em execução
        xpath (string): nome do elemento a ser identificado
    """

    logging.info("Aguardando elemento " + name)
    WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.NAME, name)))
    logging.info("Elemento carregou")

def click_element_by_xpath(driver, xpath):
    logging.info("Clicando no elemento " + xpath)
    btn = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, xpath)))
    btn.click()

def type_into_by_xpath(driver, xpath, text_to_type):
    logging.info(f"Digitando {text_to_type} no elemento {xpath}")
    input_box = driver.find_element(By.XPATH, xpath)
    input_box.clear()
    input_box.send_keys(text_to_type)

def element_exists(driver, xpath):
    try:
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, xpath)))
        return True
    except:
        return False

