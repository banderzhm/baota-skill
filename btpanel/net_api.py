"""宝塔 Net 项目页面 API（从面板前端请求逆向验证，非官方稳定 API）。"""
from .other_api import OtherProjectAPI


class NetProjectAPI(OtherProjectAPI):
    """调用“网站 → Net 项目”的 ``/project/net`` 接口。

    通用项目的显式方法（列表、创建、修改、详情、启停、端口、域名）均可用。
    """

    @property
    def prefix(self) -> str:
        return "project/net"


NetAPI = NetProjectAPI
