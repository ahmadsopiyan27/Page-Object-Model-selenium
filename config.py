import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class TestConfig:
    base_url: str = os.getenv("BASE_URL", "https://www.saucedemo.com/")
    browser: str = os.getenv("BROWSER", "chrome")
    headless: bool = os.getenv("HEADLESS", "true").lower() == "true"
    wait_timeout: int = int(os.getenv("WAIT_TIMEOUT", "10"))
    username: str = os.getenv("TEST_USERNAME", "standard_user")
    password: str = os.getenv("TEST_PASSWORD", "secret_sauce")


config = TestConfig()
