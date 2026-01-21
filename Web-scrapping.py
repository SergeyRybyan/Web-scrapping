from datetime import datetime, timedelta
from pprint import pprint
import requests
import bs4
import re
from fake_headers import Headers


KEYWORDS = ['дизайн', 'фото', 'web', 'python']
headers = Headers(browser='chrome', os='win').generate()
response = requests.get('https://habr.com/ru/articles/', headers=headers)
soup = bs4.BeautifulSoup(response.text, features='lxml')
articles_block = soup.select_one('div.tm-articles-list')
articles_list = articles_block.select('article.tm-articles-list__item')
user_article_list = []
for article in articles_list:
    div_header = article.select_one('div.article-snippet')
    a_header = div_header.select_one('a.tm-title__link')
    header = a_header.text.strip()
    tags = div_header.select('a.tm-publication-hub__link')
    k = 0
    hab_tags = ""
    while k < len(tags):
        hab_tags += tags[k].text.lower() + ' '
        k += 1
    preview = div_header.select('p')
    all_preview = ""
    for prev in preview:
        all_preview += prev.text.lower() + ' '
    for keyword in KEYWORDS:
        pattern = fr"(\s)?{keyword}([\.\,\!\?\-\:\;\*]*)?(\s)"
        match_header = re.search(pattern, header, re.IGNORECASE)
        match_tags = re.search(pattern, hab_tags, re.IGNORECASE)
        match_preview = re.search(pattern, all_preview, re.IGNORECASE)
        if match_header or match_tags or match_preview:
            data = div_header.select_one('time')['title']
            pattern = r", "
            repl = r" "
            data = re.sub(pattern, repl, data)
            data = datetime.strptime(data, '%Y-%m-%d %H:%M')
            data = data + timedelta(hours=+3)
            data = data.strftime('%Y-%m-%d %H:%M')
            link = 'https://habr.com' + a_header.attrs['href']
            news = data + ' - ' + header + ' - ' + link
            user_article_list.append(news)
if len(user_article_list) > 0:
    pprint(user_article_list)
else:
    print('Нет новостей')
