## project_make

a bash script to automatically generate structured project directories with .env ,.gitignore ,git initialization
.Now it has python script with same functions and features as the bash Script .

## features

- folder name , main file name and file extension
- creates .env and adds it to .gitignore.
- Initializes git
- generates package.json and installs TypeScript types.This is only if the extension is js or ts,jsx,tsx
- Linux (or Git bash / WSL on Windows)
- git
- supports js,ts,jsx,tsx,go,py     
check whats new on [changelog](changelog.md) 
## project_make.sh

## installation and usage

1. Clone the repo

```bash
git clone https://github.com/migz-0day/script_vault.git
cd script_vault/devTools/create_project
```

2. make it exaecutable

```bash
chmod +x create-project.sh
```
3. Run the script
```bash
./create-project.sh
```
or whatever name you renamed it
4. to make it accessible globally on your system

```bash
sudo cp create-project.sh /usr/local/bin/create-project
```

# create_project.py
## Getting started
you can clone the repo or use curl

### method one
## Clone the repo

```bash
git clone https://github.com/migz-0day/script_vault.git
cd script_vault/devTools
```

### method two
Only if you want to use this file and not the rest

```powershell
curl.exe -O https://raw.githubusercontent.com/migz-0day/script_vault/master/devTools/createProject/create_project.py
```

## To run
If you cloned

```bash
python devTools/createProject/create_project.py
```

##
To run `create_project.py` from any directory without typing the full path, add a **wrapper function** to your PowerShell profile:

1. Open your PowerShell profile:
   ```powershell
   notepad \$PROFILE
   ```
2. Add the following function (replace the path with the actual location of `create_project.py` on your machine):
   ```powershell
   function create-project {
       python "C:\(\path\to\file\create_project.\)py" @args
   }
   ```
3. Save the file and reload your profile:
   ```powershell
   . \$PROFILE
   ```

example:

```powershell
function nproj { python "C:script_vault\devTools\createProject\create_project.py" @args }
```
