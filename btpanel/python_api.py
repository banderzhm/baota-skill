"""宝塔 Python 项目内部接口的显式 Python 封装（前端逆向验证）。

这些路由来自面板 Python 项目页的实际请求（不是猜测的 ``/site`` action）。
每个方法都列出参数，便于 AI 检索和调用；接口返回值原样保留为 dict/list。
"""
from typing import Any, Dict, Optional
import re
import requests
from .other_api import ProjectAPIError, _error_hints


class PythonProjectAPI:
    """调用 ``/project/python`` 与 ``/mod/python`` 路由。"""

    def __init__(self, client):
        self.client = client

    def _request(self, path: str, data: Optional[Dict[str, Any]] = None) -> Any:
        """调用逆向接口；失败即停止并报告用户可修正的错误点。"""
        try:
            result = self.client.request_path(path, data)
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else 0
            if status == 404:
                raise ProjectAPIError(
                    path, "HTTP 404：当前面板未提供该内部路由",
                    ["确认面板版本/插件已安装", "确认 API 根地址未重复拼接 /api", "从浏览器 Network 重新获取当前页面路由"],
                ) from exc
            raise
        if isinstance(result, dict) and result.get("status") is False:
            msg = str(result.get("msg") or "面板返回失败")
            raise ProjectAPIError(path, msg, _error_hints(msg))
        return result

    def project_site_types(self) -> Any:
        """获取项目分类；返回分类对象列表（id、name、ps）。"""
        return self._request("project/python/project_site_types")

    def list_projects(
        self, *, search: str = "", page: int = 1, limit: int = 10, type_id: str = ""
    ) -> Any:
        """分页列出 Python 项目；返回 page/row/data。"""
        return self._request(
            "project/python/GetProjectList",
            {"data": _json({"search": search, "p": page, "limit": limit, "type_id": type_id})},
        )

    def list_python_versions(self, *, force: bool = False) -> Any:
        """列出可安装及已安装 Python 版本。"""
        return self._request("project/python/list_py_version", {"force": int(force)})

    def get_info(self, *, project_path: str) -> Any:
        """按项目根目录读取可识别的启动配置。"""
        return self._request("project/python/get_info", {"path": project_path})

    def get_info_by_runfile(self, *, run_file: str) -> Any:
        """根据启动文件读取可识别的项目信息。"""
        return self._request("project/python/get_info_by_runfile", {"data": _json({"run_file": run_file})})

    def create_project(
        self,
        *,
        project_name: str,
        project_path: str,
        python_bin: str,
        project_cmd: str,
        stype: str = "command",
        port: int = 0,
        xsgi: str = "wsgi",
        rfile: str = "",
        call_app: str = "",
        framework: str = "",
        user: str = "www",
        env_list: Optional[list[Dict[str, str]]] = None,
        env_file: str = "",
        requirement_path: str = "",
        initialize: str = "",
        auto_run: bool = False,
        processes: int = 4,
        threads: int = 2,
        release_firewall: bool = False,
        analyze_only: bool = False,
    ) -> Any:
        """创建并登记 Python 项目；返回面板 status/msg 或项目字段。

        ``analyze_only`` 只执行本地目录识别（不会请求 CreateProject）；
        ``release_firewall`` 仅作为兼容参数保留，放行端口需另调防火墙 API。
        ``project_cmd`` 中直接写入所需附加参数。
        """
        if re.match(r"^[A-Za-z]:[\\/]", project_path):
            raise ValueError(
                "project_path 必须是宝塔服务器上的绝对路径，不能传本机 Windows 路径；"
                "请先上传到服务器后使用 /www/wwwroot/..."
            )
        if analyze_only:
            # analyze_only 是 SDK 的只读预检，不是面板 CreateProject 字段。
            return self.get_info(project_path=project_path)
        # 面板可视化表单会提交以下完整字段；保留空字段可避免旧版本严格校验失败。
        data: Dict[str, Any] = {
            "project_name": project_name, "project_path": project_path,
            "python_bin": python_bin, "project_cmd": project_cmd, "stype": stype,
            "port": port, "xsgi": xsgi, "rfile": rfile, "call_app": call_app or "app",
            "framework": framework or "python", "user": user, "env_list": env_list or [],
            "env_file": env_file, "requirement_path": requirement_path,
            "initialize": initialize, "auto_run": auto_run,
            "processes": processes,
            "threads": threads,
        }
        return self._request("project/python/CreateProject", {"data": _json(data)})

    def change_project_conf(self, *, project_name: str, config: str) -> Any:
        """保存项目配置；config 为面板要求的配置文本。"""
        return self.client.request_path(
            "project/python/ChangeProjectConf", {"data": _json({"project_name": project_name, "config": config})}
        )

    def control_project(self, *, project_name: str, operation: str) -> Any:
        """启动、停止或重启项目；operation 只能是 start/stop/restart。"""
        if operation not in {"start", "stop", "restart"}:
            raise ValueError("operation 必须是 start、stop 或 restart")
        if operation == "restart":
            # 该面板版本的 RestartProject 路由会返回 HTTP 500；前端语义是 stop 后 start。
            self._request("project/python/StopProject", {"project_name": project_name})
            return self._request("project/python/StartProject", {"project_name": project_name})
        return self._request(
            f"project/python/{operation.title()}Project", {"project_name": project_name}
        )

    def get_port_status(self, *, port: int) -> Any:
        """检查端口占用状态。"""
        return self.client.request_path("project/python/get_port_status", {"port": port})

    def get_conf_file(self, *, project_name: str) -> Any:
        """读取项目配置文件。"""
        return self.client.request_path("project/python/GetConfFile", {"project_name": project_name})

    def save_conf_file(self, *, project_name: str, content: str) -> Any:
        """保存项目配置文件。"""
        return self.client.request_path(
            "project/python/SaveConfFile", {"project_name": project_name, "content": content}
        )

    def manage_package(self, *, project_name: str, package_name: str, action: str) -> Any:
        """安装/卸载 Python 包；action 由面板定义（install 或 uninstall）。"""
        return self.client.request_path(
            "project/python/manage_package",
            {"project_name": project_name, "package_name": package_name, "action": action},
        )

    def get_packages(self, *, project_name: str) -> Any:
        """列出项目虚拟环境中的包。"""
        return self.client.request_path("project/python/GetPackages", {"project_name": project_name})

    def environment_list(self, *, sort_not_use: int = 0) -> Any:
        """列出 Python 虚拟环境。"""
        return self.client.request_path("mod/python/environment/list_environment", {"sort_not_use": sort_not_use})

    def create_environment(
        self, *, venv_name: str, python_bin: str, ps: str = ""
    ) -> Any:
        """创建面板虚拟环境；返回创建任务状态。"""
        data: Dict[str, Any] = {"venv_name": venv_name, "python_bin": python_bin}
        if ps:
            data["ps"] = ps
        return self.client.request_path("mod/python/environment/create_python_env", data)


def _json(value: Dict[str, Any]) -> str:
    import json
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
