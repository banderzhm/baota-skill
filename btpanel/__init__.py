"""宝塔面板 API SDK。官方菜单接口统一位于 :mod:`generated_api`。"""

from .client import BTClient, PingBaoTa
from .generated_api import (
    SystemAPI, SiteAPI, DatabaseAPI, FilesAPI, SslAPI, AcmeAPI, JavaAPI,
    CrontabAPI, FtpAPI, SshSecurityAPI, PushAPI, TaskAPI, XtermAPI, DataAPI,
    WarningAPI, PasswordAPI, DeploymentAPI,
)

Java = JavaAPI

__all__ = ["BTClient", "PingBaoTa", "Java", "SystemAPI", "SiteAPI", "DatabaseAPI", "FilesAPI", "SslAPI", "AcmeAPI", "JavaAPI", "CrontabAPI", "FtpAPI", "SshSecurityAPI", "PushAPI", "TaskAPI", "XtermAPI", "DataAPI", "WarningAPI", "PasswordAPI", "DeploymentAPI"]
from .python_api import PythonProjectAPI
from .other_api import OtherProjectAPI, ProjectAPIError
from .go_api import GoProjectAPI, GoAPI
from .net_api import NetProjectAPI, NetAPI

OtherAPI = OtherProjectAPI

__all__ += ["PythonProjectAPI", "OtherProjectAPI", "OtherAPI", "ProjectAPIError", "GoProjectAPI", "GoAPI", "NetProjectAPI", "NetAPI"]
