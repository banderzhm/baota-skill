---
name: btpanel
description: 通过宝塔官方 API 管理服务器、网站、数据库、文件、任务、证书、Java 项目等。用户提到宝塔面板、BT Panel、宝塔 API 或这些运维对象时使用。
user-invocable: true
disable-model-invocation: false
---

# 宝塔官方 API SDK

本 Skill 使用 Python 包 `btpanel` 调用宝塔面板 API。接口按官方 API 菜单生成，
统一定义在 `btpanel/generated_api.py`；不要查找或创建旧的分散模块。

## 何时使用

当请求涉及宝塔面板的系统信息、网站、数据库、文件、SSL/ACME、Java、计划任务、
FTP、SSH 安全、消息推送、后台任务、终端、数据查询、告警、密码或部署时使用。
当请求涉及“网站 → Python项目”时，使用 `btpanel/python_api.py` 中的
`PythonProjectAPI`；该页面不是传统 `/site` 菜单，而是面板内部 Python 路由。

## 初始化

```python
from btpanel import BTClient, SiteAPI

client = BTClient("https://panel.example.com:8888", "API_TOKEN")
site = SiteAPI(client)
```

`BTClient` 会自动加入宝塔所需的整数秒 `request_time`、双 MD5 `request_token`，
并以 POST 表单发送请求。宝塔面板通常使用面板自动生成的私有证书，HTTPS 默认采用
兼容模式（不依赖系统 CA 信任链），不会先判断证书是否“可信任”。如需加强校验，可显式
传入 `verify="/path/to/panel-ca.pem"` 或 `cert_fingerprint="SHA256指纹"`；指纹模式仍会
校验证书指纹。HTTP 请求保持正常校验语义。

## 官方菜单类

| 官方菜单 | Python 类 |
|---|---|
| system | `SystemAPI` |
| site | `SiteAPI` |
| database | `DatabaseAPI` |
| files | `FilesAPI` |
| ssl | `SslAPI` |
| acme | `AcmeAPI` |
| java | `JavaAPI` |
| crontab | `CrontabAPI` |
| ftp | `FtpAPI` |
| ssh_security | `SshSecurityAPI` |
| push | `PushAPI` |
| task | `TaskAPI` |
| xterm | `XtermAPI` |
| data | `DataAPI` |
| warning | `WarningAPI` |
| password | `PasswordAPI` |
| deployment | `DeploymentAPI` |

## Python 项目内部 API

Python 项目页的真实请求路径以 `/project/python/...` 或 `/mod/python/...` 开头，
不能改写成 `/site` action。显式封装位于 `btpanel/python_api.py`，包括：
`project_site_types`、`list_projects`、`list_python_versions`、`get_info`、
`create_project`、`change_project_conf`、`control_project`、`get_port_status`、
`get_conf_file`、`save_conf_file`、`manage_package`、`get_packages`、
`environment_list`。这些方法的参数均为命名参数，没有 `**params`。

```python
from btpanel import BTClient, PythonProjectAPI

client = BTClient("https://panel.example.com:8888", "API_TOKEN")
python_projects = PythonProjectAPI(client)
projects = python_projects.list_projects(search="", page=1, limit=10, type_id="")
versions = python_projects.list_python_versions(force=False)
```

`BTClient.request_path()` 会对内部路由同样加入 `request_time` 和双 MD5
`request_token`；HTTPS 私有证书仍按上面的兼容规则处理。创建项目需要明确的
`project_name`、`project_path`、`python_bin` 和 `project_cmd`，不要在没有用户确认时提交创建或删除。

每个类的每个官方 action 都是独立方法，签名中的参数名称来自官方文档；方法注释包含
接口中文含义、用途、返回字段和官方页面链接。不要使用 `**params`，不要猜测参数名。

## 高效检索（必须遵守）

`generated_api.py` 是机器生成的大文件，禁止 AI 一次性读取全文。处理接口请求时只读取
目标类和目标方法附近的少量行：

```bash
# 1. 先定位菜单类和接口行号（最快）
rg -n "^class (System|Site|Database|Java)API:|^    def (GetSystemTotal|create_spring_boot_project)" btpanel/generated_api.py

# 2. 再按行号读取上下文（例如命中 3200 行，就读 3185-3245）
sed -n '3185,3245p' btpanel/generated_api.py
```

Windows PowerShell 使用：

```powershell
Select-String btpanel/generated_api.py -Pattern '^class .*API:|^    def .*project'
Get-Content btpanel/generated_api.py | Select-Object -Skip 3184 -First 61
```

WSL、Linux、macOS 使用：

