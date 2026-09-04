"""宝塔「其他项目」页面的内部 API 封装（前端逆向验证）。

路由与字段按面板 ``/site/other`` 页面实际调用整理；方法签名使用明确参数，
不使用 ``**params``，便于 AI 直接检索和生成调用代码。
"""
from typing import Any, Dict, Iterable, Optional
import json
import requests


class OtherProjectAPI:
    """调用 ``/project/other`` 通用项目接口。"""

    def __init__(self, client):
        self.client = client

    def _request(self, path: str, data: Optional[Dict[str, Any]] = None) -> Any:
        """调用接口；status=false 时立即停止并给出可修正的用户错误点。"""
        try:
            result = self.client.request_path(path, data)
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else 0
            if status == 404:
                raise ProjectAPIError(
                    path, "HTTP 404：当前面板未提供该内部路由",
                    ["确认面板版本和项目插件已安装", "确认 API 根地址是面板根地址而不是重复拼接 /api", "从浏览器 Network 重新获取当前页面路由"],
                ) from exc
            raise
        if isinstance(result, dict) and result.get("status") is False:
            msg = str(result.get("msg") or "面板返回失败")
            hints = _error_hints(msg)
            raise ProjectAPIError(path, msg, hints)
        return result

    @property
    def prefix(self) -> str:
        """项目路由前缀；Go/Net 子类覆盖此属性。"""
        return "project/other"

    def project_site_types(self) -> Any:
        """获取“其他项目”分类列表。"""
        return self._request(f"{self.prefix}/project_site_types")

    def list_projects(
        self, *, search: str = "", page: int = 1, limit: int = 10,
        type_id: str = ""
    ) -> Any:
        """分页查询其他项目；page 是页码，limit 是每页数量。"""
        return self._request(
            f"{self.prefix}/get_project_list",
            {"data": _json({"search": search, "p": page, "limit": limit, "type_id": type_id})},
        )

    def create_project(
        self, *, project_file: str, project_name: str, port: int,
        project_cmd: str, run_user: str = "www", auto_start: bool = False,
        project_remark: str = "", domains: Optional[Iterable[str]] = None,
        release_port: bool = False
    ) -> Any:
        """创建通用项目。

        project_file 为项目执行文件，project_cmd 为执行命令；port 为监听端口。
        release_port 对应页面“放行端口”，auto_start 对应“开机启动”。
        """
        data: Dict[str, Any] = {
            "project_file": project_file,
            "project_name": project_name,
            "port": port,
            "project_cmd": project_cmd,
            "run_user": run_user,
            "auto_run": auto_start,
            "ps": project_remark,
            "release_port": release_port,
        }
        if domains is not None:
            data["domains"] = list(domains)
        return self._request(f"{self.prefix}/create_project", {"data": _json(data)})

    def modify_project(
        self, *, project_name: str, project_file: str = "", port: Optional[int] = None,
        project_cmd: str = "", run_user: str = "", auto_start: Optional[bool] = None,
        project_remark: str = ""
    ) -> Any:
        """修改通用项目配置；未填写的可选字段不会发送。"""
        data: Dict[str, Any] = {"project_name": project_name}
        optional = {
            "project_file": project_file, "project_cmd": project_cmd,
            "run_user": run_user, "ps": project_remark,
        }
        data.update({key: value for key, value in optional.items() if value != ""})
        if port is not None:
            data["port"] = port
        if auto_start is not None:
            data["auto_run"] = auto_start
        return self._request(f"{self.prefix}/modify_project", {"data": _json(data)})

    def get_project_info(self, *, project_name: str) -> Any:
        """读取指定项目的详细配置。"""
        return self._request(
            f"{self.prefix}/get_project_info", {"data": _json({"project_name": project_name})}
        )

    def remove_project(self, *, project_name: str) -> Any:
        """删除项目（破坏性操作，通常只移除面板登记；调用前请确认）。"""
        return self._request(
            f"{self.prefix}/remove_project", {"data": _json({"project_name": project_name})}
        )

    def control_project(self, *, project_name: str, operation: str) -> Any:
        """启动、停止或重启项目；operation 为 start、stop 或 restart。"""
        if operation not in {"start", "stop", "restart"}:
            raise ValueError("operation 必须是 start、stop 或 restart")
        if operation == "restart":
            self._request(f"{self.prefix}/stop_project", {"data": _json({"project_name": project_name})})
            operation = "start"
        return self._request(
            f"{self.prefix}/{operation}_project", {"data": _json({"project_name": project_name})}
        )

    def advance_check_port(self, *, port: int, project_name: str = "") -> Any:
        """检查端口是否可用；project_name 用于编辑已有项目时排除自身。"""
        data: Dict[str, Any] = {"port": port}
        if project_name:
            data["project_name"] = project_name
        return self._request(f"{self.prefix}/advance_check_port", {"data": _json(data)})

    def get_domains(self, *, project_name: str) -> Any:
        """获取项目绑定域名。"""
        return self._request(f"{self.prefix}/project_get_domain", {"data": _json({"project_name": project_name})})

    def add_domain(self, *, project_name: str, domain: str, port: int = 80) -> Any:
        """为项目绑定域名。"""
        return self._request(f"{self.prefix}/project_add_domain", {"data": _json({"project_name": project_name, "domain": domain, "port": port})})

    def remove_domain(self, *, project_name: str, domain: str) -> Any:
        """解除项目域名绑定。"""
        return self._request(f"{self.prefix}/project_remove_domain", {"data": _json({"project_name": project_name, "domain": domain})})


def _json(value: Dict[str, Any]) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


class ProjectAPIError(RuntimeError):
    """项目接口失败；hints 列出用户应检查的字段或前置条件。"""
    def __init__(self, path: str, message: str, hints: list[str]):
        self.path, self.message, self.hints = path, message, hints
        detail = "；".join(hints) if hints else "请查看面板日志并核对参数"
        super().__init__(f"宝塔接口 {path} 失败：{message}。用户错误点：{detail}")


def _error_hints(message: str) -> list[str]:
    text = message.lower()
    if "参数" in message:
        return ["检查所有必填参数和字段名", "project_name 不能重复", "路径必须是服务器绝对路径", "不要把上层 analyze_only/release_firewall 当作面板字段"]
    if "目录" in message or "路径" in message:
        return ["确认项目目录已在宝塔服务器存在", "不要传本机 Windows 路径"]
    if "端口" in message:
        return ["确认端口为 10-65535 且未被占用", "检查防火墙放行设置"]
    if "启动" in message or "环境" in text:
        return ["确认虚拟环境解释器可执行", "等待环境准备完成后再启动", "检查启动命令和 requirements.txt"]
    return []
