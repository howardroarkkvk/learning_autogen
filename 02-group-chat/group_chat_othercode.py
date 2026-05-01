import requests
import xml.etree.ElementTree as ET


query=f"LLM or transfomers"
max_results=10
base_url="http://export.arxiv.org/api/query?"
search_query = f"search_query=all:{query}&start=0&max_results={max_results}&sortBy=submittedDate&sortOrder=descending"
url = f"{base_url}{search_query}"
response=requests.get(url)
print(response.headers.get('Content-Type'))

root=ET.fromstring(response.content)
print(root)

for entry in root.findall("{http://www.w3.org/2005/Atom}entry"):
    title=entry.find("{http://www.w3.org/2005/Atom}title").text
    authors = [author.find("{http://www.w3.org/2005/Atom}name").text for author in entry.findall("{http://www.w3.org/2005/Atom}author")]
    summary = entry.find("{http://www.w3.org/2005/Atom}summary").text
    published = entry.find("{http://www.w3.org/2005/Atom}published").text
    link = entry.find("{http://www.w3.org/2005/Atom}id").text

    print(link)