```bash
# 优先使用 ripgrep；它比逐行读取整个文件快得多
rg -n '^class .*API:|^    def .*(project|site|database)' btpanel/generated_api.py

# 根据上一步得到的行号读取局部，例如第 3185-3245 行
sed -n '3185,3245p' btpanel/generated_api.py

# 只查一个接口的定义和注释
rg -n -A35 -B3 '^    def create_spring_boot_project\b' btpanel/generated_api.py

# 没有 rg 时使用 grep
grep -nE '^class .*API:|^    def .*project' btpanel/generated_api.py
```

Linux/macOS 下只查看方法签名（不输出方法体）：

```bash
python3 - <<'PY'
import ast
from pathlib import Path

tree = ast.parse(Path('btpanel/generated_api.py').read_text(encoding='utf-8'))
for cls in tree.body:
    if isinstance(cls, ast.ClassDef) and cls.name == 'JavaAPI':
        for method in cls.body:
            if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)):
                args = [a.arg for a in method.args.args if a.arg != 'self']
                print(f'{method.name}: {", ".join(args)}')
PY
```

如果只需要确认签名，不要读方法体，使用 Python AST：

```bash
python -c "import ast; p=ast.parse(open('btpanel/generated_api.py',encoding='utf-8').read()); [(print(n.name, [a.arg for a in n.args.args])) for c in p.body if isinstance(c,ast.ClassDef) and c.name=='JavaAPI' for n in c.body if isinstance(n,ast.FunctionDef)]"
```

检索顺序固定为：官方菜单 → `*API` 类 → action 方法 → 读取该方法上下文 → 必要时再打开官方链接。
只有在需要重新生成或审查全部接口时，才允许读取完整文件。

## 调用示例

```python
from btpanel import BTClient, SystemAPI, JavaAPI

client = BTClient("https://panel.example.com:8888", "API_TOKEN")

system = SystemAPI(client)
result = system.GetSystemTotal()

java = JavaAPI(client)
created = java.create_spring_boot_project(
    project_name="demo",
    project_jar="/www/server/java/demo.jar",
    project_jdk="/www/server/java/jdk-17",
    run_user="www",
    project_cmd="/www/server/java/jdk-17/bin/java -jar /www/server/java/demo.jar",
    domains=["demo.example.com"],
    port=8080,
)
```

Java 项目的 `create_spring_boot_project` 会按官方要求把项目字段编码为 `data` JSON；
`project_cmd` 必须包含完整 Java 可执行文件路径。创建或修改项目后，应再调用项目详情和
日志接口验证 PID、监听端口和错误信息。

### Python `CreateProject` 参数契约

`PythonProjectAPI.create_project` 已按当前面板契约处理 `release_firewall`、
`analyze_only`（二者仅为 SDK 侧参数，不会转发给原始 CreateProject），并采用当前面板默认值：`user="www"`、`auto_run=False`、
`processes=4`、`threads=2`。`env_list` 必须是 `[{'k': 'KEY', 'v': 'VALUE'}]`，不能写成
`['KEY=VALUE']`。建议先调用 `get_info(project_path=...)` 检测，再以
`analyze_only=True` 发送同一组参数；只有分析通过后再将其设为 `False` 创建。

注意：`project_path`、`python_bin`、`requirement_path` 都是宝塔服务器上的绝对路径，
不能直接传本机 Windows 路径（例如 `E:\\github\\jide_message`）。目录和虚拟环境必须
先上传/创建在服务器（通常 `/www/wwwroot/...` 与 `/www/server/pyporject_evn/...`），
且 `python_bin` 必须是可直接执行的虚拟环境解释器。当前面板可视化表单还会提交
`rfile`、`call_app="app"`、`framework="python"`、`env_list=[]`、`env_file=""`、
`initialize=""` 等字段。`CreateProject` 返回参数错误时，
优先核对路径存在、`stype` 仅为 `uwsgi`/`gunicorn`/`command`，以及 command 模式的
`project_cmd`；已有手工进程不会替代项目登记，但创建后启动可能发生端口冲突。

## Go、Net 与其他项目

### 逆向接口声明与错误停止规则

`PythonProjectAPI`、`GoProjectAPI`、`NetProjectAPI`、`OtherProjectAPI` 均是根据宝塔
页面 JavaScript 和浏览器 Network 请求逆向整理的内部接口，不等同于长期稳定的官方开放 API；
不同面板版本可能改变字段或路由。四类封装遇到 `status=false` 会立即停止当前流程，抛出
`ProjectAPIError`，并在异常文本中列出“用户错误点”，不会自动盲目重试或继续启停/创建。

