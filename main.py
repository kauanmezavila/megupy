import argparse

from pathlib import Path

from resolver import *
from saver import *
from comparer import *

home = Path(Path.home(), ".MeguPI")

# Original Banner
#
#     _/\_
#    /    \ 
#   / @  @ \__  __                  _____       
# _/=======|  \/  |                |  __ \      
# _________| \  / | ___  __ _ _   _| |__) |   _ 
# |^_^^^^_^| |\/| |/ _ \/ _` | | | |  ___/ | | |
# | 0)   0)| |  | |  __/ (_| | |_| | |   | |_| |
# \   ^    |_|  |_|\___|\__, |\__,_|_|    \__, |
#  \_________/           __/ |             __/ |
#                       |___/             |___/

def banner():
    banner = (fr"""
    _/\_
   /    \ 
  /(@)(@)\{BOLD}{gradient(r"__  __", (255, 0, 0), (0, 0, 0), bright=True)}                 {BRIGHT_BLUE} _____       {RESET}
_/======={BOLD}{gradient(r"|  \/  |", (255, 0, 0), (0, 0, 0), bright=True)}                {BRIGHT_BLUE}|  __ \      {RESET}
_________{BOLD}{gradient(r"| \  / | ___  __ _ _   _", (255, 0, 0), (0, 0, 0), bright=True)}{BRIGHT_BLUE}| |__) |   {BRIGHT_YELLOW}_ {RESET}
|^_^^^^_^{BOLD}{gradient(r"| |\/| |/ _ \/ _` | | |", (255, 0, 0), (0, 0, 0), bright=True)} {BRIGHT_BLUE}|  ___{BRIGHT_YELLOW}/ | | |{RESET}
| 0)   0){BOLD}{gradient(r"| |  | |  __/ (_| | |_|", (255, 0, 0), (0, 0, 0), bright=True)} {BRIGHT_BLUE}| |   {BRIGHT_YELLOW}| |_| |{RESET}
\    _   {BOLD}{gradient(r"|_|  |_|\___|\__, |\__,_", (255, 0, 0), (0, 0, 0), bright=True)}{BRIGHT_BLUE}|_|    {BRIGHT_YELLOW}\__, |{RESET}
 \_________/{BOLD}           {gradient(r"__/ |", (255, 0, 0), (0, 0, 0), bright=True)}     {BRIGHT_BLUE}        {BRIGHT_YELLOW}__/ |{RESET}
            {BOLD}          {gradient(r"|___/", (255, 0, 0), (0, 0, 0), bright=True)}      {BRIGHT_BLUE}       {BRIGHT_YELLOW}|___/ {RESET}
""" + WHITE +
    "==============================================\n" +
    gradient(">>>>>>>>>>>>>>> The API differ <<<<<<<<<<<<<<<", (255, 0, 0), (0, 0, 0), bright=True))
    print(banner)

parser = argparse.ArgumentParser(prog="MeguPy", description="The API differ")

subparsers = parser.add_subparsers(
    dest="command",
    required=True
)

register_parser = subparsers.add_parser("register")
register_parser.add_argument("api_url")


check_parser = subparsers.add_parser("check")
check_parser.add_argument("api_url")


args = parser.parse_args()

banner()
if args.command == "register":
    url = args.api_url
    response = requests.get(url)
    if response.status_code == 200:
        dados = response.json()

        formatted = walk(dados)

        print_walk(walk(dados, colors=True))
        save(formatted, url, home)
        
    else:
        print(f"Error: {response.status_code}")

if args.command == "check":

    url = args.api_url
    path = Path(
        home,
        "registers",
        *url.replace("http://", "").replace("https://", "").split("/")
    )
    
    quantity = sum(1 for p in path.glob("????????-????-????-????-????????????<*.json"))   
    if quantity < 2:
        print("\nImpossible to compare, you need at least two registers")
    
    else:
        try: 
            url = args.api_url

            latest, oldest = get_files(url, home)
            print_compared(*compare(latest, oldest))
        
        except Exception as e:
            print(f"Error: {e}")