## git_to.py

Check [changelog](changelog.md) to see whats new

### features

- automatically commits your new changes this is only when you run the command
  - the following commads run

```bash
      git status --short
      git status --porcelain
      git rev-parse --abbrev-ref HEAD
      git add .
      git commit -m
      git pull --rebase origin branch
      git push origin branch
```

- branch is a variable that holds the branch you currently are in which is obtained via
  git rev-parse --ref HEAD.

## installation

### method 1 clone the repo
```bash
 git clone https://github.com/migz-0day/script_vault.git
 cd script_vault/devTools/gitAutomation/autoGit
```
### method 2 for only this file 

```bash
curl.exe -O https://raw.githubusercontent.com/migz-0day/script_vault/master/devTools/gitAutomation/autoGit/git_to.py
```

##
To run `git_to.py` from any directory without typing the full path, add a **wrapper function** to your PowerShell profile:
To get other methods on doing this check [README](../../../README.md)
1. Open your PowerShell profile:
   ```powershell
   notepad \$PROFILE
   ```
2. Add the following function (replace the path with the actual location of `git_to.py` on your machine):
   ```powershell
   function create-project {
       python "C:\(\path\to\file\git_to.\)py" @args
   }
   ```
3. Save the file and reload your profile:
   ```powershell
   . \$PROFILE
   ```
