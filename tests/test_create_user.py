from api.api_user_methods import ApiUserMethods
from data.answers import AnswersUser
from data.answers import AnswersStatusCode
import allure

class TestCreateUser:

    @allure.title("Тест успешной регистрации нового пользователя")
    def test_create_user_successful(self, generate_user_data):
        response = ApiUserMethods.register_user(generate_user_data['email'], generate_user_data['password'])
        
        assert response.status_code == AnswersStatusCode.CREATED 
        assert response.json()['user']['id'] > 0

    @allure.title("Тест неуспешной регистрации пользователя с использующимся email")
    def test_create_existing_user(self, generate_user_data, register_user):
        response = ApiUserMethods.register_user(generate_user_data['email'], generate_user_data['password'])
        
        assert response.status_code == AnswersStatusCode.BAD_REQUEST 
        assert response.json()['message'] == AnswersUser.ERROR_REGISTER_EMAIL_IS_USE