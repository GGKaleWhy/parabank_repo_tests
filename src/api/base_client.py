import allure
import requests
from requests import Response, Session

from src.utils.logger import get_logger

log = get_logger(__name__)


class BaseApiClient:
    def __init__(self, base_url: str, auth: tuple[str, str] | None = None) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = Session()
        if auth:
            self.session.auth = auth
        self.session.headers.update({"Accept": "application/json"})

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def _log_response(self, response: Response) -> None:
        log.info("[%s] %s → %s", response.request.method, response.url, response.status_code)
        if response.status_code >= 400:
            log.warning("Response body: %s", response.text[:500])

    @allure.step("GET {path}")
    def get(self, path: str, **kwargs) -> Response:
        url = self._url(path)
        log.debug("GET %s params=%s", url, kwargs.get("params"))
        response = self.session.get(url, **kwargs)
        self._log_response(response)
        return response

    @allure.step("POST {path}")
    def post(self, path: str, **kwargs) -> Response:
        url = self._url(path)
        log.debug("POST %s json=%s", url, kwargs.get("json"))
        response = self.session.post(url, **kwargs)
        self._log_response(response)
        return response

    @allure.step("PUT {path}")
    def put(self, path: str, **kwargs) -> Response:
        url = self._url(path)
        response = self.session.put(url, **kwargs)
        self._log_response(response)
        return response

    @allure.step("DELETE {path}")
    def delete(self, path: str, **kwargs) -> Response:
        url = self._url(path)
        response = self.session.delete(url, **kwargs)
        self._log_response(response)
        return response
