from api.api_listing_methods import ApiListingMethods
from data.answers import AnswersStatusCode
from data.answers import AnswersListing
import allure


class TestDeleteListing:

    @allure.title("Тест успешного удаления объявления")
    def test_delete_listing_successfully_deleted(self, token, get_listing_id):
        response = ApiListingMethods.delete_listing(token, get_listing_id)

        assert response.status_code == AnswersStatusCode.OK 
        assert response.json()['message'] == AnswersListing.SUCCESSFUL_LISTING_DELETE