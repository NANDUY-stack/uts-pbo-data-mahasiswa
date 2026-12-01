# infrastructure/api_client.py - wrapper HTTP ke REST API
import requests


class ApiClient:
    def __init__(self, base_url: str, timeout: float = 15):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _request(self, method, path, **kwargs):
        try:
            r = requests.request(method, self.base_url + path, timeout=self.timeout, **kwargs)
        except requests.exceptions.Timeout:
            raise ConnectionError(
                "Server API terlalu lama merespons. Tekan Refresh untuk memeriksa data, lalu coba lagi."
            )
        except requests.exceptions.RequestException:
            raise ConnectionError(
                "Tidak bisa terhubung ke API. Periksa koneksi internet dan pastikan web app "
                "PythonAnywhere aktif."
            )

        try:
            payload = r.json()
        except ValueError:
            payload = None

        if not r.ok:
            if isinstance(payload, dict) and payload.get("error"):
                raise RuntimeError(payload["error"])
            raise RuntimeError(
                f"Server API bermasalah (HTTP {r.status_code}). Periksa web app di PythonAnywhere."
            )
        if payload is None:
            raise RuntimeError("Jawaban server bukan data API. Periksa alamat API di config.py.")
        return payload

    def get(self, path):
        return self._request("GET", path)

    def post(self, path, data):
        return self._request("POST", path, json=data)

    def put(self, path, data):
        return self._request("PUT", path, json=data)

    def delete(self, path):
        return self._request("DELETE", path)
