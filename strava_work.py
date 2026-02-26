from stravalib import Client
import matplotlib.pyplot as plt
import numpy as np

MY_STRAVA_CLIENT_ID = 205979
MY_STRAVA_CLIENT_SECRET = '373faaa9c6a52f8c724469ad007b8567f2653785'

client = Client()
url = client.authorization_url(
    client_id=MY_STRAVA_CLIENT_ID,
    redirect_uri='http://127.0.0.1' ,
)
# print(url)

# exit()


# token_response = client.exchange_code_for_token(
#     client_id=MY_STRAVA_CLIENT_ID, client_secret=MY_STRAVA_CLIENT_SECRET,
#     code='f055d099d355e700c3b2d393fa9835c647be55c1'
# )
# The token response above contains both an access_token and a refresh token.
# access_token = token_response["access_token"]
# refresh_token = token_response["refresh_token"]  # You'll need this in 6 hours
access_token = '5a1a375436344c2ecd04615c444d76c62ee6bdbe'
# ccf06b3a91aaaf7c59ddb3252441a9190ae3e7af
# print(access_token, refresh_token)

# exit()

client = Client(access_token=access_token)
a = client.get_athlete()  # Get current athlete details
print(a)


activities = client.get_activities(after="2024-01-01", limit=5)
print(activities)

for i, activity in enumerate(activities):
    print(activity)
    # activity = client.get_activity(207650614)
    print(f"type = {activity.type}")
    types = ["latlng", "altitude"]
    streams = client.get_activity_streams(activity.id, types = types)
    print(streams)
    data = streams["latlng"].data
    # print(data)
    data = np.array(data)
    print(data)
    data_t = np.transpose(data, [1,0])
    print(data_t)
    plt.plot(data_t[1,:], data_t[0,:])
    plt.show()
    exit()
