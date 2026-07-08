import requests
import datetime as dt

create_account_endpoint = "https://pixe.la/v1/users"

TOKEN = "8ternityX"
USERNAME = "ron2004"
GRAPH_NAME = "graph2"

USER_ACCOUNT_PARAMS ={
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}

CREATE_GRAPH_PARAMS ={
    "id": GRAPH_NAME,
    "name": "CyclingCounter1",
    "unit": "Km",
    "type": "float",
    "color": "sora"
}

ACC_HEADER = {
    "X-USER-TOKEN": TOKEN
}

now = dt.datetime.now()
DATE = now.strftime("%Y%m%d")


POST_PIXEL_PARAMS = {
    "date": DATE,
    "quantity": "1"
}

UPDATE_DATA = {
    "quantity": "5.6"
}

# response = requests.post(url=create_account_endpoint, json=USER_ACCOUNT_PARAMS)
# print(response.text)

create_graph_endpoint = f"{create_account_endpoint}/{USERNAME}/graphs"

# response_graph = requests.post(url=create_graph_endpoint, json=CREATE_GRAPH_PARAMS, headers=ACC_HEADER)
# print(response_graph.text)

# post_pixel_endpoint = f"{create_graph_endpoint}/{GRAPH_NAME}"
# response = requests.post(url=post_pixel_endpoint, json=POST_PIXEL_PARAMS, headers=ACC_HEADER )
# print(response.text)

# update_pixel_endpoint = f"{create_graph_endpoint}/{GRAPH_NAME}/{DATE}"
# response = requests.put(url=update_pixel_endpoint, json=UPDATE_DATA, headers=ACC_HEADER )
# print(response.text)

delete_pixel_endpoint = f"{create_graph_endpoint}/{GRAPH_NAME}/{DATE}"
response = requests.delete(url=delete_pixel_endpoint, headers=ACC_HEADER )
print(response.text)