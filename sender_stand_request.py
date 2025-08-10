import requests
import configuration
import data
from pprint import pprint

def get_docs():
    return requests.get(configuration.URL_SERVICE+configuration.DOC_PATH)
response = get_docs()
print(response.status_code)

def get_logs():
    return requests.get(configuration.URL_SERVICE+configuration.LOG_MAIN_PATH,
                        params=("count=7"))
response =get_logs()
print(response.status_code)
print(response.text)

def get_users_table():
    return requests.get(configuration.URL_SERVICE+configuration.USERS_TABLE_PATH,
                        headers=data.headers )
response =get_users_table()
print(response.status_code)
print(response.text)
#
def post_new_user(body):
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json=body,
                         headers=data.headers
    )
response = post_new_user(data.user_body)
print(response.status_code)
print(response.json())
