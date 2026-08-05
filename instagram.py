from exceptions import DeadNodeException

import requests, time, random

class Instagram():
    def __init__(self, sessionid, csrftoken, user_id):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:151.0) Gecko/20100101 Firefox/151.0",
            "Accept-Language": "en-US,en;q=0.9",
            "X-IG-App-ID": "936619743392459",
        })

        self.session.cookies.set(
            "sessionid",
            sessionid,
            domain=".instagram.com"
        )
        self.session.cookies.set(
            "csrftoken",
            csrftoken,
            domain=".instagram.com"
        )
        self.session.cookies.set(
            "ds_user_id",
            user_id,
            domain=".instagram.com"
        )

    def get_account(self, id):
        url = "https://www.instagram.com/api/graphql"
        payload = {
            "fb_dtsg": "NAfxT6ugdMDwjo3pMAxH4yOB9dIpogyCo9I-UnqsykFXNdIvSAce47w:17843676607167008:1781104697",
            "lsd": "Z2NNXTIaZQtIDFPZxqKkzB",
            "variables": f'{{"id":"{id}"}}',
            "doc_id": "26672929172408668"
        }
        headers = {
            "Content-Type": "application/x-www-form-urlencoded",
        }
        response = self.session.post(url, data=payload, headers=headers)
        return response.json()

    def get_following(self, id):
        url = f"https://www.instagram.com/api/v1/friendships/{id}/following"
        users = []
        followings = []
        querystring = {"count":"200", "max_id": ""}

        while True:
            response = self.session.get(url, params=querystring)

            print(response.status_code)
            print(response.text[:100])

            if response.status_code == 404:
                raise DeadNodeException

            try:
                response = response.json()

            except requests.exceptions.JSONDecodeError:
                print("account restricted! waiting for 3 hours before continuing...")
                time.sleep(10800)
                continue

            for user in response["users"]:
                try:
                    user = (user["id"], user["full_name"], user["username"], user["profile_pic_url"], user["is_private"], user["is_verified"])
                except:
                    continue
                users.append(user)
                following = (id, user[0])
                followings.append(following)

            if not response["has_more"]:
                print("found {} nodes from id".format(len(users)))
                return (users, followings)

            querystring = {"count":"200", "max_id": response["next_max_id"]}
            time.sleep(random.randint(5, 15))