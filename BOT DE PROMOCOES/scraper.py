import requests
from bs4 import BeautifulSoup
url = "https://www.amazon.com.br/Carregador-Port%C3%A1til-20000mAh-Delivery-I2GO/dp/B094YR4SLJ/?_encoding=UTF8&pd_rd_w=EosjY&content-id=amzn1.sym.1b0cdded-65d2-41d9-95d6-928523d1ce63&pf_rd_p=1b0cdded-65d2-41d9-95d6-928523d1ce63&pf_rd_r=PSQ21K8H7KDQTVAZVMGD&pd_rd_wg=R75Ef&pd_rd_r=918c47b3-00b1-496c-a7ab-c3b32f8929fe&ref_=pd_hp_d_r_btf_dealz_ndfy"

resposta = requests.get(url)

soup = BeautifulSoup(resposta.text, "html.parser")

caixa_preco = soup.find("div", id="corePriceDisplay_desktop_feature_div")

elemento_inteiro = caixa_preco.find("span", class_="a-price-whole")
elemento_centavos = caixa_preco.find("span", class_="a-price-fraction")

#elemento_inteiro = soup.find("span", class_="a-price-whole")
#elemento_centavos = soup.find("span", class_="a-price-fraction")

print(resposta.status_code)
print(elemento_inteiro)
print(elemento_centavos)