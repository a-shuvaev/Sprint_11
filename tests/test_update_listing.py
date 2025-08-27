from api.api_listing_methods import ApiListingMethods
from data.answers import AnswersStatusCode
from data.answers import AnswersListing 
from data.data import Data
import allure

class TestUpdateListing:
    
    @allure.title("Тест успешного редактирования созданного объявления")
    def test_update_listing_with_valid_token(self, token,  get_listing_id):
        response = ApiListingMethods.update_listing(token, get_listing_id)
        
        assert response.status_code == AnswersStatusCode.OK
        assert response.json()['id'] == get_listing_id
        assert str(response.json()['price']) == Data.UPDATE_LISTING_DATA['price']

    @allure.title("Тест неуспешного редактирования объявления другим пользователем")
    def test_update_listing_without_auth(self, token_another_user, get_listing_id):
        response = ApiListingMethods.update_listing(token_another_user, get_listing_id)

        assert response.status_code == AnswersStatusCode.UNAUTHORIZED 
        assert response.json()['message'] == AnswersListing.ERROR_UPDATE_LISTING_WITHOUT_AUTH