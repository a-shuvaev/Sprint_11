from data.urls import Urls
from data.data import Data
from requests_toolbelt import MultipartEncoder
import requests


class ApiListingMethods:
    @staticmethod
    def create_listing(token, data):
        payload = MultipartEncoder(fields=Data.CREATE_LISTING_DATA)
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": payload.content_type
        }
        response = requests.post(Urls.CREATE_LISTING_URL, headers=headers, data=payload)
        
        return response

    @staticmethod
    def update_listing(token, listing_id):
        payload = MultipartEncoder(fields=Data.UPDATE_LISTING_DATA)
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": payload.content_type
        }
        response = requests.patch(f'{Urls.UPDATE_LISTING_URL}{listing_id}', headers=headers, data=payload)

        return response

    @staticmethod
    def delete_listing(token, listing_id):
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json"
        }
        response = requests.delete(f'{Urls.DELETE_LISTING_URL}{listing_id}', headers=headers)

        return response