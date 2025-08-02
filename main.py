from automation.process import executar_tarefa
import logging
from datetime import datetime

if __name__ == "__main__":
    # Gera string com data e hora no formato: DDMMYYYYHHMMSS
    data_hora_formatada = datetime.now().strftime("%d%m%Y_%H%M%S")
    #data_hora_formatada = "execucao"

    logging.basicConfig(filename=f'logs/{data_hora_formatada}.log', level=logging.INFO,
                        format='%(asctime)s - %(levelname)s - %(message)s')
    logging.info("Início da automação.")

    try:
        executar_tarefa()
    except Exception as e:
        logging.error(f"Erro durante execução: {e}")

    logging.info("Fim da automação.")
