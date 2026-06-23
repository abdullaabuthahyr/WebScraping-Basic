from email import header
from bs4 import BeautifulSoup
import requests, csv

url= "https://www.amazon.sa/Apple-2026-MacBook-Laptop-chip/dp/B0GR1LPW1N/ref=sr_1_3_sspa?crid=35GM7CNAIHKZ7&dib=eyJ2IjoiMSJ9.tNybA1RkWjZiTWpNv8mnEN0KfNJYBjU57C6bzWJzKoDvKW5blzWVaW46Ju4XFNBP3_7MhTHTuSdoyeqZ06nGUxrWUKZwWkPSv4NMO35CbC-_Ik6ySUgK6p8sMuVy18UtWLCsVC5st1XJ4SA3S06DcPd6hzQ8mBVMyaQR73rFWcYYSZwItFGYYvHSbbqrUbAIb5ZevlP_X0oA9FluXlqEwseKhouYp17n2yP1hdSDRqvoAw_OtXE3Zt9UUFvsqRmgZnhZqgbkjndIH9Yb4Vv0u9PbkGMFdfMSmPBMAXHWJb4.eI-hGMYfd0SF3ICLYJ0LBxdpbTYSwTfU8-jlyLEBxEs&dib_tag=se&keywords=macbook%2Bair%2Bm5&qid=1782216234&sprefix=mac%2Caps%2C383&sr=8-3-spons&aref=iPzHc2vsgA&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1"
headers= {"User-agent" : "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"}

response= (requests.get(url, headers=headers))

if response.status_code==200:
    #print(response.status_code)
    html_content= response.text
    soup = BeautifulSoup(html_content, 'html.parser')
    #print(soup.prettify())
else:
    print("Error", response.status_code)

prod_title= soup.find("span", id="productTitle").text.strip()
prod_price= soup.find("span", class_="a-price-whole").text.strip()
prod_rating= soup.find("span", class_="a-size-small a-color-base").text.strip()

print(prod_title)
print(prod_price)
print(prod_rating)

#saving the data
with open("macbook.csv", mode='a') as csv_file:
    csv_writer = csv.writer(csv_file)
    csv_writer.writerow(["prod_title", "prod_price", "prod_rating"])
    csv_writer.writerow([prod_title, prod_price, prod_rating])
