import requests
import csv
from urllib.parse import quote_plus

# Traduz o nome em português para o par (chave, valor) do OpenStreetMap
CATEGORIAS = {
    "cabeleireiro": ("shop", "hairdresser"),
    "barbearia": ("shop", "hairdresser"),
    "petshop": ("shop", "pet"),
    "banho e tosa": ("shop", "pet_grooming"),
    "veterinario": ("amenity", "veterinary"),
    "padaria": ("shop", "bakery"),
    "restaurante": ("amenity", "restaurant"),
    "cafe": ("amenity", "cafe"),
    "roupa": ("shop", "clothes"),
    "florista": ("shop", "florist"),
    "beleza": ("shop", "beauty"),
}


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

    return dados["elements"]


#----extraímos e filtramos somente os dados que nos interessam----
def extrair_dados(elementos, area):
    resultados = []

    for elemento in elementos:
        tags = elemento["tags"]

        if "name" not in tags:
            continue

        if "contact:instagram" in tags or "contact:facebook" in tags:
            prioridade = "morno"
        else:
            prioridade = "quente"

        base = "https://duckduckgo.com/?q="
        pesquisa = base + quote_plus(tags["name"] + " " + area)

        mini_dict = {
            "nome": tags["name"],
            "telefone": tags.get("phone", "") or tags.get("contact:phone", ""),
            "instagram": tags.get("contact:instagram", "") or tags.get("instagram", ""),
            "facebook": tags.get("contact:facebook", "") or tags.get("facebook", ""),
            "prioridade": prioridade,
            "confirmado": "",
            "pesquisa": pesquisa,
        }
        resultados.append(mini_dict)

    ordem = {"quente": 1, "morno": 2}
    resultados.sort(key=lambda item: ordem.get(item["prioridade"], 99))
    return resultados


#----guardamos os resultados em arquivo CSV----
def guardar_em_csv(resultados, nome_arquivo):
    campos = ["nome", "telefone", "instagram", "facebook", "prioridade", "confirmado", "pesquisa"]
    with open(nome_arquivo, "w", newline="", encoding="utf-8-sig") as arquivo_csv:
        writer = csv.DictWriter(arquivo_csv, fieldnames=campos)
        writer.writeheader()
        writer.writerows(resultados)

def procurar_negocios(cidade,categoria):
    categoria = categoria.lower().strip()
    if categoria not in CATEGORIAS:
        return {"erro": f"Categoria '{categoria}' inválida. Opções: {', '.join(CATEGORIAS)}"}
    
    chave, valor = CATEGORIAS[categoria]

    query = f"""
    [out:json][timeout:60];
    area["name"="{cidade}"]["admin_level"="7"]->.a;
    nwr["{chave}"="{valor}"][!"website"][!"contact:website"](area.a);
    out center tags;
    """

    elementos = buscar_negocios(query)
    if elementos is None:
        return {"erro": "O servidor de mapas falhou. Tenta outra vez dentro de uns minutos."}
    
    resultados = extrair_dados(elementos, cidade)
    if not resultados:
        return {"erro": f"Nenhum resultado encontrado para '{categoria}' em {cidade}."}


    lista_de_resultados = resultados[:10]

    return {"total": len(resultados), "mostrados": 10, "negocios": lista_de_resultados}


def main():
    cidade = input("Digite a cidade: ").strip()

    print("Categorias disponíveis:", ", ".join(CATEGORIAS))
    categoria = input("Escolha a categoria: ").strip().lower()

    if categoria not in CATEGORIAS:
        print(f"Categoria '{categoria}' não existe na lista.")
        return

    chave, valor = CATEGORIAS[categoria]

    query = f"""
[out:json][timeout:60];
area["name"="{cidade}"]["admin_level"="7"]->.a;
nwr["{chave}"="{valor}"][!"website"][!"contact:website"](area.a);
out center tags;
"""

    elementos = buscar_negocios(query)
    resultados = extrair_dados(elementos, cidade)

    if not resultados:
        print(f"Nenhum resultado encontrado para '{categoria}' em {cidade}.")
        return

    nome_arquivo = f"resultados_{cidade.lower().replace(' ', '_')}_{categoria.replace(' ', '_')}.csv"
    guardar_em_csv(resultados, nome_arquivo)
    print(f"{len(resultados)} negócios guardados em {nome_arquivo}")


if __name__ == "__main__":
    main()