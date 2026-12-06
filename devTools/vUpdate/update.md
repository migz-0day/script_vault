## node_update.py

it simply just updates the package.json by adding the node version.its currently placed to default "node":"=>24.22.1".meaning it adds

```json
 "engines": {
    "node":">=24.22.1"
  },
```

at the end of the package.json.  
To change to desired node version you can change line 6 `TARGET_NODE=">=24.22.1"` to whatever version you want the TARGET_NODE you want.  
No third party dependencies required.

## installation

clone the repo

```bash
 git clone https://github.com/migz-0day/script_vault.git
 cd script_vault/devTools/vUpdate
```
 OR   
To get this specific file use

```bash
curl.exe -O https://raw.githubusercontent.com/migz-0day/script_vault/master/devTools/vUpdate/node_update.py

```

##
To run `node_update.py` from any directory without typing the full path, add a **wrapper function** to your PowerShell profile:

1. Open your PowerShell profile:
   ```powershell
   notepad \$PROFILE
   ```
2. Add the following function (replace the path with the actual location of `node_update.py` on your machine):
   ```powershell
   function create-project {
       python "C:\(\path\to\file\node_update.\)py" @args
   }
   ```
3. Save the file and reload your profile:
   ```powershell
   . \$PROFILE
   ```
