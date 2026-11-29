<div align="center">
  <h1>MeguPy</h1>
  <p>The API differ</p>
  <p><b>v1.1.0: Little diffs lookuper</b></p>
  <img src="imgs/banner.png">
</div>

# Install it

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
make compile
```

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

# About

Tired of needing to EVERY time need to make urgent changes on an API because it changed the response structure while your application in production?

**MeguPy CAN SOLVE IT!**

The idea is a API response differ that can notify you about changes in your APIs

# What it can do NOW

- Register APIs responses:
  - With values or not (for data protection)
  - Personalized request structure
- Compare results:
  - By oldest or just before the last one

# What it WILL do

- Daemon/Cron Job
- Intelligent support for lists
- Notification system
- APIs that requires keys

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

# Mails

## Report-001

If it failed because of something about venv, try:

```bash
sudo apt install python3-venv python3-pip
```
