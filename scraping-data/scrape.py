import requests
from bs4 import BeautifulSoup
import pprint

r = requests.get('https://news.ycombinator.com/news')
soup = BeautifulSoup(r.text, 'html.parser')
links = soup.select('.titleline > a')
votes = soup.select('span.score')


def sort_by_points(hn):
    return sorted(hn, key=lambda k: k['point'], reverse=True)


def create_custom_hn(links, votes):
    hn = []

    for idx, item in enumerate(links):
        title = item.getText()
        link = item.get('href', None)
        point = int(votes[idx].getText().replace('points', ''))
        if point > 99:
            hn.append({'title': title, 'link': link, 'point': point})
    return sort_by_points(hn)


pprint.pprint(create_custom_hn(links, votes))
# Results
# [{'link': 'https://www.0xsid.com/blog/online-tld-is-pain',
#   'point': 698,
#   'title': 'Never buy a .online domain'},
#  {'link': 'https://spectrum.ieee.org/jimi-hendrix-systems-engineer',
#   'point': 410,
#   'title': 'Jimi Hendrix was a systems engineer'},
#  {'link': 'https://worksinprogress.co/issue/the-united-states-needs-fewer-bus-stops/',
#   'point': 334,
#   'title': 'Bus stop balancing is fast, cheap, and effective'},
#  {'link': 'https://trufflesecurity.com/blog/google-api-keys-werent-secrets-but-then-gemini-changed-the-rules',
#   'point': 267,
#   'title': "Google API keys weren't secrets, but then Gemini changed the "'rules'}]
