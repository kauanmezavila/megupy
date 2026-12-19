<div align="center">
  <h1>MeguPy</h1>
  <p>The API differ</p>
  <p><b>v2.1.0: GET APIs guard</b></p>
  <img src="imgs/banner.png">
</div>

# About

Tired of needing to EVERY time need to make urgent changes on an API because it changed the response structure while your application in production?

**MeguPy CAN SOLVE IT!**

The idea is a API response differ that can notify you about changes in your APIs

> **P.S.: Support to ONLY GET methods**

# What it can do NOW

- Register APIs responses:
  - With values or not (for data protection)
  - Personalized request structure
- Compare results:
  - By oldest or just before the last one
- Daemon/Cron Job:
  - Set a registers and compare cron job on your PC
  - It can send the modifications on your email
- Personalized requests:
  - Set a personalized request body, params and header

# What it WILL do

- Intelligent support for lists

# Install it

## Prebuilt executables

Download the executable for your operating system from the [MeguPy Releases page](https://github.com/kauanmezavila/megupy/releases).

## Quick Install

If you already have pipx, just run:

```bash
pipx install git+https://github.com/kauanmezavila/megupy.git
```

## Manual Install

Clone the repo

```bash
git clone https://github.com/kauanmezavila/megupy && cd megupy
```

Then install globally using Pipx

```bash
pipx uninstall megupy && pipx install .
```

Or, if you have `make` installed, just run:

```bash
make install
```

> "You got a mail!" Want to update OR maked changes on the code and wants to try? Click [Here](#report-003)

Install Pipx if you don't have it:

- [Windows](#windows)
  - [With Scoop](#with-scoop)
  - [withou Scoop](#without-scoop)

- [MacOS](#macos)

- [Linux](#linux)
  - [Without package manager](#without-package-manager)
    - [Using Python Pip](#using-python-pip)
    - [PEP 668](#pep-668)
  - [With package manager](#with-package-manager)
    - [Ubuntu / Debian / Fedora](#ubuntu--debian--fedora)
    - [Arch Linux / Manjaro / EndeavourOS](#arch-linux--manjaro--endeavouros)
    - [openSUSE (Leap / Tumbleweed)](#opensuse-leap--tumbleweed)
    - [RHEL / CentOS / AlmaLinux / Rocky Linux](#rhel--centos--almalinux--rocky-linux)

### Windows

#### With Scoop

```bash
scoop install pipx
pipx ensurepath
```

#### Without Scoop

```bash
py -m pip install --user pipx || python3 -m pip install --user pipx
.\pipx.exe ensurepath
```

### MacOS

```bash
brew install pipx
pipx ensurepath
```

### Linux

#### Without package manager

##### Using python pip

```bash
python3 -m pip install --user pipx
python3 -m pipx ensurepath
```

##### PEP 668

```bash
python3 -m venv ~/.local/share/pipx-venv
~/.local/share/pipx-venv/bin/pip install pipx
ln -s ~/.local/share/pipx-venv/bin/pipx ~/.local/bin/pipx
pipx ensurepath
```

#### With package manager

##### Ubuntu / Debian / Fedora

```bash
sudo apt update
sudo apt install pipx
pipx ensurepath
```

> "You got a mail!" Got an error about venv? Click [Here](#report-001)

##### Arch Linux / Manjaro / EndeavourOS

```bash
sudo pacman -S python-pipx
pipx ensurepath
```

##### openSUSE (Leap / Tumbleweed)

```bash
sudo zypper install python3-pipx
pipx ensurepath
```

##### RHEL / CentOS / AlmaLinux / Rocky Linux

```bash
sudo dnf install pipx
pipx ensurepath
```

# Utils

## Personalized request strucuture

To pass personalized header, params, and body, you can create a .json like this:

```json
{
  "headers": {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json"
  },
  "params": {
    "page": 1,
    "limit": 10
  },
  "body": {
    "name": "Anon",
    "active": true
  }
}
```

Headers defines the header; params, the params; and body, the body as well.

## Cron Job

MeguPy can deploy cron verifications job on your, just set the [job.json](#job-json-strucuture) and a [structure.json](#personalized-request-strucuture) for each API

| Supported Time **Type** | Supported Time **Values**                                    |
| ----------------------- | ------------------------------------------------------------ |
| seconds:N               | Any Integer                                                  |
| minutes:N               | Any Integer                                                  |
| hours:N                 | Any Integer                                                  |
| time:HH:MM              | HH=0-24 (Any day VALID hour) MM=00-59 (Any day VALID minute) |
| day:N                   | Any valid day of the month, 1-31                             |
| week:N                  | Any valid weekday, 1 = Monday through 7 = Sunday             |

> "You got a mail!" Make sure how to set the structure.json path, Click [Here](#report-002)

Install the background service with the jobs configuration:

```bash
megupy service install --config /path/to/jobs.json
```

Configure SMTP email notifications (settings are saved in `~/.MeguPy/.env`):

```bash
megupy setup --email smtp@email.com --password your-smtp-password --receive=True --recipient alerts@email.com
```

`--recipient` is optional; without it, notifications go to the SMTP email address.
Set `--receive=False` to disable change notification emails. When enabled, MeguPy
sends an email when a scheduled job detects added, removed, or modified API fields.
Each `setup` run sends a test email; if it fails, the command prints the error and
exits with a failure status while keeping the saved settings for correction.

Manage the installed service:

```bash
megupy service status
megupy service start
megupy service stop
```

## Job json strucuture

Make sure to follow this structure

```json
{
  "jobs": {
    "product-api": {
      "url": "https://api.store.com",
      "structure": "~/structures/products/structure.json",
      "time": "minutes:30"
    },
    "payments-api": {
      "url": "https://api.gateway.cash",
      "structure": "~/structures/gateway/structure.json",
      "time": "seconds:30"
    },
    "backend-api": {
      "url": "https://backend.host.com",
      "structure": "~/structures/backend/structure.json",
      "time": "time:8:05"
    },
    "service-api": {
      "url": "https://service.com",
      "structure": "~/structures/service/structure.json",
      "time": "time:17:00"
    },
    "database-api": {
      "url": "https://database.com",
      "structure": "~/structures/database/structure.json",
      "time": "day:5"
    },
    "random-api": {
      "url": "https://api.fun.com",
      "structure": "~/structures/database/structure.json",
      "time": "week:1"
    }
  }
}
```

# Mails

## Report-001

If it failed because of something about venv, try:

```bash
sudo apt install python3-venv python3-pip
```

## Report-002

The structure path is resolved **relative to the jobs JSON file**.
Unless it starts with `~` or is absolute.

## Report-003

To update, just run:

```bash
megupy update
```

If you have `make` installed, run on the code folder

```bash
make compile
```

Other way to update, run on the folder:

```bash
make update
```
