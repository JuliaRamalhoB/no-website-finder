import requests
import csv

#----fazemos a busca de negócios na API do Overpass----
def buscar_negocios(query):
    url = "https://overpass-api.de/api/interpreter"
    headers = {"User-Agent": "estudo-negocios-aveiro/0.1 (projeto de aprendizagem)"}


    resposta = requests.post(url, data={"data": query}, headers=headers, timeout=90)
    if resposta.status_code != 200:
        print("Erro na requisição:", resposta.status_code)
        return []

    dados = resposta.json()

    if "elements" not in dados:
        print("Resposta inesperada:", dados)
        return []

    elementos = dados["elements"]

    return elementos

#----depois de feito a leitura extraimos e filtramos somente os dados que nos interessam----
def extrair_dados(elementos):
    resultados = []

    for elemento in elementos:
        tags = elemento["tags"]

        if "name" not in tags:
            continue
        mini_dict = {"nome" : tags["name"], "telefone" : tags.get("phone","") or tags.get("contact:phone", "")}
        resultados.append(mini_dict)

    return resultados


#----guardamos os resultados em arquivo CSV----
def guardar_em_csv(resultados, nome_arquivo):
    with open(nome_arquivo, "w", newline="", encoding="utf-8-sig") as arquivo_csv:
        writer = csv.DictWriter(arquivo_csv, fieldnames=["nome", "telefone"])
        writer.writeheader()
        writer.writerows(resultados)
 


query = """
[out:json][timeout:60];
area["name"="Aveiro"]["admin_level"="7"]->.a;
nwr["shop"="hairdresser"][!"website"][!"contact:website"](area.a);
out center tags;
"""


elementos = buscar_negocios(query)

resultados = extrair_dados(elementos)

guardar_em_csv(resultados, "resultados.csv")


with open("resultados.csv", "r", newline="", encoding="utf-8-sig") as arquivo_csv:
    for linha in arquivo_csv:
        print(linha)
