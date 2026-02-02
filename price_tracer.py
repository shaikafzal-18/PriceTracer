import requests
from bs4 import BeautifulSoup

class PriceTracer:
    def __init__(self, url):
        self.url = url
        self.user_agent = {'User-Agent' :
                               "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                               "(KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"}
        self.response = requests.get(url= self.url, headers=self.user_agent).text
        self.soup = BeautifulSoup(self.response, 'lxml')

    def product_title(self):
        title = self.soup.find("span", {"id":"productTitle"})
        if title is not None:
            return title.text.strip()
        else:
            return "Tag Not Found"

    def product_price(self):
        price = self.soup.find("span", {"class":"a-price-whole"})
        if price is not None:
            return price.text
        else:
            return "Tag Not Found"

device = PriceTracer(url="https://www.amazon.in/Motorola-G57-Snapdragon-Processor-TurboPower/dp/B0G3TFPN94/ref=sr_1_1?crid=1W9TVZEZR2ZTP&dib=eyJ2IjoiMSJ9.VaHxAZFeJubL09XA8vhl2teymN3UC9Mg46OPxd7b_ePILN-owUE-lhg2dKMIsh1eoEgj18MpkfEtIajBsLq_8wJfeSpvUt-i8ynH5c-9CtHQ95QjC-BZyefmeQ3pYy_bFd8C7dfFyCvMAlGTNdQJwNIgwQDNGHhN23eZaqMRtF9KaHrVcKV8jTI28l9bZDkT5g-9ugnq1XF8TOUtWvklQK6Frw66BbvaMNYOd20ueao.GAcFPtkknUOVjSgGS4c1xJHS3A0wfV5Vly4AN2H0JYo&dib_tag=se&keywords=motorola%2Bphone%2B5g&qid=1769955538&sprefix=mo%2Caps%2C394&sr=8-1&th=1%27)")
print(device.product_title())
print(device.product_price())

