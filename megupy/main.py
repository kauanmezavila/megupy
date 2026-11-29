import argparse
import sys

from pathlib import Path

from .resolver import *
from .saver import *
from .comparer import *
from .reader import *
from .services import *
from .notify import configure_email, send_test_email
from . import __version__

version = __version__
home = Path(Path.home(), ".MeguPy")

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
    banner = rf"""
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
""" + WHITE + "==============================================\n" + ">>>>>>>>>>>>>>> " + gradient(
        "The API differ", (255, 0, 0), (0, 0, 0), bright=True
    ) + " <<<<<<<<<<<<<<<\n" "> Repo " + gradient(
        "https://github.com/kauanmezavila/megupy", (255, 0, 0), (0, 0, 0), bright=True
    )
    print(banner)


def parse_bool(value):
    normalized = value.lower()
    if normalized in {"true", "1", "yes", "on"}:
        return True
    if normalized in {"false", "0", "no", "off"}:
        return False
    raise argparse.ArgumentTypeError("expected true or false")


def main():
    parser = argparse.ArgumentParser(prog="MeguPy", description="The API differ")

    subparsers = parser.add_subparsers(dest="command", required=True)

    version_parser = subparsers.add_parser("version", help="Shows the version")

    update_parser = subparsers.add_parser("update", help="Shows the version")

    register_parser = subparsers.add_parser("register", help="Makes a new register")
    register_parser.add_argument("api_url", help="The API url")
    register_parser.add_argument(
        "structure_path", help="The personalized request strucuture path"
    )
    register_parser.add_argument(
        "-n",
        "--no-values",
        action="store_true",
        help="Don't stores the API response values, just the types",
    )
    register_parser.add_argument(
        "-s",
        "--structure",
        action="store_true",
        help="Use a personalized request structure",
    )

    check_parser = subparsers.add_parser(
        "check", help="Checks changes on the registers"
    )
    check_parser.add_argument("api_url", help="The API url")
    check_parser.add_argument(
        "-o", "--oldest", action="store_true", help="Compare using the oldest register"
    )

    service_parser = subparsers.add_parser(
        "service", help="Manage the job service"
    )
    service_parser.add_argument(
        "action", choices=["install", "start", "stop", "status", "uninstall"]
    )
    service_parser.add_argument(
        "--config", "-c", type=Path, help="Path to the jobs JSON file (required for install)"
    )

    setup_parser = subparsers.add_parser(
        "setup", help="Configure SMTP email notifications"
    )
    setup_parser.add_argument("--email", required=True, help="SMTP email address")
    setup_parser.add_argument("--password", required=True, help="SMTP password or app password")
    setup_parser.add_argument(
        "--recipient",
        help="Email address that receives change reports (defaults to --email)",
    )
    setup_parser.add_argument(
        "--receive",
        required=True,
        type=parse_bool,
        metavar="TRUE|FALSE",
        help="Receive email notifications when API changes are detected",
    )

    args = parser.parse_args()

    if args.command != "version":
        banner()
    if args.command == "register":
        if args.structure:
            if not args.structure_path:
                print("Error: Provide a path to the .json")

            else:
                url = args.api_url
                config = load_request(Path(args.structure_path))

                response = requests.get(url, **config)

                print(f"\nGetting response from {GREEN}{url}{RESET}...")

                if response.status_code == 200:
                    dados = response.json()

                    if args.no_values:
                        formatted = walk(dados, colors=False, values=False)

                    else:
                        formatted = walk(dados)

                    print("\nData table being registered:")
                    print_walk(walk(dados, colors=True))
                    save(formatted, url, home)

                else:
                    print(f"\nError: {response.status_code}")

        else:
            url = args.api_url
            response = requests.get(url)

            print(f"\nGetting response from {GREEN}{url}{RESET}...")

            if response.status_code == 200:
                dados = response.json()

                if args.no_values:
                    formatted = walk(dados, colors=False, values=False)

                else:
                    formatted = walk(dados)

                print("\nData table being registered:")
                print_walk(walk(dados, colors=True))
                save(formatted, url, home)

            else:
                print(f"\nError: {response.status_code}")

    elif args.command == "check":

        url = args.api_url
        path = Path(
            home,
            "registers",
            *url.replace("http://", "").replace("https://", "").split("/"),
        )

        quantity = sum(
            1 for p in path.glob("????????-????-????-????-????????????<*.json")
        )
        if quantity < 2:
            print("\nImpossible to compare, you need at least two registers")

        else:
            try:
                url = args.api_url

                if args.oldest:
                    latest, oldest, *_ = get_files(url, home, False)
                    print_compared(*compare(latest, oldest), url=url)
                else:
                    files = get_files(url, home, True)
                    latest, closest = files[0], files[-1]
                    print_compared(*compare(latest, closest), url=url)

            except Exception as e:
                print(f"Error: {e}")

    elif args.command == "service":
        manage(args.action, args.config)

    elif args.command == "setup":
        try:
            configure_email(args.email, args.password, args.receive, args.recipient)
        except Exception as error:
            print(f"\n{RED}Could not save email settings: {error}{RESET}", file=sys.stderr)
            raise SystemExit(1) from error

        try:
            recipient = send_test_email()
        except Exception as error:
            print(f"\n{GREEN}Email settings were saved, {RED}but the test email failed: {error}{RESET}", file=sys.stderr)
            print(
                "Check the SMTP email and password, then run setup again to retry.",
                file=sys.stderr,
            )
            raise SystemExit(1) from error

        print(f"{GREEN}Email settings saved to {home / '.env'}; test email sent to {YELLOW}{recipient}{RESET}")

    elif args.command == "version":
        print(gradient(f"MeguPy {version}", (255, 0, 0), (0, 0, 0), bright=True))

    elif args.command == "update":
        run(["pipx", "uninstall", "megupy", "&&", "pipx", "install", "git+https://github.com/kauanmezavila/megupy.git"])


if __name__ == "__main__":
    main()
