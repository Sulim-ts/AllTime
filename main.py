import requests
import os


urls = [
    "https://static.alltime.ru/obj/catalog/watch/corum/img/big/113-160-59-0001-0000.jpg",
    "https://static.alltime.ru/obj/catalog/watch/corum/img/big/B113-04214.jpg",
    "https://static.alltime.ru/obj/catalog/watch/corum/img/big/113-353-69-0081-0019G.jpg",
    "https://static.alltime.ru/obj/catalog/watch/corum/img/big/B113-03832.jpg"
]


for i, url in enumerate(urls):
    response = requests.get(url)
    with open(f'img/image_{i+1}.jpg', 'wb') as f:
        f.write(response.content)