常见用户错误点包括：

- 本机路径误传给服务器（如 `E:\\github\\...`），应使用服务器绝对路径；
- 项目名称已存在、项目目录不存在或虚拟环境解释器不可执行；
- `stype`、启动命令、`env_list` 结构不符合面板校验；
- 端口被占用、未放行或不在有效范围；
- 环境准备尚未完成就启动项目。
- Go 路由返回 HTTP 404：面板版本未安装 Go 项目模块，或客户端把面板根地址错误拼成了
  `/api/project/go/...`；应以当前页面 Network 中的真实 URL 为准。

修正参数后必须由用户或上层 Agent 明确发起下一次调用；删除、停止、重启等有副作用操作
不会因为错误自动补偿执行。

“网站 → 其他项目”使用 `OtherProjectAPI`，对应面板真实路由前缀
`/project/other/`。页面字段“项目执行文件、项目名称、项目端口、执行命令、运行用户、
开机启动、项目备注、绑定域名、放行端口”分别对应 `create_project` 的显式参数。

```python
from btpanel import OtherProjectAPI

other = OtherProjectAPI(client)
rows = other.list_projects(search="", page=1, limit=10, type_id="")
created = other.create_project(
    project_file="/www/wwwroot/demo/server",
    project_name="demo",
    port=18080,
    project_cmd="/www/wwwroot/demo/server --port 18080",
    run_user="www",
    auto_start=True,
    project_remark="通用 HTTP 服务",
    release_port=False,
)
```

已覆盖路由：`project_site_types`、`get_project_list`、`create_project`、
`modify_project`、`get_project_info`、`remove_project`、`start_project`、
`stop_project`、`restart`（停止后启动）、`advance_check_port`、
`project_get_domain`、`project_add_domain`、`project_remove_domain`。
删除项目仍属于破坏性操作，必须先确认项目名称和用户授权。

Go 和 Net 页面使用相同的通用项目接口结构，分别通过 `GoProjectAPI`（前缀
`/project/go/`）和 `NetProjectAPI`（前缀 `/project/net/`）调用：

```python
from btpanel import GoAPI, NetAPI

go = GoAPI(client)
go_projects = go.list_projects(page=1, limit=10)

net = NetAPI(client)
net_projects = net.list_projects(page=1, limit=10)
```

两者均继承上述显式方法：`project_site_types`、`list_projects`、`create_project`、
`modify_project`、`get_project_info`、`remove_project`、`control_project`、
`advance_check_port`、`get_domains`、`add_domain`、`remove_domain`。对应真实路由仅将
`project/other` 替换为 `project/go` 或 `project/net`。

## 安全与操作边界

1. 先查询再修改：先获取项目、站点、数据库或文件的真实 ID 和状态。
2. 删除网站、数据库、文件、备份或项目注册属于破坏性操作，执行前必须得到用户明确确认。
3. 修改端口、域名、SSL、反代、JDK、启动命令前，说明影响并检查现有配置。
4. 不绕过面板权限，不读取或暴露 API Token、密码、私钥和其他凭据。
5. API 返回原始字典；判断成功使用 `status`，向用户说明失败时同时保留 `msg`。
6. 遇到官方文档未列出的 action，先查看面板版本；只有在用户明确要求时才使用底层客户端请求。

### HTTPS 调用示例

```python
# 宝塔私有证书：直接兼容连接，不做系统 CA 信任判断
client = BTClient("https://panel.example.com:8888", "API_TOKEN")

# 如果用户提供了面板 CA，再启用证书链校验
client = BTClient("https://panel.example.com:8888", "API_TOKEN", verify="panel-ca.pem")

# 或使用证书 SHA-256 指纹固定
client = BTClient(
    "https://panel.example.com:8888", "API_TOKEN",
    cert_fingerprint="AA:BB:CC:...",
)
```

## 更新接口代码

官方文档变化后，在仓库根目录运行：

```bash
python tools/generate_api_wrappers.py
```

生成器会读取 <https://docs.bt.cn/api/> 的菜单、接口标题、用途、参数和返回字段，
重新生成 `btpanel/generated_api.py`。生成后必须运行：

```bash
python -m py_compile btpanel/generated_api.py
```

并检查生成代码没有 `**params`、没有非法 Python 标识符，且每个官方菜单和 action 都存在。

## 官方参考

- API 总目录：<https://docs.bt.cn/api/>
- Java 项目 API：<https://docs.bt.cn/api/java/>
- 宝塔 API 认证说明：<https://docs.bt.cn/api/>
