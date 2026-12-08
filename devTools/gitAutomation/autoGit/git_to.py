#!/usr/bin/env python3
"""
v1.2.0
adds a gitignore file if doesnt exixts and adds any forgotten sensitive file or folder in gitignore
"""

import subprocess
import sys 
import os
import re
import urllib.request
import time

CURRENT_VERSION="1.2.0"

def updates():
    try:
      url="https://raw.githubusercontent.com/migz-0day/script_vault/refs/heads/master/devTools/gitAutomation/autoGit/changelog.md"
      req=urllib.request.Request(
         url,
         headers={"User-Agent":"changelog-check"}
      )
      with urllib.request.urlopen(req,timeout=3) as response:
         first_line=response.readline().decode().strip()
         match=re.search(r"\[v\s*([\d\.]+)\]",first_line)

         if match:
            latest_git=match.group(1)
            if latest_git != CURRENT_VERSION:
               print(f"[*] Update available: v{latest_git}.You are using v{CURRENT_VERSION}")
               print("run 'git pull' to get the update")
    except Exception:
       pass

def issue():
    gitto_issue_url="https://github.com/migz-0day/script_vault/issues/new"
    issue_url=f"{gitto_issue_url}?title=New+Report:+a+bug+on+git_to.py+&body=Hi+i+found+a+bug+in+/+at"
    print(f"\nPlease open an issue to report a bug or a problem you encounterd here:\n{issue_url}\n")
    

def help():
 print("=+=+=+=+=+=+=+= HELP +=+=+=+=+=+=+=+=+=")  
 issue()
 print("checking version updates ...")
 
 is_update=updates()
 time.sleep(3)
 if is_update:
    updates() 
 else:
    print("No updates found")

 while True:
  print("....h.e.l.p.....\n[B] To go back\n[X] To exit\n[H] Help")
  choice=input("\n[git_to/Help] $>:").lower().strip()
  if choice == "b":
     return
  if choice == "x":
     print("Bye...")
     sys.exit(0)
  else:
     print("invalid")


def run_cmd(command):
    result=subprocess.run(command, text=True, shell=True)
    if result.returncode != 0:
        print(f"\n command failed: {' '.join(command)}")
        sys.exit(1)

def is_repo():
    res=subprocess.run("git rev-parse --is-inside-work-tree",shell=True,capture_output=True,text=True)
    return res.returncode == 0 

def gitignore_check_add():
    gitignore_path=".gitignore"
    ignored_items = [
        "node_modules/",
        "__pycache__/",
        "*.env",
        "*.env",
        "venv/"
        "env/"
        ".DS_Store",
        "*.log"
    ]
    existing_items = ""

    if os.path.exists(gitignore_path):
        with open(gitignore_path,"r",encoding="utf-8",errors="ignore") as f:
            existing_items=f.read()

    new_items= []
    for item in ignored_items:
        if item not in existing_items:
            new_items.append(item)

    if new_items:
        print(f"\n [+] Adding sensitive folders/files to gitignore.\nThe following are being added {new_items}")
        with open(gitignore_path,"a",encoding="utf-8") as f:
            if existing_items and not existing_items.endswith("\n"):
                f.write("\n")

            f.write("# Added \n")
            for item in new_items:
                f.write(f"{item}\n")


def commit():
    print("=*"*25)
    print("[**] checking git status")
    print("running (git status --short)")
    run_cmd(["git", "status", "--short"])
    
    status=subprocess.run(["git", "status", "--porcelain"],capture_output=True,text=True,shell=True)
    if not status.stdout.strip():
        print("\n[*]working tree clean.Nothing to commit")
        input("\n[*]press enter to exit...")
        sys.exit(0)

    commit_msg=input("\n[*] Enter commit message: ").strip()
    if not commit_msg:
        print("[!]commit message can't be empty.Aborting ")
        input("\n[*]press enter to exit...")
        sys.exit(1)

    gitignore_check_add()
    branch_cmd = subprocess.run(["git","rev-parse","--abbrev-ref","HEAD"],capture_output=True,text=True,shell=True)
    branch=branch_cmd.stdout.strip()

    print("\n [1/4] (git add .) stagging changes...")
    run_cmd(["git","add","."])

    print(f"[2/4](git commit -m '{commit_msg}') committing {commit_msg}...")
    run_cmd(["git","commit","-m",f'{commit_msg}'])

    print(f"[3/4](git pull --rebase origin {branch})pulling latest from origin {branch}...")
    run_cmd(["git","pull","--rebase","origin",branch])

    print(f"[4/4](git push origin {branch}) pushing to origin {branch}...")
    run_cmd(["git","push","origin",branch])

    print("*"*8)
    print("\n[*]success all changes are synced to github.")
    print("++S++C++R++I++P++T+++++V++A++U++L++T")
    input("\n[*]press Enter to exit...")


def main():
    print("="*9,"S C R I P T   V A U L T","="*9)
    try:
      while True:
        choice=input("[H] help\n[C] to continue with commit \n\n[git_to] $>:").strip().lower()
        if choice == "c":
            commit()
        elif choice == "h":
            help()
        if choice == "x":
          print("Bye...")
          sys.exit(0)
        else:
            print("invalid input")
    except KeyboardInterrupt :
        print("[*] Aborting!...")

if __name__=="__main__":
    updates()
    main()

