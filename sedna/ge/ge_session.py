import requests

from ge_statics import BASE_URL, GE_EMAIL, GE_PASSWORD


class GESession:
    def __init__(self):
        self.__session = None
        self.__logged_in = False

    @property
    def session(self):
        if self.__session is None:
            self.__session = requests.Session()
        return self.__session

    def login(self):
        self._login()
        self._switch_to_old_ui()
        self.__logged_in = True

    def _login(self):
        response = self.__post(
            f"{BASE_URL}/res/v1/user/login",
            data={
                "email": GE_EMAIL,
                "password": GE_PASSWORD,
                "rememberMe": "true",
            },
        )

        if response.status_code != 200:
            raise ValueError("login failed: " + str(response))

    def _switch_to_old_ui(self):
        response = self.__post(f"{BASE_URL}/res/v1/my/account/switch-ui")

        if response.status_code != 200:
            raise ValueError("switch to old UI failed: " + str(response))

    def fetch_index(self):
        return self.__fetch(f"{BASE_URL}/index")

    def fetch_all_inboxes(self):
        return self.__fetch(f"{BASE_URL}/messaging/inbox")

    def fetch_inbox(self, inbox_id):
        return self.__fetch(f"{BASE_URL}/messaging/inbox/{inbox_id}")

    def logout(self):
        if not self.__logged_in:
            return

        response = self.session.get(
            f"{BASE_URL}/index?2-1.0-topBar-user-content-logout-link~logout"
        )

        if response.status_code != 200:
            raise ValueError("logout failed: " + str(response.text))

        self.session.cookies.clear()
        self.session.close()
        self.__logged_in = False
        self.__session = None

    def fetch_profile(self, user_id):
        return self.__fetch(get_profile_link(user_id))

    def __post(self, url, data=None):
        return self.session.post(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:161.0) Gecko/20100101 Firefox/161.0",
                "X-Synexit-Client": "frontend-ng",
            },
            data=data,
        )

    def __fetch(self, url):
        response = self.session.get(url)
        if response.status_code != 200:
            raise ValueError("response was not good: " + str(response.status_code))
        return response.text


def get_profile_link(user_id):
    return f"{BASE_URL}/u/{user_id}"
