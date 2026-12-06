"""
v1.0.0
NOTE currently this file(v1.0.0) has no changelogs or update reminders you are encouraged to check available 
version in https://github.com/migz-0day/script_vault/add_s.py  for the available version in add_s.py
You should also open an issue if you encouter a problem or have a request on what to be included
go scripts won`t run
"""

import os
import subprocess
import  sys

def powershell_profile_path():
    try:
        result=subprocess.run(["powershell", "-command", "$PROFILE"],text=True,capture_output=True,check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print("could not get powershell $PROFILE path",e)
        sys.exit(1)

def add_shortcut():
    print("="*4,"s","="*4,"c","="*4,"r","="*4,"i","="*4,"p","="*4,"t","="*4, 
          "="*4,"v","="*4,"a","="*4,"u","="*4,"l","="*4,"t","="*4)
    name = input("[+] enter command name on how you wil be calling the script (e.gitscan) :").strip()
    if not name:
        print("[!] command cannot be empty. Aborting! ")
        sys.exit(1)

    file_path = input("[+] Enter full path to the script (e.g C:\\path\\to\\the\\script\\you\\want.py): ").strip()
    file_path = file_path.strip('"').strip('"')
    if not os.path.exists(file_path):
        print(f"\n[!] warning file '{file_path}' does not exist!")
        confirm = input("[?] do you still want to continue? (y/n): ").strip().lower()
        if confirm != 'y':
            print("[!] Aborted ")
            sys.exit(0)

    exec = os.path.splitext(file_path)[1].lower()
    if exec == ".py":
        runner = "python"
    elif exec == ".ps1":
        runner = "powershell -File"
    elif exec in [".bat",".cmd"]:
        runner ==  go_func 
    else:
        runner == "python"

    func_line = f'function {name} {{ {runner} "{file_path}" $args }}'
    go_func = f'function {name}.exe {{"{file_path}" $args}}'
    profile_path = powershell_profile_path()

    profile_dir = os.path.dirname(profile_path)
    if not os.path.exists(profile_dir):
        os.makedirs(profile_dir,exist_ok=True)
    try:
        if exec == "go":
            with open(profile_path,"a",encoding="utf-8") as f:
                f.write(f"\n{go_func}\n")

        with open(profile_path,"a",encoding="utf-8") as f:
            f.write(f"\n{func_line}")
    except Exception as e:
        print("[!] error writing to profile :",e)
        sys.exit(1)

    print("\n"+"="*15,"s-c-r-i-p-t--v-a-u-l-t"+"="*15)
    print("[*] SUCCESS shortcut added to your powershell profile.")
    print(f"[*] profile location: {profile_path}")
    print(f"[*] command added: {func_line}")
    print("+="*50)
    print(f"To use the new coomand in current terminal run \n. $PROFILE \n or {name}\n")

if __name__ == "__main__":
    add_shortcut()
