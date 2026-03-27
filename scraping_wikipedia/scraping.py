import requests
import time
from bs4 import BeautifulSoup

url = "https://id.wikipedia.org/wiki/Nissan_Skyline_GT-R"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; rv:110.0) Gecko/20100101 Firefox/110.0)"
}
response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "lxml")

title = soup.find("h1").text.upper()

main_div = soup.find("div", class_="mw-content-ltr mw-parser-output")

def write_data():
    with open("data_nissan_skyline.txt", "w", encoding="utf-8") as f:
        f.write(f"{title}\n")
        
        description_car = main_div.find("p", id="mwBA").text
        f.write(f"\n{description_car}")

        def get_generations_car():
            year_five_generation = main_div.find_all("table", class_="infobox hproduct")[-1]
            tr = year_five_generation.find_all("tr")
            for data_tr in tr:
                td = data_tr.find("td", class_="infobox-data")
                if td:
                    div = td.find("div", class_="plainlist")
                    if div:
                        li = div.find_all("li")
                        for item in li:
                            data = item.text.split()
                            # Attempt to extract years or year ranges containing digits and '–', or just digits (for years)
                            years = [number.replace('2002', '2007') for number in data if any(char.isdigit() for char in number) and ('–' in number or number.isdigit())]
                            break   
                        break
                    else:
                        continue
                    
            f.write("\n\nGenerations Of Nissan Skyline GTR\n")
            f.write("=" * 35)
            generations = main_div.find_all("h2")[:5]
            data_generation = []
            for generation in generations:
                if generation.text == "Generasi kelima":
                    data = generation.text + f" ({"-".join(years)})"
                else:
                    data = generation.text
                data_generation.append(data)
            list_generation_car = "\n".join(data_generation)
            f.write(f"\n{list_generation_car}\n")
            f.write("="*35)
        get_generations_car()
    print("Save Data Is Done✅")

if __name__ == "__main__":
    write_data()
    