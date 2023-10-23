from bs4 import BeautifulSoup # beautifulsoup4
import requests # pip install requests

studiengang_1 = 'informatik-bsc-2010' # placeholder for later dynamic input
studiengang_2 = 'informatik-bsc-2022'

url = f"https://www.thm.de/organizer/modulkataloge/fb-06-mni/{studiengang_2}.html" # source url

page = response = requests.get(url) # request
soup = BeautifulSoup(page.content, 'html.parser') # parse

table = soup.find('table',attrs={'class':'table table-striped'}) # find table
rows = table.find_all('tr') # find all rows

#link = table.find('href') # find first link
#voraussetung zwingend!!
#link = table.find('a') # find first link


for i in range(len(rows)): # loop through rows
    modul_data = rows[i].text.split('\n') # split rows
    for element in modul_data: # loop through elements
        print(element)  # print elements

# modul_data = rows[1].text.split('\n')

#print(soup)
#print(table)
#print(rows)
#print(modul_data)
