import logging
from utils.helpers import *
from selenium import webdriver
import time

def executar_tarefa():
    # Inicia o Chrome e navega para o site da Gupy
    logging.info("Iniciando o navegador Chrome")
    driver = webdriver.Chrome()
    driver.maximize_window()
    logging.info("Navegando para o site da Gupy")
    driver.get("https://portal.gupy.io/en")

    # Pesquisando por vagas de RPA
    wait_for_element_by_xpath(driver, "//*[@id='mui-1']")
    type_into_by_xpath(driver, "//*[@id='mui-1']", "RPA")
    click_element_by_xpath(driver, "//*[@id='main-content']/div[1]/div/div/div/button")
    time.sleep(5)

    # Encontra todos os elementos correspondentes as vagas de emprego
    next_page= True
    while next_page:
        vagas = driver.find_elements(By.XPATH, "//li[.//p and .//h3]")
        for vaga in vagas:
            logging.info(vaga.text)
        # Verifica se à mais páginas de vagas
        if element_exists(driver, "//*[@id='main-content']/div/nav/ul/li[6]/button"):
            click_element_by_xpath(driver, "//*[@id='main-content']/div/nav/ul/li[6]/button")
            time.sleep(2)
        else:
            next_page = False

    driver.quit()



