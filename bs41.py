import requests
from bs4 import BeautifulSoup

# URL correta com parâmetro
url = "https://sp.senai.br/unidade/santanadeparnaiba/"

# Faz a requisição para pegar o conteúdo da página
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Pega o texto da tag <h1>
    h1_tag = soup.find('h1')
    
    if h1_tag:
        texto_h1 = h1_tag.get_text(strip=True)
        frase_extra = "senai e o melhor"
        
        
        resultado = f"{texto_h1} {frase_extra}"
        
        print(resultado)
    else:
        print("Tag <h1> não encontrada.")
else:
    print(f"Erro ao acessar o site. Status code: {response.status_code}")

