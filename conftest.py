import json
import os
from time import sleep
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import urlopen

import allure
import pytest
from selenium import webdriver

import ssl

import certifi
from selenium.webdriver.remote.command import Command


def attach_video(selenoid_url, session_id):
    endpoint = urlsplit(selenoid_url)
    host = endpoint.netloc.rsplit("@", 1)[-1]
    video_url = f"{endpoint.scheme}://{host}/video/{session_id}.mp4"
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    for _ in range(10):
        try:
            with urlopen(video_url, timeout=5, context=ssl_context) as response:
                video = response.read()
        except HTTPError as error:
            if error.code != 404:
                raise
            sleep(1)
        else:
            allure.attach(
                video,
                name="Видео сессии",
                attachment_type="video/mp4",
                extension="mp4",
            )
            return

    raise RuntimeError("Selenoid не опубликовал видео после закрытия сессии")


@pytest.fixture
def browser():
    selenoid_url = os.environ["SELENOID_URL"]

    options = webdriver.ChromeOptions()
    options.set_capability(
        "selenoid:options",
        {"enableVNC": True, "enableVideo": True},
    )
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})

    driver = webdriver.Remote(
        command_executor=selenoid_url,
        options=options,
    )
    session_id = driver.session_id

    try:
        yield driver
    finally:
        try:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="Скриншот",
                attachment_type=allure.attachment_type.PNG,
            )
            allure.attach(
                driver.page_source,
                name="HTML страницы",
                attachment_type=allure.attachment_type.HTML,
            )
            allure.attach(
                json.dumps(
                    driver.execute(Command.GET_LOG, {"type": "browser"})["value"],
                    ensure_ascii=False,
                    indent=2,
                ),
                name="Логи браузера",
                attachment_type=allure.attachment_type.JSON,
            )
        finally:
            driver.quit()
            attach_video(selenoid_url, session_id)