from api.api_user_methods import ApiUserMethods
from data.answers import AnswersStatusCode
import allure


class TestSignInUser:

    @allure.title("Тест успешной авторизации ранее зарегестрировашегося пользователя")
    def test_auth_user_successful(self, generate_user_data, register_user):
        response = ApiUserMethods.auth_user(generate_user_data['email'], generate_user_data['password'])
        
        assert response.status_code == AnswersStatusCode.CREATED 
        assert response.json()['user']['id'] > 0