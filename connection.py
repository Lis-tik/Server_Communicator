import paramiko
from dotenv import load_dotenv
import os

class Conducted:
    def __init__(self, config_name):
        self.config_name = config_name
        self.config = self.getData()
        self.ssh = None

    def getData(self):
        load_dotenv(f'./host_configs/{self.config_name}.env')

        config = {
            'hostname':os.getenv("hostname"),
            'port':os.getenv("port"),
            'username':self.config_name,
            'password':os.getenv("password"),
            'timeout':30,          # Таймаут подключения (сек)
            'banner_timeout':30,   # Таймаут чтения баннера
            'auth_timeout':30      # Таймаут аутентификации
        }
        
        return config

    def connection(self):
        self.ssh = paramiko.SSHClient()
        self.ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        try:
            self.ssh.connect(**self.config)
            print(f'Вы успешно подключились к серверу {self.config['hostname']}!')
        except Exception as e:
            print(f"Ошибка: {e}")


    def close(self):
        self.ssh.close()



if __name__ == '__main__':
    debug = Conducted('pavel')
    debug.connection()
