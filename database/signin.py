import pandas as pd
def create_new_user_id(user_id,password,user_name):
    
    # fetch the data
    df = pd.read_csv('database/data.csv',dtype={"user_id":str,"password":str})

    # new user id and password
    new_data = {
        "user_id" : user_id,
        "password" : password,
        "name" : user_name
    }

    # update database
    df.loc[len(df)+1] = new_data
    df.to_csv('database/data.csv',index=False)