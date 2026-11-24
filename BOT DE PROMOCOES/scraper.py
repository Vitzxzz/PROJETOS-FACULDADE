import requests
from bs4 import BeautifulSoup
url = "https://www.amazon.com.br/echo-spot-despertador-inteligente-com-alexa-cor-preta/dp/B0C2RS4ZG6/ref=zg_bs_c_amazon-devices_d_sccl_5/141-8904723-3551421?pd_rd_w=RXbGC&content-id=amzn1.sym.550666bb-9d24-483d-bc9e-4a297db376ce&pf_rd_p=550666bb-9d24-483d-bc9e-4a297db376ce&pf_rd_r=4PDB247N68047JTQ58B0&pd_rd_wg=MQVv6&pd_rd_r=2949deef-c973-4977-93ad-47d03a12624d&pd_rd_i=B0C2RS4ZG6&th=1"

resposta = requests.get(url)

soup = BeautifulSoup(resposta.text, "html.parser")

print(resposta.status_code)