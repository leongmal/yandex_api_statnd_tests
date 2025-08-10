import sender_stand_request
import data

def get_user_body(first_name):
    current_body=data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body
# print(get_user_body("Aa"))


def positive_assert(body):
    user_body = get_user_body(body)
    user_response = sender_stand_request.post_new_user(user_body)
    assert  user_response.status_code == 201
    assert  user_response.json()["authToken"] != ''

    user_table_response = sender_stand_request.get_users_table()
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
               + user_body["address"] + ",,," + user_response.json()["authToken"]

    assert  user_table_response.text.count(str_user) == 1

def negative_assert_symbol(body):
    user_body = get_user_body(body)
    user_response = sender_stand_request.post_new_user(user_body)
    assert  user_response.json()["code"] == 400
    assert user_response.json()['message'] == "Имя пользователя введено некорректно. " \
                                           "Имя может содержать только русские или латинские буквы, " \
                                           "длина должна быть не менее 2 и не более 15 символов"
def negative_assert_no_first_name(user_body):
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "Не все необходимые параметры были переданы"



def test_create_user_2_letter_in_first_name_get_success_response():
    positive_assert("Па")

def test_create_user_15_letter_in_first_name_get_success_response():
    positive_assert("Ааааааааааааааа")

def test_create_user_1_letter_in_first_name_get_success_response():
    negative_assert_symbol("П")

def test_create_user_16_letter_in_first_name_get_error_response():
    negative_assert_symbol("Ааааааааааааааап")

def test_create_user_english_letter_in_first_name_get_success_response():
    positive_assert("QWErty")

def test_create_user_russian_letter_in_first_name_get_success_response():
    positive_assert("Мария")



def test_create_user_no_first_name_get_error_response():
    negative_assert_no_first_name('')