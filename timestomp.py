import os
import sys
import time
import subprocess
from colorama import init, Fore, Style
from datetime import datetime

def timestamp():
    current_time = datetime.now().strftime("%H:%M:%S")
    return f" {Fore.WHITE}[{Fore.MAGENTA}{current_time}{Fore.WHITE}]{Style.RESET_ALL}"

init()

def run(cmd):
    completed = subprocess.run(["powershell", "-Command", cmd], capture_output=True, text=True)
    if completed.returncode != 0:
        print(f"{Fore.RED}PowerShell command failed{Style.RESET_ALL}")
        print(f"{Fore.RED}{completed.stderr}{Style.RESET_ALL}")
    return completed

def timespoof(path, date, time):
    command = f'$newDate = [datetime]::ParseExact(\'{date} {time}\', \'yyyy-MM-dd HH:mm:ss\', $null); Set-ItemProperty -Path \'{path}\' -Name LastWriteTime -Value $newDate; Set-ItemProperty -Path \'{path}\' -Name LastAccessTime -Value $newDate; Set-ItemProperty -Path \'{path}\' -Name CreationTime -Value $newDate;'
    run(command)
    
def clear():
    if sys.platform == "win32":
        os.system("cls")
    else:
        os.system("clear")

def title(title_text):
    if sys.platform == "win32":
        os.system(f"title {title_text}")

if __name__ == "__main__":
    clear()
    title("TimeStomper")
    

    while True:
        try:
            path = input(f"{timestamp()} {Fore.WHITE}Enter the path to the file: {Style.RESET_ALL}")
            if not os.path.exists(path):
                print(f"{timestamp()} {Fore.RED}Invalid File Path.{Style.RESET_ALL}")
            else:
                break
        except Exception:
            print(f"{timestamp()} {Fore.RED}Invalid File Path.{Style.RESET_ALL}")

    while True:
        try:
            date = input(f"{timestamp()} {Fore.WHITE}Enter the date to spoof (YYYY-MM-DD): {Style.RESET_ALL}")
            if int(date[:4]) <= 1600:
                print(f"{timestamp()} {Fore.RED}Time minimum is 1601-01-01.{Style.RESET_ALL}")
            else:   
                datetime.strptime(date, '%Y-%m-%d')
                break
        except ValueError:
            print(f"{timestamp()} {Fore.RED}Invalid Date Format. Please use YYYY-MM-DD.{Style.RESET_ALL}")


    while True:
        try:
            time = input(f"{timestamp()} {Fore.WHITE}Enter the time to spoof (hh:mm:ss): {Style.RESET_ALL}")
            datetime.strptime(time, '%H:%M:%S')
            break
        except ValueError:
            print(f"{timestamp()} {Fore.RED}Invalid Time Format. Please use hh:mm:ss.{Style.RESET_ALL}")

    timespoof(path, date, time)
    
    print(f"\n{timestamp()} {Fore.GREEN}Timestamps successfully spoofed!{Style.RESET_ALL}")
    
    file_info = os.stat(path)
    print(f"{timestamp()} {Fore.CYAN}New Creation Time: {datetime.fromtimestamp(file_info.st_ctime).strftime('%Y-%m-%d %H:%M:%S')}{Style.RESET_ALL}")
    print(f"{timestamp()} {Fore.CYAN}New Modification Time: {datetime.fromtimestamp(file_info.st_mtime).strftime('%Y-%m-%d %H:%M:%S')}{Style.RESET_ALL}")
    print(f"{timestamp()} {Fore.CYAN}New Access Time: {datetime.fromtimestamp(file_info.st_atime).strftime('%Y-%m-%d %H:%M:%S')}{Style.RESET_ALL}")
    input()