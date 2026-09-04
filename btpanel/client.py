import hashlib
import time
from typing import Any, Dict, Optional
import requests
from requests.adapters import HTTPAdapter


def PingBaoTa(ip: str, port: int | str) -> str:
    return f"http://{ip}:{port}"


def _md5(value: str) -> str:
    return hashlib.md5(value.encode("utf-8")).hexdigest()


class _PinnedHTTPSAdapter(HTTPAdapter):
    """HTTPS adapter for self-signed panels with SHA-256 certificate pinning."""
    def __init__(self, fingerprint: str, *args, **kwargs):
        self.fingerprint = fingerprint.replace(':', '').lower()
        super().__init__(*args, **kwargs)

    def init_poolmanager(self, connections, maxsize, block=False, **pool_kwargs):
        pool_kwargs.update(cert_reqs='CERT_NONE', assert_fingerprint=self.fingerprint)
        super().init_poolmanager(connections, maxsize, block=block, **pool_kwargs)

    def proxy_manager_for(self, proxy, **proxy_kwargs):
        proxy_kwargs.update(cert_reqs='CERT_NONE', assert_fingerprint=self.fingerprint)
        return super().proxy_manager_for(proxy, **proxy_kwargs)


class BTClient:
    """宝塔 API 客户端；所有模块共享此客户端。"""

    def __init__(
        self,
        panel: str,
        api_key: str,
        timeout: int = 30,
        verify: bool | str | None = None,
        cert_fingerprint: str | None = None,
        session: Optional[requests.Session] = None,
    ):
        self.panel = panel.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout
        # 宝塔面板通常使用面板自动生成的私有证书。None 表示 HTTPS
        # 兼容模式（不依赖系统 CA 信任链）；传入 CA 文件路径或 True
        # 才启用证书链校验，传入 cert_fingerprint 则执行指纹固定。
        self.verify = verify
        self.cert_fingerprint = cert_fingerprint
        self.session = session or requests.Session()
        if cert_fingerprint and not session:
            self.session.mount('https://', _PinnedHTTPSAdapter(cert_fingerprint))

    def auth(self) -> Dict[str, Any]:
        request_time = int(time.time())
        return {
            "request_time": request_time,
            "request_token": _md5(str(request_time) + _md5(self.api_key)),
        }

    def request(
        self, module: str, action: str, data: Optional[Dict[str, Any]] = None
    ) -> Any:
        payload = self.auth()
        payload["action"] = action
        if data:
            payload.update(data)
        verify = self.verify
        if verify is None:
            verify = False if self.panel.lower().startswith("https://") else True
        response = self.session.post(
            f"{self.panel}/{module.strip('/')}", data=payload, timeout=self.timeout,
            verify=(False if self.cert_fingerprint else verify),
        )
        response.raise_for_status()
        # 宝塔部分版本不声明 charset，requests 会误按 ISO-8859-1 解码中文错误信息。
        response.encoding = "utf-8"
        try:
            return response.json()
        except ValueError:
            return response.text

    def request_path(
        self, path: str, data: Optional[Dict[str, Any]] = None
    ) -> Any:
        """调用面板内部 REST 路由；仍使用同一套 request_time/request_token 鉴权。"""
        payload = self.auth()
        if data:
            payload.update(data)
        verify = self.verify
        if verify is None:
            verify = False if self.panel.lower().startswith("https://") else True
        response = self.session.post(
            f"{self.panel}/{path.strip('/')}",
            data=payload,
            timeout=self.timeout,
            verify=(False if self.cert_fingerprint else verify),
        )
        response.raise_for_status()
        response.encoding = "utf-8"
        try:
            return response.json()
        except ValueError:
            return response.text

    def module(self, name: str):
        return Module(self, name)


class Module:
    def __init__(self, client: BTClient, name: str):
        self.client, self.name = client, name

    def call(self, action: str, **data):
        return self.client.request(self.name, action, data)
