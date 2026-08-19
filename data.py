from random import randint
from string import ascii_letters, digits
from random import choice


TIMEOUT = 10


class Person:
    user_name = 'Саргсян С.Т.'


class RandomData:

    @staticmethod
    def generate_email():
        random_number = randint(100, 999)
        return f'sargsyan_st_46_{random_number}@yandex.ru'

    @staticmethod
    def generate_password(length=10):
        symbols = ascii_letters + digits
        return ''.join(choice(symbols) for _ in range(length))

    @classmethod
    def generate_user(cls):
        return {
            'name': Person.user_name,
            'email': cls.generate_email(),
            'password': cls.generate_password(),
        }
