The current script directory is `devTools/`. The repository also contains a legacy `developerTools/` directory.
## script_vault
**A collection of useful scripts,tools and automation utilities.**

- The repository currently includes 6 scripts: 4 Python scripts and 2 Bash scripts.
- visit [CHANGELOG.md](changelog.md) to see what's new.

## Languages

- Bash
- Python

| script file | os  | use   |
| :--- | :--: | :--- |
| [create_project.py](devTools/createProject/create_project.py) |     | creates a folder and files containing the desired language depending on extension this includes modules/packages/crates |
| [create_project.sh](devTools/createProject/create_project.sh) |     | same as create_project.py                                                                                               |
| [git_to.py](devTools/gitAutomation/autoGit/git_to.py)         |     | automates git commit and push                                                                                           |
| [system.sh](systemAdmin/system.sh)                            |     | gives information about your linux distro including user,hostname,cpu information and disk usage                        |
| [node_update.py](devTools/vUpdate/node_update.py)             |     | quickly adds or updates node version.|        
| [add_script.py](./add_script.py)|          |adds a script using the name and file path you provide |


**The `os` column lists the operating systems each script has been tested on. The project currently documents Linux support. See [issue #1](https://github.com/migz-0day/script_vault/issues/1) for platform-related notes.**

## Getting started

<!--![NOTE]
folder structure
```text
script_vault/
├── Tests/
├── devTools/
|     ├──createProject
|     |   ├──
└── systemAdmin/
```-->

## 1.Clone the repo

```bash
git clone https://github.com/migz-0day/script_vault.git
cd script_vault
```
## To run
Recommended method: method 3.
### method 1   
for python files
```bash
python devTools/createProject/create_project.py

python devTools/gitAutomation/autoGit/git_to.py

python devTools/vUpdate/node_update.py
```
for bash files
```bash
bash devTools/createProject/create_project.sh
bash systemAdmin/system.sh
```
### method 2
To be able to run it from any directory without typing full path add the following wrapper functions to your Powershell profile    
    
1. Open your PowerShell profile:
   ```powershell
   notepad \$PROFILE
   ```
2. Add the following function (replace the path with the actual location of `create_project.py`,`git_to.py`,`node_update.py` on your machine):
![NOTE] 
 you can change the names `newproject`,`autogit`,`nodeupt` to whatever name you want  
   ```powershell
   function newproject {
       python "C:\(\path\to\file\create_project.\)py" @args
   }
   ```

   ```powershell
   function outogit {
       python "C:\( devTools/gitAutomation/autoGit/git_to.\)py" @args
   }
   ```
   ```powershell
   function nodeupt {
       python "C:\( devTools/vUpdate/node_update.\)py" @args
   }
   ```
   
3. Save the file and reload your profile:
   ```powershell
   . \$PROFILE
   ```
### method 3
### add_script.py
this is same as method 2 but you do it once you just use the automation file that does method 2

1. Open your PowerShell profile:
   ```powershell
   notepad \$PROFILE
   ```
2. Add the following function (replace the path with the actual location of `add_script.py` on your machine): its on the script_vault directory.Also the addscript name can be changed to whatever you want.      
[add_script.py](add_script.py)
   ```powershell
   function addscript {
       python "C:\(\add_script.\)py" @args
   }
3. Save the file and reload your profile:
   ```powershell
   . \$PROFILE
   ```

so according to the name you used like `addscript` you just use that as the command to run the file the you have to answer the questions such as the path of the file you want to automate.   
Below is just an example of what happens when add_script.py is run  

![add_script_example](./assets/add_script.png)
    

## contributing
contributions are welcomed:
You can contribute by:

- submitting a new script.
- Fixing bugs.
- Adding,correcting documentation or usage examples.
- Writing tests
- Suggesting new tools or categories.

## Before submitting a contribution:

 1. check whether a similar script exists (if it uses a different language(go,powershell)it's acceptable).  
 2. place your script in appropriate category if any.  
 3. include a clear description and usage instruction.  
 4. document dependencies and supported platforms.  
 5. Test your script and remove secrets or personal information.  
 6. View [CONTRIBUTING](CONTRIBUTING.md) for more details.

## security

Scripts in this repository may affect files, systems, networks, or other resources depending on their functionality.

- review code before executing it.
- use security tools on systems you own
  contributors should explain any potentially destructive actions.

## script Documentation

each script should include enough information for others to understand and use it.
**should state:**

- purpose
- requirements and dependencies if any
- supported operating system
- usage and examples
- configuration
- safety considerations

## license
This project is distributed under the MIT license .See [LICENSE](LICENSE) for the applicable terms.
