compile:
	pipx uninstall megupy && pipx install --force .

install:
	pipx install --force .

update:
	pipx uninstall megupy && pipx install git+https://github.com/kauanmezavila/megupy.git || pipx install git+https://github.com/kauanmezavila/megupy.git