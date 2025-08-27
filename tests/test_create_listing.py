from api.api_listing_methods import ApiListingMethods
from data.answers import AnswersStatusCode
from data.data import Data
import allure

class TestCreateListing:

    @allure.title("Тест успешного создания объявления")
    def test_create_listing_created_successfully(self, token):
        response = ApiListingMethods.create_listing(token, Data.CREATE_LISTING_DATA)
        
        assert response.status_code == AnswersStatusCode.CREATED 
        assert response.json()['id'] > 0