from connection import Conducted
import time

session = Conducted('pavel')
session.connection()


comand = ' '
while comand:
    comand = input()
    stdin, stdout, stderr = session.ssh.exec_command(comand, get_pty=True)
    stdin.write("87911\n")
    stdin.flush()  # Принудительная отправка

    try:
        print(str(stdout.read().decode()).rstrip())
    except Exception as e:
        print(f"Ошибка: {e}")



session.close()

