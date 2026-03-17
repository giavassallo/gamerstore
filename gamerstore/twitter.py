import tweepy


API_KEY = "g9Ac7i3tqV1HCFUPKlKepdE5Y"
API_SECRET = "UDQChgUYUBctW3rum0VJRVSctVsPzNtgyQ7UhLcvXBymPGdcp3"
ACCESS_TOKEN = "2028963307672285186-V1ebPpEN31NsZf1Fxiin9GuccC10Kl"
ACCESS_SECRET = "Iw0vgG2ZI0PRSQVxlQMRpnX4vc061hKl4z5QaenZ5qh0G"


auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET)
api_v1 = tweepy.API(auth)


client = tweepy.Client(
    consumer_key = API_KEY,
    consumer_secret = API_SECRET,
    acess_token = ACCESS_TOKEN,
    access_token_secret = ACCESS_SECRET
)


# for posting new tweets with media and message
def post_tweet(message, image_path=None):
    try:
        if image_path:
            media = client.media_upload(filename=image_path)
            media_id = media.media_id_string
            client.create_tweet(text=message, media_ids=[media_id])
        else:
            client.create_tweet(text=message)
    except Exception as e:
        print("Tweet Failed to upload: ", e)