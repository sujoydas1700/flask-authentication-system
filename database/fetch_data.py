import pandas as pd
def match_data(user_id,password):
    df = pd.read_csv('database/data.csv',dtype={"user_id":str,"password":str})

    # check the id is valid or not
    if user_id in df['user_id'].values:

        # fetch actual password
        actual_ps = df.loc[df['user_id'] == user_id,"password"].values[0]

        # match password with actual password
        if password == actual_ps:
            # log in
            return True
        else:
            # wrong password
            return False
    else:
        # user id invalid
        return False