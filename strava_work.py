from stravalib import Client
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import json

MY_STRAVA_CLIENT_ID = 205979
MY_STRAVA_CLIENT_SECRET = '373faaa9c6a52f8c724469ad007b8567f2653785'


renew = 0
if renew:
    client = Client()
    url = client.authorization_url(
        client_id=MY_STRAVA_CLIENT_ID,
        redirect_uri='http://127.0.0.1' ,
    )
    print(url)

    exit()

get_token = 0
if get_token:
    client = Client()
    token_response = client.exchange_code_for_token(
        client_id=MY_STRAVA_CLIENT_ID, client_secret=MY_STRAVA_CLIENT_SECRET,
        code='37250ab83fe86ca1070470f2b9a3409d42e7685b'
    )
    # The token response above contains both an access_token and a refresh token.
    access_token = token_response["access_token"]
    refresh_token = token_response["refresh_token"]  # You'll need this in 6 hours
    # access_token = '5a1a375436344c2ecd04615c444d76c62ee6bdbe'
    # ccf06b3a91aaaf7c59ddb3252441a9190ae3e7af
    print(access_token, refresh_token)

    exit()

def refesh():
    with open('tokens.txt') as f:
        f.readline()
        last_refresh_token = f.readline()
        print(f'last_refresh_token: {last_refresh_token}')
    client = Client()
    token_response = client.refresh_access_token(
        client_id=MY_STRAVA_CLIENT_ID,
        client_secret=MY_STRAVA_CLIENT_SECRET,
        refresh_token=last_refresh_token,
    )
    print(token_response)
    access_token = token_response["access_token"]
    last_refresh_token = token_response["refresh_token"]
    with open('tokens.txt', 'w') as f:
        f.write(access_token)
        f.write('\n')
        f.write(last_refresh_token)

def get_tk():
    with open('tokens.txt') as f:
        access_token = f.readline()[:-1]
        ref_tk = f.readline()[:-1]
        print(f"\'{access_token}\', \'{ref_tk}\'")
        return access_token, ref_tk


access_token, _ = get_tk()
client = Client(access_token=access_token)
a = client.get_athlete()  # Get current athlete details

# client
    # refesh()
    # client = Client(access_token=access_token)
    # a = client.get_athlete()  # Get current athlete details



print(a)


activities = client.get_activities(before="2026-02-26", limit=5)
print(activities)

for i, activity in enumerate(activities):
    print(activity)
    # activity = client.get_activity(207650614)
    print(f"type = {activity.type}")
    types = ["latlng", "altitude", 'grade_smooth']
    streams = client.get_activity_streams(activity.id, types = types)
    print(streams)
    data = streams["latlng"].data
    # print(data)
    data = np.array(data)
    print(data)
    data_t = np.transpose(data, [1,0])
    print(data_t)
    # plt.plot(data_t[1,:], data_t[0,:])
    # plt.axes().set_aspect(aspect = 'equal')
    # plt.show()
    # # plt.plot(streams["grade_smooth"].data)
    # plt.plot(streams["altitude"].data)
    # plt.show()

    # df.to_csv(f"{activity.type} {activity.id}.csv")
    with open(f"{activity.type} {activity.id}.txt", 'w') as f:
        data = {v: streams[v].data for v in streams}
        json.dump(data, f, indent=2)
    # exit()
