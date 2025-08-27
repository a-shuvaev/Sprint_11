from data.data import Data
from api.api_listing_methods import ApiListingMethods
from api.api_user_methods import ApiUserMethods
from helpers.generate_data import GenerateData
import pytest


@pytest.fixture
def generate_user_data():
    email = GenerateData().generate_email()
    password = GenerateData().generate_password()
    
    payload = {
        "email": email,
        "password": password}
    
    return payload

@pytest.fixture
def register_user(generate_user_data):
    return ApiUserMethods.register_user(generate_user_data["email"], generate_user_data["password"])

@pytest.fixture
def token(register_user):
    token = register_user.json()["access_token"]["access_token"]
    return token

@pytest.fixture
def token_another_user():
    email = GenerateData().generate_email()
    password = GenerateData().generate_password()
    response = ApiUserMethods.register_user(email, password)
    return response.json()["access_token"]["access_token"]

@pytest.fixture
def get_listing_id(token):
    response = ApiListingMethods.create_listing(token, Data.CREATE_LISTING_DATA)
    return response.json()["id"]