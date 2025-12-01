import requests
from datetime import datetime

pixela_endpoint = "https://pixe.la/v1/users"
pixela_username = #Enter your username here
pixela_token = # Enter token here

pixela_parameters = {
    "token": #Enter your token here,
    "username": #pixela_username,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}

# CONFIGURE YOUR HABITS TRACKER HERE 
graph_endpoint = f"{pixela_endpoint}/{pixela_username}/graphs"
pixela_graph_config = {
    "id": "graph1",
    "name": "Programming_Graph",
    "unit": "minutes",
    "type": "int",
    "color": "momiji"
}
pixela_headers = {
    "X-USER-TOKEN": pixela_token
}
pixela_graphID = "graph1"

requests.post(url=graph_endpoint, json=pixela_graph_config, headers=pixela_headers)

today = datetime.now()
pixela_post_endpoint = f"{pixela_endpoint}/{pixela_username}/graphs/{pixela_graphID}"
pixela_post_params = {
    "date": today.strftime("%Y%m%d"),
    "quantity": input("How many minutes did you program today?\n"),
}

response = requests.post(url=pixela_post_endpoint, json=pixela_post_params, headers=pixela_headers)
print(response.text)

# update_endpoint = f"{pixela_endpoint}/{pixela_username}/graphs/{pixela_graphID}/{today.strftime('%Y%m%d')}"
# new_pixel_data = {
#     "quantity": "110"
# }
#
# requests.post(url=update_endpoint, json=new_pixel_data, headers=pixela_headers)
