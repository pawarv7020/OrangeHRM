import configparser

config =configparser.RawConfigParser()

config.read("D:\\pro\\OrangeHRM\\Confguraion\\config.ini")


class Readconfig:

    @staticmethod
    def read_orangeHRM_login_url():
        login_url = config.get("login url","orangeHRM_login_url")
        return login_url

    @staticmethod
    def read_username():
        username = config.get("login details","username")
        return username

    @staticmethod
    def read_password():
        password = config.get("login details","password")
        return password
