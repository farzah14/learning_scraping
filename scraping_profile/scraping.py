from bs4 import BeautifulSoup

def extract_data(file_html):
    with open(file_html, "r") as file:
        # Read File HTML Format
        content = file.read()
        
        # Format HTML File To BeautifulSoup
        bs = BeautifulSoup(content, "lxml")
        
        # Read name profile
        name = bs.find("h1").text
        
        # Profile Title
        profile_title = bs.find("p", class_="profile-title")
        clean_profile_title = profile_title.text.replace("-", "").strip()
        
        # Read My Biodata
        biodata = bs.find("p", class_="profile-bio").text.replace(".", "")
        
        # Socail Media
        list_social_media = []
        social_media = bs.find_all("h3")[1:4]
        for social in social_media:
            list_social_media.append(social.text)
        
    return name, clean_profile_title, biodata, list_social_media
result = extract_data("index.html")

def read_my_profile(*datas):
    name, title, biodata, social_media = datas[0]
    print("="*10)
    print("My title")
    print("="*10)
    
    print(f"Name : {name}")
    print(f"Title : {title}")
    print(f"Biodata : {biodata}")
    print(f"Social Media : {", ".join(social_media)}")
read_my_profile(result)