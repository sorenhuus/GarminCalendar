"""Login-hjælper: gemmer credentials i Windows Credential Manager via keyring."""

import keyring
from getpass import getpass
from garminconnect import Garmin

_SERVICE = "garmin_connect"


def login() -> Garmin:
    email = keyring.get_password(_SERVICE, "email")
    if not email:
        email = input("Garmin e-mail:   ")
        keyring.set_password(_SERVICE, "email", email)

    password = keyring.get_password(_SERVICE, email)
    if not password:
        password = getpass("Garmin kodeord:  ")
        keyring.set_password(_SERVICE, email, password)

    api = Garmin(email, password)
    api.login()
    return api
