import json
import sys 
import os 

with open("user_data.json" , "r") as file: 
    user_data = json.load(file) 

# get username or machinename
# user_machine = os.getlogin() ne marche pas si lance depuis vs code
user_machine = os.environ.get("USER") or os.environ.get("USERNAME")
json_dict = {}

with open("packages/company_vars.json" , "w") as env_file: 
    for user in user_data: 
        if user_machine in user_data[user].values(): 
            print("user found ,setting env variables")
            print(user_data[user])
            json_dict["env"] = [{"USER_ID" :str(user_data[user]["id"])}]
            json.dump(json_dict , env_file , indent=4)
