import sys
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options

# Adptation to .exe works without user need to download the edge drivers
if getattr(sys, 'frozen', False):
    # Running as .exe
    base_path = sys._MEIPASS
else:
    # Running as .py
    base_path = os.path.dirname(__file__)

driver_path = os.path.join(base_path, "edgedriver_win64", "msedgedriver.exe")



# 40 searches list (We just need 30 but I did put 40 for precaution)
# Sometimes a few searches will not be contabilized
pesquisas = [
    "Sonegar imposto é crime?",
    "Momento mais assustador da História",
    "Motos mais vendidas no Brasil",
    "Quem inventou a lâmpada",
    "Como manipular ponteiros",
    "Onde comprar itens de informática",
    "Clima hoje em João Pessoa",
    "Notícias sobre tecnologia 2025",
    "Receita de bolo de cenoura fácil",
    "Como melhorar produtividade no trabalho",
    "Últimas atualizações do Windows",
    "Melhores jogos para PC em 2025",
    "Python automação navegador",
    "Diferença entre SSD e HD",
    "Como aprender programação rápido",
    "Ferramentas gratuitas para design",
    "Onde investir em 2025",
    "Melhores smartphones custo-benefício 2025",
    "Como fazer arroz soltinho",
    "Dicas para economizar energia elétrica",
    "História da internet no Brasil",
    "O que é inteligência artificial",
    "Tradução de hello world em português",
    "Como tirar print no Windows",
    "Versão mais recente do Python",
    "Dicas para entrevistas de emprego",
    "Como funciona a blockchain",
    "Principais comandos do Git",
    "Comidas típicas da Paraíba",
    "Como fazer backup do celular",
    "Por que usar VPN",
    "Vantagens de freelancing",
    "Como estudar para concursos",
    "Melhores filmes lançados em 2025",
    "Como limpar cache do navegador",
    "Exercícios para coluna em casa",
    "Como converter PDF em Word",
    "Livros mais vendidos de 2025",
    "Significado de procrastinação",
    "Como configurar dual monitor",
    "Como criar um site grátis",
    "Dicas de leitura rápida",
    "Como funciona o ChatGPT",
    "O que é cloud computing",
    "Como fazer café perfeito",
    "Como mudar senha do Wi-Fi"
]

# msedgedriver.exe address 
driver_path = os.path.join(os.path.dirname(__file__), "edgedriver_win64", "msedgedriver.exe")

# Edge config
options = Options()

# Background Running
# options.add_argument("--headless")

service = Service(executable_path=driver_path)
driver = webdriver.Edge(service=service, options=options)

# Counting Start
start_time = time.time() 

# Open Bing
driver.get("https://www.bing.com")
time.sleep(5)

# Searches are asked here
for termo in pesquisas:
    try:
        caixa_pesquisa = driver.find_element(By.NAME, "q")
        caixa_pesquisa.clear()
        caixa_pesquisa.send_keys(termo)
        caixa_pesquisa.submit()
        print(f"Pesquisando: {termo}")
        time.sleep(8) # Searches Cooldown
    except Exception as e:
        print(f"Erro ao pesquisar '{termo}': {e}")

# Show points counters with delay 
driver.get("https://rewards.bing.com/pointsbreakdown")


last_delay = 15
end_time = time.time()
duration = end_time - start_time
minutes = int(duration // 60)
seconds = int(duration % 60) + last_delay
print(f"\nTEMPO TOTAL DE EXECUÇÃO: {minutes} MINUTO(S) E {seconds} SEGUNDOS(S).")

time.sleep(last_delay)

# Quit browser
driver.quit()