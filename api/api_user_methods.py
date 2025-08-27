from data.urls import Urls
from data.data import Data
import requests


class ApiUserMethods:
    @staticmethod
    def register_user(email, password):
        response = requests.post(Urls.REGISTER_URL,
                                 json={"email": email,
                                       "password": password, 
                                       "submitPassword": password})
        return response

    @staticmethod
    def auth_user(email, password):
        response = requests.post(Urls.AUTH_URL,
                                 json={"email": email,
                                       "password": password})
        return response