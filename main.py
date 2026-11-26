from pathlib import Path

from resolver import *
from saver import *
from comparer import *

home = Path(Path.home(), ".MeguPI")

url = "http://127.0.0.1:3000/api/users"
response = requests.get(url)

if response.status_code == 200:
    dados = response.json()

    formatted = walk(dados)

    print_walk(walk(dados, colors=True))
    save(formatted, url, home)

    latest, oldest = get_files(url, home)
    print_compared(*compare(latest, oldest))
    
else:
    print(f"Erro: {response.status_code}")
