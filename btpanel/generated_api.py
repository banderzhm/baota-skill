# Generated from https://docs.bt.cn/api/; do not edit manually.
from typing import Any


class SystemAPI:
    def __init__(self, client):
        self.client = client.module("system")

    def GetSystemTotal(
        self,
        *,
        action: Any = None,
        memTotal: Any = None,
        memFree: Any = None,
        memBuffers: Any = None,
        memCached: Any = None,
        memAvailable: Any = None,
        memRealUsed: Any = None,
        cpuNum: Any = None,
        cpuRealUsed: Any = None,
        time: Any = None,
        system: Any = None,
        isuser: Any = None,
        isport: Any = None,
        version: Any = None
    ) -> Any:
        """GetSystemTotal。获取系统统计信息，包含内存、CPU、运行时间、系统版本等综合数据。 路由：POST /system action：GetSystemTotal

        返回：memTotal、memFree、memBuffers、memCached、memAvailable、memRealUsed、cpuNum、cpuRealUsed、time、system、isuser、isport、version。
        官方参考：https://docs.bt.cn/api/system/GetSystemTotal"""
        return self.client.client.request(
            "system",
            "GetSystemTotal",
            {
                "action": action,
                "memTotal": memTotal,
                "memFree": memFree,
                "memBuffers": memBuffers,
                "memCached": memCached,
                "memAvailable": memAvailable,
                "memRealUsed": memRealUsed,
                "cpuNum": cpuNum,
                "cpuRealUsed": cpuRealUsed,
                "time": time,
                "system": system,
                "isuser": isuser,
                "isport": isport,
                "version": version,
            },
        )

    def GetDiskInfo(
        self,
        *,
        action: Any = None,
        path: Any = None,
        size: Any = None,
        filesystem: Any = None,
        type: Any = None,
        inodes: Any = None,
        byte_size: Any = None,
        d_size: Any = None
    ) -> Any:
        """GetDiskInfo。获取服务器磁盘分区信息。自动过滤 /boot、/dev/shm、/proc、Docker overlay、snap 等非核心分区。 路由：POST /system action：GetDiskInfo

        返回：path、size、filesystem、type、inodes、byte_size、d_size。
        官方参考：https://docs.bt.cn/api/system/GetDiskInfo"""
        return self.client.client.request(
            "system",
            "GetDiskInfo",
            {
                "action": action,
                "path": path,
                "size": size,
                "filesystem": filesystem,
                "type": type,
                "inodes": inodes,
                "byte_size": byte_size,
                "d_size": d_size,
            },
        )

    def GetMemInfo(
        self,
        *,
        action: Any = None,
        memTotal: Any = None,
        memFree: Any = None,
        memBuffers: Any = None,
        memCached: Any = None,
        memAvailable: Any = None,
        memRealUsed: Any = None
    ) -> Any:
        """GetMemInfo。获取服务器内存详细信息，包含物理内存和虚拟内存。结果会被缓存 60 秒。 路由：POST /system action：GetMemInfo

        返回：memTotal、memFree、memBuffers、memCached、memAvailable、memRealUsed。
        官方参考：https://docs.bt.cn/api/system/GetMemInfo"""
        return self.client.client.request(
            "system",
            "GetMemInfo",
            {
                "action": action,
                "memTotal": memTotal,
                "memFree": memFree,
                "memBuffers": memBuffers,
                "memCached": memCached,
                "memAvailable": memAvailable,
                "memRealUsed": memRealUsed,
            },
        )

    def GetCpuInfo(self, *, action: Any = None) -> Any:
        """GetCpuInfo。获取 CPU 详细信息。调用 psutil.cpu_percent(percpu=True, interval=interval) 采样。 路由：POST /system action：GetCpuInfo

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/system/GetCpuInfo"""
        return self.client.client.request("system", "GetCpuInfo", {"action": action})

    def GetLoadAverage(
        self,
        *,
        action: Any = None,
        one: Any = None,
        five: Any = None,
        fifteen: Any = None,
        max: Any = None,
        limit: Any = None,
        safe: Any = None
    ) -> Any:
        """GetLoadAverage。获取系统负载平均值，基于 /proc/loadavg。 路由：POST /system action：GetLoadAverage

        返回：one、five、fifteen、max、limit、safe。
        官方参考：https://docs.bt.cn/api/system/GetLoadAverage"""
        return self.client.client.request(
            "system",
            "GetLoadAverage",
            {
                "action": action,
                "one": one,
                "five": five,
                "fifteen": fifteen,
                "max": max,
                "limit": limit,
                "safe": safe,
            },
        )

    def GetNetWork(
        self,
        *,
        action: Any = None,
        network: Any = None,
        upTotal: Any = None,
        downTotal: Any = None,
        up: Any = None,
        down: Any = None,
        cpu: Any = None,
        load: Any = None,
        mem: Any = None,
        disk: Any = None,
        iostat: Any = None,
        time: Any = None,
        system: Any = None,
        site_total: Any = None,
        ftp_total: Any = None,
        database_total: Any = None
    ) -> Any:
        """GetNetWork / GetNetWorkApi。获取实时网络流量及综合系统数据（CPU、内存、负载、磁盘、IO）。 路由：POST /system action：GetNetWork 或 GetNetWorkApi（两者行为相同）

        返回：network、upTotal、downTotal、up、down、cpu、load、mem、disk、iostat、time、system、site_total、ftp_total、database_total。
        官方参考：https://docs.bt.cn/api/system/GetNetWork"""
        return self.client.client.request(
            "system",
            "GetNetWork",
            {
                "action": action,
                "network": network,
                "upTotal": upTotal,
                "downTotal": downTotal,
                "up": up,
                "down": down,
                "cpu": cpu,
                "load": load,
                "mem": mem,
                "disk": disk,
                "iostat": iostat,
                "time": time,
                "system": system,
                "site_total": site_total,
                "ftp_total": ftp_total,
                "database_total": database_total,
            },
        )

    def get_io_info(
        self, *, action: Any = None, write: Any = None, read: Any = None
    ) -> Any:
        """get_io_info。获取当前磁盘 IO 读写速率（KB/s）。 路由：POST /system action：get_io_info

        返回：write、read。
        官方参考：https://docs.bt.cn/api/system/get_io_info"""
        return self.client.client.request(
            "system", "get_io_info", {"action": action, "write": write, "read": read}
        )

    def GetConcifInfo(
        self,
        *,
        action: Any = None,
        webserver: Any = None,
        sites_path: Any = None,
        backup_path: Any = None,
        status: Any = None,
        mysql_root: Any = None,
        php: Any = None,
        web: Any = None,
        mysql: Any = None,
        redis: Any = None,
        memcached: Any = None,
        phpmyadmin: Any = None,
        tomcat: Any = None,
        panel: Any = None,
        systemdate: Any = None,
        email: Any = None
    ) -> Any:
        """GetConcifInfo。获取面板完整环境配置信息，包括所有已安装组件的版本和运行状态。 路由：POST /system action：GetConcifInfo

        返回：webserver、sites_path、backup_path、status、mysql_root、php、web、mysql、redis、memcached、phpmyadmin、tomcat、panel、systemdate、email。
        官方参考：https://docs.bt.cn/api/system/GetConcifInfo"""
        return self.client.client.request(
            "system",
            "GetConcifInfo",
            {
                "action": action,
                "webserver": webserver,
                "sites_path": sites_path,
                "backup_path": backup_path,
                "status": status,
                "mysql_root": mysql_root,
                "php": php,
                "web": web,
                "mysql": mysql,
                "redis": redis,
                "memcached": memcached,
                "phpmyadmin": phpmyadmin,
                "tomcat": tomcat,
                "panel": panel,
                "systemdate": systemdate,
                "email": email,
            },
        )

    def ServiceAdmin(
        self,
        *,
        action: Any = None,
        name: Any = None,
        type: Any = None,
        nginx: Any = None,
        mysqld: Any = None,
        redis: Any = None,
        memcached: Any = None,
        phpmyadmin: Any = None,
        openlitespeed: Any = None,
        tomcat: Any = None,
        webserver: Any = None,
        start: Any = None,
        stop: Any = None,
        restart: Any = None,
        reload: Any = None,
        test: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """ServiceAdmin。管理服务器上各类服务的启动、停止、重启和重载。 路由：POST /system action：ServiceAdmin

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/system/ServiceAdmin"""
        return self.client.client.request(
            "system",
            "ServiceAdmin",
            {
                "action": action,
                "name": name,
                "type": type,
                "nginx": nginx,
                "mysqld": mysqld,
                "redis": redis,
                "memcached": memcached,
                "phpmyadmin": phpmyadmin,
                "openlitespeed": openlitespeed,
                "tomcat": tomcat,
                "webserver": webserver,
                "start": start,
                "stop": stop,
                "restart": restart,
                "reload": reload,
                "test": test,
                "status": status,
                "msg": msg,
            },
        )

    def GetAllInfo(
        self,
        *,
        action: Any = None,
        load_average: Any = None,
        title: Any = None,
        network: Any = None,
        cpu: Any = None,
        time: Any = None,
        system: Any = None,
        mem: Any = None,
        version: Any = None,
        iostat: Any = None,
        disk: Any = None
    ) -> Any:
        """GetAllInfo。聚合返回系统全部信息概览。 路由：POST /system action：GetAllInfo

        返回：load_average、title、network、cpu、time、system、mem、version、iostat、disk。
        官方参考：https://docs.bt.cn/api/system/GetAllInfo"""
        return self.client.client.request(
            "system",
            "GetAllInfo",
            {
                "action": action,
                "load_average": load_average,
                "title": title,
                "network": network,
                "cpu": cpu,
                "time": time,
                "system": system,
                "mem": mem,
                "version": version,
                "iostat": iostat,
                "disk": disk,
            },
        )

    def GetNetWorkApi(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """GetNetWorkApi。与 GetNetWork 行为相同，获取实时网络流量和综合系统数据。 路由：POST /system action：GetNetWorkApi

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/system/GetNetWorkApi"""
        return self.client.client.request(
            "system", "GetNetWorkApi", {"action": action, "status": status, "msg": msg}
        )

    def ClearSystem(self, *, action: Any = None) -> Any:
        """ClearSystem。清理系统垃圾文件和临时数据。 路由：POST /system action：ClearSystem

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/system/ClearSystem"""
        return self.client.client.request("system", "ClearSystem", {"action": action})

    def ReWeb(self, *, action: Any = None, status: Any = None, msg: Any = None) -> Any:
        """ReWeb。重启宝塔面板服务。 注意调用后面板服务会短暂中断（约 2~5 秒），API 请求将不可用。 路由：POST /system action：ReWeb

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/system/ReWeb"""
        return self.client.client.request(
            "system", "ReWeb", {"action": action, "status": status, "msg": msg}
        )

    def get_upgrade_log(self, *, status: Any = None, msg: Any = None) -> Any:
        """get_upgrade_log。获取面板最近一次升级的日志内容。 路由：POST /system action：get_upgrade_log

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/system/get_upgrade_log"""
        return self.client.client.request(
            "system", "get_upgrade_log", {"status": status, "msg": msg}
        )

    def reload_task(self) -> Any:
        """reload_task。重启面板的后台任务处理进程。 路由：POST /system action：reload_task

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/system/reload_task"""
        return self.client.client.request("system", "reload_task", {})

    def upgrade_env(self, *, status: Any = None, msg: Any = None) -> Any:
        """upgrade_env。启动面板 Python 运行环境的升级任务（异步执行）。 路由：POST /system action：upgrade_env

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/system/upgrade_env"""
        return self.client.client.request(
            "system", "upgrade_env", {"status": status, "msg": msg}
        )

    def upgrade_env_log(self, *, status: Any = None, msg: Any = None) -> Any:
        """upgrade_env_log。获取面板 Python 运行环境升级的实时日志和执行状态。 路由：POST /system action：upgrade_env_log

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/system/upgrade_env_log"""
        return self.client.client.request(
            "system", "upgrade_env_log", {"status": status, "msg": msg}
        )

    def ReMemory(
        self,
        *,
        memTotal: Any = None,
        memFree: Any = None,
        memRealUsed: Any = None,
        memNewTotalList: Any = None,
        memNewRealUsedList: Any = None
    ) -> Any:
        """ReMemory。执行内存释放操作（sync + drop caches），释放后返回当前内存状态。 路由：POST /system action：ReMemory 警告操作可能耗时较长，建议设置较长的 HTTP 超时（>15s）。

        返回：memTotal、memFree、memRealUsed、memNewTotalList、memNewRealUsedList。
        官方参考：https://docs.bt.cn/api/system/ReMemory"""
        return self.client.client.request(
            "system",
            "ReMemory",
            {
                "memTotal": memTotal,
                "memFree": memFree,
                "memRealUsed": memRealUsed,
                "memNewTotalList": memNewTotalList,
                "memNewRealUsedList": memNewRealUsedList,
            },
        )

    def set_rname(
        self, *, action: Any = None, path: Any = None, name: Any = None
    ) -> Any:
        """set_rname。为指定路径的磁盘分区设置自定义备注名称。 路由：POST /system action：set_rname

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/system/set_rname"""
        return self.client.client.request(
            "system", "set_rname", {"action": action, "path": path, "name": name}
        )


class SiteAPI:
    def __init__(self, client):
        self.client = client.module("site")

    def AddSite(
        self,
        *,
        action: Any = None,
        webname: Any = None,
        path: Any = None,
        type: Any = None,
        version: Any = None,
        port: Any = None,
        type_id: Any = None,
        ps: Any = None,
        ftp: Any = None,
        sql: Any = None,
        codeing: Any = None,
        siteStatus: Any = None,
        siteId: Any = None,
        ftpStatus: Any = None,
        databaseStatus: Any = None,
        gitStatus: Any = None
    ) -> Any:
        """AddSite。创建新网站，支持 PHP 和纯静态两种类型。自动生成 Nginx/Apache 配置、创建网站目录、可选同时创建 FTP 和数据库。 路由：POST /site action：AddSite

        返回：siteStatus、siteId、ftpStatus、databaseStatus、gitStatus。
        官方参考：https://docs.bt.cn/api/site/AddSite"""
        return self.client.client.request(
            "site",
            "AddSite",
            {
                "action": action,
                "webname": webname,
                "path": path,
                "type": type,
                "version": version,
                "port": port,
                "type_id": type_id,
                "ps": ps,
                "ftp": ftp,
                "sql": sql,
                "codeing": codeing,
                "siteStatus": siteStatus,
                "siteId": siteId,
                "ftpStatus": ftpStatus,
                "databaseStatus": databaseStatus,
                "gitStatus": gitStatus,
            },
        )

    def DeleteSite(
        self,
        *,
        action: Any = None,
        id: Any = None,
        webname: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """DeleteSite。删除指定网站，包括其 Nginx/Apache 配置、SSL 证书、日志等关联文件。 路由：POST /site action：DeleteSite

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/DeleteSite"""
        return self.client.client.request(
            "site",
            "DeleteSite",
            {
                "action": action,
                "id": id,
                "webname": webname,
                "status": status,
                "msg": msg,
            },
        )

    def GetPHPVersion(
        self,
        *,
        action: Any = None,
        version: Any = None,
        name: Any = None,
        status: Any = None
    ) -> Any:
        """GetPHPVersion。获取面板上已安装的所有 PHP 版本及运行状态。 路由：POST /site action：GetPHPVersion

        返回：version、name、status。
        官方参考：https://docs.bt.cn/api/site/GetPHPVersion"""
        return self.client.client.request(
            "site",
            "GetPHPVersion",
            {"action": action, "version": version, "name": name, "status": status},
        )

    def get_site_types(
        self, *, action: Any = None, id: Any = None, name: Any = None
    ) -> Any:
        """get_site_types。获取面板中网站的分类列表。 路由：POST /site action：get_site_types

        返回：id、name。
        官方参考：https://docs.bt.cn/api/site/get_site_types"""
        return self.client.client.request(
            "site", "get_site_types", {"action": action, "id": id, "name": name}
        )

    def GetSitePHPVersion(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        phpversion: Any = None,
        tomcat: Any = None,
        tomcatversion: Any = None,
        nodejsversion: Any = None,
        php_other: Any = None
    ) -> Any:
        """GetSitePHPVersion。获取指定网站当前使用的 PHP 版本及其他运行环境信息。 路由：POST /site action：GetSitePHPVersion

        返回：phpversion、tomcat、tomcatversion、nodejsversion、php_other。
        官方参考：https://docs.bt.cn/api/site/GetSitePHPVersion"""
        return self.client.client.request(
            "site",
            "GetSitePHPVersion",
            {
                "action": action,
                "siteName": siteName,
                "phpversion": phpversion,
                "tomcat": tomcat,
                "tomcatversion": tomcatversion,
                "nodejsversion": nodejsversion,
                "php_other": php_other,
            },
        )

    def GetIndex(self, *, action: Any = None, id: Any = None) -> Any:
        """GetIndex。获取指定网站的默认文档（首页文件）列表。 路由：POST /site action：GetIndex 返回类型：String（非 JSON）

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/GetIndex"""
        return self.client.client.request(
            "site", "GetIndex", {"action": action, "id": id}
        )

    def GetDirUserINI(
        self,
        *,
        action: Any = None,
        id: Any = None,
        path: Any = None,
        sync_git: Any = None,
        logs: Any = None,
        userini: Any = None,
        runPath: Any = None,
        pass_: Any = None
    ) -> Any:
        """GetDirUserINI。获取指定网站的目录保护和安全配置状态，包括防跨站攻击、日志开关、Git 同步及密码访问状态。 路由：POST /site action：GetDirUserINI

        返回：sync_git、logs、userini、runPath、pass。
        官方参考：https://docs.bt.cn/api/site/GetDirUserINI"""
        return self.client.client.request(
            "site",
            "GetDirUserINI",
            {
                "action": action,
                "id": id,
                "path": path,
                "sync_git": sync_git,
                "logs": logs,
                "userini": userini,
                "runPath": runPath,
                "pass": pass_,
            },
        )

    def GetLimitNet(
        self,
        *,
        action: Any = None,
        id: Any = None,
        perserver: Any = None,
        perip: Any = None,
        limit_rate: Any = None,
        value: Any = None
    ) -> Any:
        """GetLimitNet。获取指定网站的流量限制和并发连接配置。 路由：POST /site action：GetLimitNet

        返回：perserver、perip、limit_rate、value。
        官方参考：https://docs.bt.cn/api/site/GetLimitNet"""
        return self.client.client.request(
            "site",
            "GetLimitNet",
            {
                "action": action,
                "id": id,
                "perserver": perserver,
                "perip": perip,
                "limit_rate": limit_rate,
                "value": value,
            },
        )

    def GetSSL(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        status: Any = None,
        oid: Any = None,
        domain: Any = None,
        key: Any = None,
        csr: Any = None,
        type: Any = None,
        httpTohttps: Any = None,
        cert_data: Any = None,
        tls_versions: Any = None,
        auth_type: Any = None,
        email: Any = None
    ) -> Any:
        """GetSSL。获取指定网站的 SSL 证书完整信息，包括证书部署状态、域名列表、TLS 协议版本配置。 路由：POST /site action：GetSSL

        返回：status、oid、domain、key、csr、type、httpTohttps、cert_data、tls_versions、auth_type、email。
        官方参考：https://docs.bt.cn/api/site/GetSSL"""
        return self.client.client.request(
            "site",
            "GetSSL",
            {
                "action": action,
                "siteName": siteName,
                "status": status,
                "oid": oid,
                "domain": domain,
                "key": key,
                "csr": csr,
                "type": type,
                "httpTohttps": httpTohttps,
                "cert_data": cert_data,
                "tls_versions": tls_versions,
                "auth_type": auth_type,
                "email": email,
            },
        )

    def get_404_config(
        self, *, action: Any = None, siteName: Any = None, status: Any = None
    ) -> Any:
        """get_404_config / set_404_config。获取或设置网站的自定义 404 页面状态。 路由：POST /site action：get_404_config 或 set_404_config

        返回：status。
        官方参考：https://docs.bt.cn/api/site/get_404_config"""
        return self.client.client.request(
            "site",
            "get_404_config",
            {"action": action, "siteName": siteName, "status": status},
        )

    def GetSiteRunPath(
        self,
        *,
        action: Any = None,
        id: Any = None,
        runPath: Any = None,
        dirs: Any = None
    ) -> Any:
        """GetSiteRunPath。获取网站的 PHP 运行目录配置。 路由：POST /site action：GetSiteRunPath

        返回：runPath、dirs。
        官方参考：https://docs.bt.cn/api/site/GetSiteRunPath"""
        return self.client.client.request(
            "site",
            "GetSiteRunPath",
            {"action": action, "id": id, "runPath": runPath, "dirs": dirs},
        )

    def GetRewriteList(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        rewrite: Any = None,
        default_list: Any = None
    ) -> Any:
        """GetRewriteList。获取可用的伪静态（URL 重写）规则模板列表，用于 Nginx/Apache 的 URL 美化。 路由：POST /site action：GetRewriteList

        返回：rewrite、default_list。
        官方参考：https://docs.bt.cn/api/site/GetRewriteList"""
        return self.client.client.request(
            "site",
            "GetRewriteList",
            {
                "action": action,
                "siteName": siteName,
                "rewrite": rewrite,
                "default_list": default_list,
            },
        )

    def get_ssl_protocol(self, *, action: Any = None, TLSv1: Any = None) -> Any:
        """get_ssl_protocol / set_ssl_protocol。获取或设置网站的 TLS 协议版本开关。 路由：POST /site action：get_ssl_protocol 或 set_ssl_protocol

        返回：TLSv1。
        官方参考：https://docs.bt.cn/api/site/get_ssl_protocol"""
        return self.client.client.request(
            "site", "get_ssl_protocol", {"action": action, "TLSv1": TLSv1}
        )

    def get_https_settings(
        self,
        *,
        action: Any = None,
        status: Any = None,
        code: Any = None,
        timestamp: Any = None
    ) -> Any:
        """get_https_settings。获取网站的 HTTPS 模式及 HTTP→HTTPS 跳转状态。 路由：POST /site action：get_https_settings

        返回：status、code、timestamp。
        官方参考：https://docs.bt.cn/api/site/get_https_settings"""
        return self.client.client.request(
            "site",
            "get_https_settings",
            {"action": action, "status": status, "code": code, "timestamp": timestamp},
        )

    def SiteStop(
        self,
        *,
        action: Any = None,
        id: Any = None,
        name: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """SiteStop / SiteStart。停止或启动指定的网站。 路由：POST /site action：SiteStop 或 SiteStart

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/SiteStop"""
        return self.client.client.request(
            "site",
            "SiteStop",
            {"action": action, "id": id, "name": name, "status": status, "msg": msg},
        )

    def SetEdate(
        self,
        *,
        action: Any = None,
        id: Any = None,
        edate: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """SetEdate。设置网站的到期时间。到期后网站将自动停止。 路由：POST /site action：SetEdate

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/SetEdate"""
        return self.client.client.request(
            "site",
            "SetEdate",
            {"action": action, "id": id, "edate": edate, "status": status, "msg": msg},
        )

    def SetLimitNet(
        self,
        *,
        action: Any = None,
        id: Any = None,
        perserver: Any = None,
        perip: Any = None,
        limit_rate: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """SetLimitNet。设置网站的流量限制、并发连接限制和单连接速率限制。 路由：POST /site action：SetLimitNet

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/SetLimitNet"""
        return self.client.client.request(
            "site",
            "SetLimitNet",
            {
                "action": action,
                "id": id,
                "perserver": perserver,
                "perip": perip,
                "limit_rate": limit_rate,
                "status": status,
                "msg": msg,
            },
        )

    def GetHasPwd(
        self, *, action: Any = None, id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """GetHasPwd / CloseHasPwd。查看或关闭网站的密码访问保护（HTTP Basic Auth）。 路由：POST /site

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/GetHasPwd"""
        return self.client.client.request(
            "site",
            "GetHasPwd",
            {"action": action, "id": id, "status": status, "msg": msg},
        )

    def SetHasPwd(
        self,
        *,
        action: Any = None,
        id: Any = None,
        username: Any = None,
        password: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """SetHasPwd。为网站设置基于 HTTP Basic Auth 的密码访问保护。 路由：POST /site action：SetHasPwd

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/SetHasPwd"""
        return self.client.client.request(
            "site",
            "SetHasPwd",
            {
                "action": action,
                "id": id,
                "username": username,
                "password": password,
                "status": status,
                "msg": msg,
            },
        )

    def Get301Status(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        domain: Any = None,
        src: Any = None,
        status: Any = None,
        url: Any = None
    ) -> Any:
        """Get301Status。获取当前 301 重定向配置。 路由：POST /site action：Get301Status

        返回：domain、src、status、url。
        官方参考：https://docs.bt.cn/api/site/Get301Status"""
        return self.client.client.request(
            "site",
            "Get301Status",
            {
                "action": action,
                "siteName": siteName,
                "domain": domain,
                "src": src,
                "status": status,
                "url": url,
            },
        )

    def Set301Status(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        srcDomain: Any = None,
        toDomain: Any = None,
        type: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """Set301Status。为网站设置 301 永久重定向规则，将指定来源域名跳转到目标 URL。 路由：POST /site action：Set301Status

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/Set301Status"""
        return self.client.client.request(
            "site",
            "Set301Status",
            {
                "action": action,
                "siteName": siteName,
                "srcDomain": srcDomain,
                "toDomain": toDomain,
                "type": type,
                "status": status,
                "msg": msg,
            },
        )

    def AddDomain(
        self,
        *,
        action: Any = None,
        id: Any = None,
        webname: Any = None,
        domain: Any = None,
        domains: Any = None
    ) -> Any:
        """AddDomain。为已有网站添加额外域名绑定。 路由：POST /site action：AddDomain

        返回：domains。
        官方参考：https://docs.bt.cn/api/site/AddDomain"""
        return self.client.client.request(
            "site",
            "AddDomain",
            {
                "action": action,
                "id": id,
                "webname": webname,
                "domain": domain,
                "domains": domains,
            },
        )

    def GetDnsApi(
        self,
        *,
        action: Any = None,
        name: Any = None,
        title: Any = None,
        ps: Any = None,
        data: Any = None,
        help: Any = None,
        key: Any = None
    ) -> Any:
        """GetDnsApi。获取面板支持的 DNS API 提供商列表，用于 SSL 证书的 DNS-01 域名验证。 路由：POST /site action：GetDnsApi

        返回：name、title、ps、data、help、key。
        官方参考：https://docs.bt.cn/api/site/GetDnsApi"""
        return self.client.client.request(
            "site",
            "GetDnsApi",
            {
                "action": action,
                "name": name,
                "title": title,
                "ps": ps,
                "data": data,
                "help": help,
                "key": key,
            },
        )

    def CloseSSLConf(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        updateOf: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """CloseSSLConf。关闭指定网站的 SSL 证书，之后网站将仅通过 HTTP 访问。 路由：POST /site action：CloseSSLConf

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/CloseSSLConf"""
        return self.client.client.request(
            "site",
            "CloseSSLConf",
            {
                "action": action,
                "siteName": siteName,
                "updateOf": updateOf,
                "status": status,
                "msg": msg,
            },
        )

    def CloseToHttps(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """CloseToHttps / HttpToHttps。关闭或开启 HTTP 到 HTTPS 的强制跳转。 路由：POST /site action：CloseToHttps 或 HttpToHttps

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/CloseToHttps"""
        return self.client.client.request(
            "site",
            "CloseToHttps",
            {"action": action, "siteName": siteName, "status": status, "msg": msg},
        )

    def GetSiteDomains(
        self, *, action: Any = None, id: Any = None, domains: Any = None
    ) -> Any:
        """GetSiteDomains。获取指定网站绑定的所有域名详情，包含 SSL 申请状态、DNS 状态等信息。 路由：POST /site action：GetSiteDomains

        返回：domains。
        官方参考：https://docs.bt.cn/api/site/GetSiteDomains"""
        return self.client.client.request(
            "site", "GetSiteDomains", {"action": action, "id": id, "domains": domains}
        )

    def GetDefaultSite(
        self, *, action: Any = None, sites: Any = None, defaultSite: Any = None
    ) -> Any:
        """GetDefaultSite。获取面板默认站点配置，包括当前是否有默认站点、站点列表。 路由：POST /site action：GetDefaultSite

        返回：sites、defaultSite。
        官方参考：https://docs.bt.cn/api/site/GetDefaultSite"""
        return self.client.client.request(
            "site",
            "GetDefaultSite",
            {"action": action, "sites": sites, "defaultSite": defaultSite},
        )

    def GetRewriteLists(
        self,
        *,
        action: Any = None,
        err_site: Any = None,
        site_rewrites: Any = None,
        template_rewrites: Any = None
    ) -> Any:
        """GetRewriteLists。获取所有可用的伪静态规则模板文件列表，按站点和模板分类。 路由：POST /site action：GetRewriteLists

        返回：err_site、site_rewrites、template_rewrites。
        官方参考：https://docs.bt.cn/api/site/GetRewriteLists"""
        return self.client.client.request(
            "site",
            "GetRewriteLists",
            {
                "action": action,
                "err_site": err_site,
                "site_rewrites": site_rewrites,
                "template_rewrites": template_rewrites,
            },
        )

    def open_cdn_ip(
        self,
        *,
        status: Any = None,
        msg: Any = None,
        cdn_ip: Any = None,
        cdn_recursive: Any = None,
        header_cdn: Any = None,
        action: Any = None
    ) -> Any:
        """open_cdn_ip / get_cdn_ip_settings。管理网站的 CDN IP 获取配置，使网站在 CDN 后能获取真实客户端 IP。 路由：POST /site action：open_cdn_ip 或 get_cdn_ip_settings

        返回：status、msg、cdn_ip、cdn_recursive、header_cdn。
        官方参考：https://docs.bt.cn/api/site/open_cdn_ip"""
        return self.client.client.request(
            "site",
            "open_cdn_ip",
            {
                "status": status,
                "msg": msg,
                "cdn_ip": cdn_ip,
                "cdn_recursive": cdn_recursive,
                "header_cdn": header_cdn,
                "action": action,
            },
        )

    def set_global_http2https(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """set_global_http2https / get_https_settings。设置或获取全局 HTTP→HTTPS 跳转配置。 路由：POST /site action：set_global_http2https

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/set_global_http2https"""
        return self.client.client.request(
            "site",
            "set_global_http2https",
            {"action": action, "status": status, "msg": msg},
        )

    def SetSSL(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        key: Any = None,
        csr: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """SetSSL。为指定网站部署自定义 SSL 证书（PEM 格式）。面板会验证证书和私钥的匹配性、证书链完整性，验证通过后写入配置并重载 Web 服务器。 路由：POST /site action：SetSSL

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/SetSSL"""
        return self.client.client.request(
            "site",
            "SetSSL",
            {
                "action": action,
                "siteName": siteName,
                "key": key,
                "csr": csr,
                "status": status,
                "msg": msg,
            },
        )

    def ToBackup(
        self, *, action: Any = None, id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """ToBackup。备份指定网站的所有文件。 路由：POST /site action：ToBackup

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/ToBackup"""
        return self.client.client.request(
            "site",
            "ToBackup",
            {"action": action, "id": id, "status": status, "msg": msg},
        )

    def logsOpen(
        self, *, action: Any = None, id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """logsOpen。开启网站的访问日志记录。 路由：POST /site action：logsOpen

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/logsOpen"""
        return self.client.client.request(
            "site",
            "logsOpen",
            {"action": action, "id": id, "status": status, "msg": msg},
        )

    def webserverprep(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """webserverprep。Web 服务器环境预检查，用于安装或切换 Web 服务器（Nginx/Apache/OpenLiteSpeed）前验证环境。 路由：POST /site action：webserverprep

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/webserverprep"""
        return self.client.client.request(
            "site", "webserverprep", {"action": action, "status": status, "msg": msg}
        )

    def create_flow_rule(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """create_flow_rule。创建网站流量统计规则。 路由：POST /site action：create_flow_rule

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/create_flow_rule"""
        return self.client.client.request(
            "site", "create_flow_rule", {"action": action, "status": status, "msg": msg}
        )

    def get_domains(self, *, action: Any = None, siteName: Any = None) -> Any:
        """get_domains。获取指定网站绑定的域名列表。 路由：POST /site action：get_domains

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/get_domains"""
        return self.client.client.request(
            "site", "get_domains", {"action": action, "siteName": siteName}
        )

    def GetDirBinding(
        self,
        *,
        action: Any = None,
        id: Any = None,
        run_path: Any = None,
        dirs: Any = None,
        binding: Any = None
    ) -> Any:
        """GetDirBinding。获取指定网站的子目录（二级域名）绑定列表。 路由：POST /site action：GetDirBinding

        返回：run_path、dirs、binding。
        官方参考：https://docs.bt.cn/api/site/GetDirBinding"""
        return self.client.client.request(
            "site",
            "GetDirBinding",
            {
                "action": action,
                "id": id,
                "run_path": run_path,
                "dirs": dirs,
                "binding": binding,
            },
        )

    def get_https_mode(self, *, action: Any = None) -> Any:
        """get_https_mode。获取面板 HTTPS 全局模式。false 为宽松模式（未部署 SSL 时仍可 HTTP 访问），true 为严格模式。 路由：POST /site action：get_https_mode

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/get_https_mode"""
        return self.client.client.request("site", "get_https_mode", {"action": action})

    def get_site_errlog(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """get_site_errlog。获取指定网站的错误日志，自动根据 Web 服务器类型和项目类型定位日志文件。 路由：POST /site action：get_site_errlog

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/get_site_errlog"""
        return self.client.client.request(
            "site",
            "get_site_errlog",
            {"action": action, "siteName": siteName, "status": status, "msg": msg},
        )

    def create_default_conf(
        self,
        *,
        action: Any = None,
        page_404: Any = None,
        page_index: Any = None,
        log_split: Any = None,
        cdn_ip: Any = None,
        cdn_recursive: Any = None,
        log_path: Any = None
    ) -> Any:
        """create_default_conf。获取新建网站时的全局默认配置状态，包括 404 页面、默认首页、日志切割、CDN IP 获取等开关。 路由：POST /site action：create_default_conf

        返回：page_404、page_index、log_split、cdn_ip、cdn_recursive、log_path。
        官方参考：https://docs.bt.cn/api/site/create_default_conf"""
        return self.client.client.request(
            "site",
            "create_default_conf",
            {
                "action": action,
                "page_404": page_404,
                "page_index": page_index,
                "log_split": log_split,
                "cdn_ip": cdn_ip,
                "cdn_recursive": cdn_recursive,
                "log_path": log_path,
            },
        )

    def get_Scan(
        self,
        *,
        action: Any = None,
        info: Any = None,
        time: Any = None,
        loophole_num: Any = None,
        site_num: Any = None
    ) -> Any:
        """get_Scan。获取最近一次网站漏洞扫描的缓存结果。 路由：POST /site action：get_Scan

        返回：info、time、loophole_num、site_num。
        官方参考：https://docs.bt.cn/api/site/get_Scan"""
        return self.client.client.request(
            "site",
            "get_Scan",
            {
                "action": action,
                "info": info,
                "time": time,
                "loophole_num": loophole_num,
                "site_num": site_num,
            },
        )

    def get_restart_task(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """get_restart_task。查询 Apache/Nginx 守护进程（自动重启）任务的配置状态。 路由：POST /site action：get_restart_task

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/get_restart_task"""
        return self.client.client.request(
            "site", "get_restart_task", {"action": action, "status": status, "msg": msg}
        )

    def get_cdn_ip_settings(
        self,
        *,
        action: Any = None,
        cdn_ip: Any = None,
        cdn_recursive: Any = None,
        header_cdn: Any = None,
        white_ips: Any = None
    ) -> Any:
        """get_cdn_ip_settings。获取面板全局的 CDN 客户端真实 IP 获取配置。 路由：POST /site action：get_cdn_ip_settings

        返回：cdn_ip、cdn_recursive、header_cdn、white_ips。
        官方参考：https://docs.bt.cn/api/site/get_cdn_ip_settings"""
        return self.client.client.request(
            "site",
            "get_cdn_ip_settings",
            {
                "action": action,
                "cdn_ip": cdn_ip,
                "cdn_recursive": cdn_recursive,
                "header_cdn": header_cdn,
                "white_ips": white_ips,
            },
        )

    def get_sites_ftp(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        site_id: Any = None,
        status: Any = None,
        msg: Any = None,
        info: Any = None
    ) -> Any:
        """get_sites_ftp。查询指定网站是否关联了 FTP 账户及其信息。 路由：POST /site action：get_sites_ftp

        返回：status、msg、info。
        官方参考：https://docs.bt.cn/api/site/get_sites_ftp"""
        return self.client.client.request(
            "site",
            "get_sites_ftp",
            {
                "action": action,
                "siteName": siteName,
                "site_id": site_id,
                "status": status,
                "msg": msg,
                "info": info,
            },
        )

    def get_cron_scanin_info(
        self,
        *,
        action: Any = None,
        cycle: Any = None,
        channel: Any = None,
        status: Any = None
    ) -> Any:
        """get_cron_scanin_info。获取漏洞扫描定时任务的当前配置，包括扫描周期、推送渠道和开关状态。 路由：POST /site action：get_cron_scanin_info

        返回：cycle、channel、status。
        官方参考：https://docs.bt.cn/api/site/get_cron_scanin_info"""
        return self.client.client.request(
            "site",
            "get_cron_scanin_info",
            {"action": action, "cycle": cycle, "channel": channel, "status": status},
        )

    def SetSSLConf(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        first_domain: Any = None,
        isBatch: Any = None,
        status: Any = None,
        msg: Any = None,
        csr: Any = None
    ) -> Any:
        """SetSSLConf。为指定网站开启 SSL（HTTPS），兼容 Nginx/Apache 以及 PHP/Node/Java/Go 等多种项目类型。 路由：POST /site action：SetSSLConf

        返回：status、msg、csr。
        官方参考：https://docs.bt.cn/api/site/SetSSLConf"""
        return self.client.client.request(
            "site",
            "SetSSLConf",
            {
                "action": action,
                "siteName": siteName,
                "first_domain": first_domain,
                "isBatch": isBatch,
                "status": status,
                "msg": msg,
                "csr": csr,
            },
        )

    def get_generated_flow_info(
        self, *, action: Any = None, length: Any = None, request: Any = None
    ) -> Any:
        """get_generated_flow_info。获取网站的流量统计摘要，包括请求数和流量总量。 需要安装「网站监控报表」插件。 路由：POST /site action：get_generated_flow_info

        返回：length、request。
        官方参考：https://docs.bt.cn/api/site/get_generated_flow_info"""
        return self.client.client.request(
            "site",
            "get_generated_flow_info",
            {"action": action, "length": length, "request": request},
        )

    def check_total_install_info(
        self,
        *,
        action: Any = None,
        total_status: Any = None,
        nginx_status: Any = None,
        buy_status: Any = None
    ) -> Any:
        """check_total_install_info。检查「网站监控报表」插件是否已安装、版本是否满足要求以及是否有购买授权。 路由：POST /site action：check_total_install_info

        返回：total_status、nginx_status、buy_status。
        官方参考：https://docs.bt.cn/api/site/check_total_install_info"""
        return self.client.client.request(
            "site",
            "check_total_install_info",
            {
                "action": action,
                "total_status": total_status,
                "nginx_status": nginx_status,
                "buy_status": buy_status,
            },
        )

    def set_ignore_view_domain_title(
        self, *, action: Any = None, status: Any = None
    ) -> Any:
        """set_ignore_view_domain_title。设置忽略面板域名推广横幅，关闭后在域名相关的页面不再显示推广信息。 路由：POST /site action：set_ignore_view_domain_title

        返回：status。
        官方参考：https://docs.bt.cn/api/site/set_ignore_view_domain_title"""
        return self.client.client.request(
            "site", "set_ignore_view_domain_title", {"action": action, "status": status}
        )

    def get_view_title_content(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """get_view_title_content。获取面板在域名相关页面显示的推广横幅 HTML 内容及其显示/隐藏状态。 路由：POST /site action：get_view_title_content

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/get_view_title_content"""
        return self.client.client.request(
            "site",
            "get_view_title_content",
            {"action": action, "status": status, "msg": msg},
        )

    def set_https_mode(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """set_https_mode。切换面板 HTTPS 全局模式。宽松模式下未部署 SSL 的网站仍可通过 HTTP 访问，严格模式下强制 HTTPS。 路由：POST /site action：set_https_mode

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/set_https_mode"""
        return self.client.client.request(
            "site", "set_https_mode", {"action": action, "status": status, "msg": msg}
        )

    def CloseTomcat(self, *, action: Any = None, siteName: Any = None) -> Any:
        """CloseTomcat。移除指定网站的 Tomcat 反向代理配置（Nginx/Apache 到 Tomcat 的转发）。 路由：POST /site action：CloseTomcat

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/CloseTomcat"""
        return self.client.client.request(
            "site", "CloseTomcat", {"action": action, "siteName": siteName}
        )

    def set_create_default_conf(
        self,
        *,
        action: Any = None,
        page_404: Any = None,
        page_index: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """set_create_default_conf。设置新建网站时的全局默认配置，如 404 页面、默认首页等开关。 路由：POST /site action：set_create_default_conf

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/set_create_default_conf"""
        return self.client.client.request(
            "site",
            "set_create_default_conf",
            {
                "action": action,
                "page_404": page_404,
                "page_index": page_index,
                "status": status,
                "msg": msg,
            },
        )

    def set_404_config(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """set_404_config。为指定网站开启或关闭自定义 404 错误页面。 路由：POST /site action：set_404_config

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/set_404_config"""
        return self.client.client.request(
            "site",
            "set_404_config",
            {"action": action, "siteName": siteName, "status": status, "msg": msg},
        )

    def set_free_total_status(
        self,
        *,
        action: Any = None,
        site_id: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """set_free_total_status。设置指定网站的免费流量限制开关，也可设为 global 进行全局配置。 路由：POST /site action：set_free_total_status

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/set_free_total_status"""
        return self.client.client.request(
            "site",
            "set_free_total_status",
            {"action": action, "site_id": site_id, "status": status, "msg": msg},
        )

    def get_free_total_status(
        self,
        *,
        action: Any = None,
        site_id: Any = None,
        status: Any = None,
        data: Any = None,
        msg: Any = None
    ) -> Any:
        """get_free_total_status。查询指定网站或全局的免费流量限制开关状态。 路由：POST /site action：get_free_total_status

        返回：status、data、msg。
        官方参考：https://docs.bt.cn/api/site/get_free_total_status"""
        return self.client.client.request(
            "site",
            "get_free_total_status",
            {
                "action": action,
                "site_id": site_id,
                "status": status,
                "data": data,
                "msg": msg,
            },
        )

    def set_security_headers(
        self,
        *,
        action: Any = None,
        site_name: Any = None,
        security_info: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """set_security_headers。为指定网站配置 HTTP 安全响应头（如 X-Frame-Options、X-Content-Type-Options 等）。 路由：POST /site action：set_security_headers

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/set_security_headers"""
        return self.client.client.request(
            "site",
            "set_security_headers",
            {
                "action": action,
                "site_name": site_name,
                "security_info": security_info,
                "status": status,
                "msg": msg,
            },
        )

    def SetRewriteLists(
        self, *, action: Any = None, sites: Any = None, rewrite_data: Any = None
    ) -> Any:
        """SetRewriteLists。批量为多个网站设置伪静态模板文件。 路由：POST /site action：SetRewriteLists

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/SetRewriteLists"""
        return self.client.client.request(
            "site",
            "SetRewriteLists",
            {"action": action, "sites": sites, "rewrite_data": rewrite_data},
        )

    def set_dns_domains(
        self,
        *,
        action: Any = None,
        domains: Any = None,
        status: Any = None,
        success_list: Any = None,
        err_list: Any = None
    ) -> Any:
        """set_dns_domains。批量为多个域名设置 DNS API 解析记录（自动添加/更新 DNS 解析）。 路由：POST /site action：set_dns_domains

        返回：status、success_list、err_list。
        官方参考：https://docs.bt.cn/api/site/set_dns_domains"""
        return self.client.client.request(
            "site",
            "set_dns_domains",
            {
                "action": action,
                "domains": domains,
                "status": status,
                "success_list": success_list,
                "err_list": err_list,
            },
        )

    def test_domains_api(self, *, action: Any = None, domains: Any = None) -> Any:
        """test_domains_api。检查指定域名是否已配置有效的 DNS API 密钥，用于 SSL 证书自动续签等场景。 路由：POST /site action：test_domains_api

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/test_domains_api"""
        return self.client.client.request(
            "site", "test_domains_api", {"action": action, "domains": domains}
        )

    def multiple_basedir(
        self,
        *,
        action: Any = None,
        site_ids: Any = None,
        stat: Any = None,
        succeed: Any = None,
        errors: Any = None
    ) -> Any:
        """multiple_basedir。批量为多个网站开启或关闭防跨站攻击保护（PHP open_basedir 限制）。 路由：POST /site action：multiple_basedir

        返回：succeed、errors。
        官方参考：https://docs.bt.cn/api/site/multiple_basedir"""
        return self.client.client.request(
            "site",
            "multiple_basedir",
            {
                "action": action,
                "site_ids": site_ids,
                "stat": stat,
                "succeed": succeed,
                "errors": errors,
            },
        )

    def apacheAddPort(self, *, action: Any = None, port: Any = None) -> Any:
        """apacheAddPort。为 Apache Web 服务器添加额外的 SSL 监听端口。仅在 Apache 环境下有效，Nginx 环境返回 null。 路由：POST /site action：apacheAddPort

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/apacheAddPort"""
        return self.client.client.request(
            "site", "apacheAddPort", {"action": action, "port": port}
        )

    def CloseHasPwd(
        self, *, action: Any = None, id: Any = None, status: Any = None
    ) -> Any:
        """CloseHasPwd。关闭指定网站的密码访问保护（HTTP Basic Auth）。 路由：POST /site action：CloseHasPwd

        返回：status。
        官方参考：https://docs.bt.cn/api/site/CloseHasPwd"""
        return self.client.client.request(
            "site", "CloseHasPwd", {"action": action, "id": id, "status": status}
        )

    def get_sites_log_path(self, *, action: Any = None, siteName: Any = None) -> Any:
        """get_sites_log_path。获取指定网站的 Web 日志存储路径。 路由：POST /site action：get_sites_log_path

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/get_sites_log_path"""
        return self.client.client.request(
            "site", "get_sites_log_path", {"action": action, "siteName": siteName}
        )

    def list(
        self,
        *,
        action: Any = None,
        info: Any = None,
        time: Any = None,
        loophole_num: Any = None,
        site_num: Any = None
    ) -> Any:
        """list。获取最近一次网站漏洞扫描的缓存信息，包括扫描结果、漏洞数量和网站总数。 路由：POST /site action：list

        返回：info、time、loophole_num、site_num。
        官方参考：https://docs.bt.cn/api/site/list"""
        return self.client.client.request(
            "site",
            "list",
            {
                "action": action,
                "info": info,
                "time": time,
                "loophole_num": loophole_num,
                "site_num": site_num,
            },
        )

    def set_ssl_protocol(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        protocol: Any = None,
        status: Any = None
    ) -> Any:
        """set_ssl_protocol。设置指定网站允许的 TLS 协议版本。 路由：POST /site action：set_ssl_protocol

        返回：status。
        官方参考：https://docs.bt.cn/api/site/set_ssl_protocol"""
        return self.client.client.request(
            "site",
            "set_ssl_protocol",
            {
                "action": action,
                "siteName": siteName,
                "protocol": protocol,
                "status": status,
            },
        )

    def site_rname(
        self,
        *,
        action: Any = None,
        id: Any = None,
        rname: Any = None,
        status: Any = None
    ) -> Any:
        """site_rname。修改网站的备注名称/别名。 路由：POST /site action：site_rname

        返回：status。
        官方参考：https://docs.bt.cn/api/site/site_rname"""
        return self.client.client.request(
            "site",
            "site_rname",
            {"action": action, "id": id, "rname": rname, "status": status},
        )

    def set_site_etime_multiple(
        self,
        *,
        action: Any = None,
        sites_id: Any = None,
        edate: Any = None,
        status: Any = None,
        success: Any = None,
        error: Any = None
    ) -> Any:
        """set_site_etime_multiple。批量为多个网站设置到期时间。 路由：POST /site action：set_site_etime_multiple

        返回：status、success、error。
        官方参考：https://docs.bt.cn/api/site/set_site_etime_multiple"""
        return self.client.client.request(
            "site",
            "set_site_etime_multiple",
            {
                "action": action,
                "sites_id": sites_id,
                "edate": edate,
                "status": status,
                "success": success,
                "error": error,
            },
        )

    def multiple_limit_net(
        self,
        *,
        action: Any = None,
        site_ids: Any = None,
        perserver: Any = None,
        perip: Any = None,
        limit_rate: Any = None,
        close_limit_net: Any = None,
        succeed: Any = None,
        errors: Any = None
    ) -> Any:
        """multiple_limit_net。批量为多个网站设置并发连接数和流量限制。 路由：POST /site action：multiple_limit_net

        返回：succeed、errors。
        官方参考：https://docs.bt.cn/api/site/multiple_limit_net"""
        return self.client.client.request(
            "site",
            "multiple_limit_net",
            {
                "action": action,
                "site_ids": site_ids,
                "perserver": perserver,
                "perip": perip,
                "limit_rate": limit_rate,
                "close_limit_net": close_limit_net,
                "succeed": succeed,
                "errors": errors,
            },
        )

    def SetPHPVersion(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        version: Any = None,
        status: Any = None
    ) -> Any:
        """SetPHPVersion。切换指定网站的 PHP 版本。 路由：POST /site action：SetPHPVersion

        返回：status。
        官方参考：https://docs.bt.cn/api/site/SetPHPVersion"""
        return self.client.client.request(
            "site",
            "SetPHPVersion",
            {
                "action": action,
                "siteName": siteName,
                "version": version,
                "status": status,
            },
        )

    def get_dir_auth(
        self, *, action: Any = None, id: Any = None, siteName: Any = None
    ) -> Any:
        """get_dir_auth。获取指定网站的目录密码保护（HTTP Basic Auth）配置列表。 路由：POST /site action：get_dir_auth

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/get_dir_auth"""
        return self.client.client.request(
            "site", "get_dir_auth", {"action": action, "id": id, "siteName": siteName}
        )

    def set_sites_log_path(
        self, *, action: Any = None, log_path: Any = None, status: Any = None
    ) -> Any:
        """set_sites_log_path。设置指定网站 Web 日志的存储目录路径。 路由：POST /site action：set_sites_log_path

        返回：status。
        官方参考：https://docs.bt.cn/api/site/set_sites_log_path"""
        return self.client.client.request(
            "site",
            "set_sites_log_path",
            {"action": action, "log_path": log_path, "status": status},
        )

    def set_sites_ftp(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        site_id: Any = None,
        ftp_name: Any = None,
        ftp_pwd: Any = None,
        ftp_id: Any = None,
        ftp_status: Any = None,
        status: Any = None,
        info: Any = None
    ) -> Any:
        """set_sites_ftp。为指定网站创建或关联 FTP 账户。 路由：POST /site action：set_sites_ftp

        返回：status、info。
        官方参考：https://docs.bt.cn/api/site/set_sites_ftp"""
        return self.client.client.request(
            "site",
            "set_sites_ftp",
            {
                "action": action,
                "siteName": siteName,
                "site_id": site_id,
                "ftp_name": ftp_name,
                "ftp_pwd": ftp_pwd,
                "ftp_id": ftp_id,
                "ftp_status": ftp_status,
                "status": status,
                "info": info,
            },
        )

    def set_cron_scanin_info(
        self,
        *,
        action: Any = None,
        status: Any = None,
        day: Any = None,
        channel: Any = None
    ) -> Any:
        """set_cron_scanin_info。配置漏洞扫描定时任务的执行周期、消息推送渠道和开关状态。 路由：POST /site action：set_cron_scanin_info

        返回：status。
        官方参考：https://docs.bt.cn/api/site/set_cron_scanin_info"""
        return self.client.client.request(
            "site",
            "set_cron_scanin_info",
            {"action": action, "status": status, "day": day, "channel": channel},
        )

    def SetRewriteTel(
        self,
        *,
        action: Any = None,
        name: Any = None,
        data: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """SetRewriteTel。将自定义 URL 重写（伪静态）规则保存为模板文件。 路由：POST /site action：SetRewriteTel

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/SetRewriteTel"""
        return self.client.client.request(
            "site",
            "SetRewriteTel",
            {
                "action": action,
                "name": name,
                "data": data,
                "status": status,
                "msg": msg,
            },
        )

    def HttpToHttps(
        self, *, action: Any = None, siteName: Any = None, status: Any = None
    ) -> Any:
        """HttpToHttps。为已部署 SSL 证书的网站开启 HTTP → HTTPS 自动跳转。 前置条件：网站已部署有效的 SSL 证书。 路由：POST /site action：HttpToHttps

        返回：status。
        官方参考：https://docs.bt.cn/api/site/HttpToHttps"""
        return self.client.client.request(
            "site",
            "HttpToHttps",
            {"action": action, "siteName": siteName, "status": status},
        )

    def GetSiteLogs(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """GetSiteLogs。获取指定网站的 Web 访问日志内容。 路由：POST /site action：GetSiteLogs

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/GetSiteLogs"""
        return self.client.client.request(
            "site",
            "GetSiteLogs",
            {"action": action, "siteName": siteName, "status": status, "msg": msg},
        )

    def get_security_headers(
        self,
        *,
        action: Any = None,
        site_name: Any = None,
        x_xss_protection: Any = None,
        x_content_type_options: Any = None,
        referrer_policy: Any = None,
        content_security_policy: Any = None,
        permissions_policy: Any = None
    ) -> Any:
        """get_security_headers。获取指定网站的 HTTP 安全响应头配置状态。 路由：POST /site action：get_security_headers

        返回：x_xss_protection、x_content_type_options、referrer_policy、content_security_policy、permissions_policy。
        官方参考：https://docs.bt.cn/api/site/get_security_headers"""
        return self.client.client.request(
            "site",
            "get_security_headers",
            {
                "action": action,
                "site_name": site_name,
                "x_xss_protection": x_xss_protection,
                "x_content_type_options": x_content_type_options,
                "referrer_policy": referrer_policy,
                "content_security_policy": content_security_policy,
                "permissions_policy": permissions_policy,
            },
        )

    def set_site_ignore_https_mode(
        self, *, action: Any = None, siteName: Any = None, status: Any = None
    ) -> Any:
        """set_site_ignore_https_mode。设置指定网站是否忽略面板全局的 HTTPS 强制跳转规则。 路由：POST /site action：set_site_ignore_https_mode

        返回：status。
        官方参考：https://docs.bt.cn/api/site/set_site_ignore_https_mode"""
        return self.client.client.request(
            "site",
            "set_site_ignore_https_mode",
            {"action": action, "siteName": siteName, "status": status},
        )

    def SiteStart(
        self,
        *,
        action: Any = None,
        id: Any = None,
        name: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """SiteStart。启动（启用）已停止的网站。 路由：POST /site action：SiteStart

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/SiteStart"""
        return self.client.client.request(
            "site",
            "SiteStart",
            {"action": action, "id": id, "name": name, "status": status, "msg": msg},
        )

    def export_sites_to_csv(
        self,
        *,
        action: Any = None,
        sites_id: Any = None,
        csv_file_name: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """export_sites_to_csv。将指定网站的信息导出为 CSV 文件。 路由：POST /site action：export_sites_to_csv

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/export_sites_to_csv"""
        return self.client.client.request(
            "site",
            "export_sites_to_csv",
            {
                "action": action,
                "sites_id": sites_id,
                "csv_file_name": csv_file_name,
                "status": status,
                "msg": msg,
            },
        )

    def set_restart_task(self, *, action: Any = None, status: Any = None) -> Any:
        """set_restart_task。设置 Apache 或 Nginx 守护进程任务，在 Web 服务异常停止时自动重启。 路由：POST /site action：set_restart_task

        返回：status。
        官方参考：https://docs.bt.cn/api/site/set_restart_task"""
        return self.client.client.request(
            "site", "set_restart_task", {"action": action, "status": status}
        )

    def CreateProxy(
        self,
        *,
        action: Any = None,
        sitename: Any = None,
        proxyname: Any = None,
        proxydir: Any = None,
        proxysite: Any = None,
        type: Any = None,
        cache: Any = None,
        cachetime: Any = None,
        todomain: Any = None,
        subfilter: Any = None,
        advanced: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """CreateProxy。为指定网站创建反向代理，将指定路径的请求转发到后端服务。 路由：POST /site action：CreateProxy

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/site/CreateProxy"""
        return self.client.client.request(
            "site",
            "CreateProxy",
            {
                "action": action,
                "sitename": sitename,
                "proxyname": proxyname,
                "proxydir": proxydir,
                "proxysite": proxysite,
                "type": type,
                "cache": cache,
                "cachetime": cachetime,
                "todomain": todomain,
                "subfilter": subfilter,
                "advanced": advanced,
                "status": status,
                "msg": msg,
            },
        )

    def GetProxyList(self, *, action: Any = None, sitename: Any = None) -> Any:
        """GetProxyList。获取指定网站已配置的所有反向代理规则。 路由：POST /site action：GetProxyList

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/GetProxyList"""
        return self.client.client.request(
            "site", "GetProxyList", {"action": action, "sitename": sitename}
        )

    def ModifyProxy(self, *, status: Any = None) -> Any:
        """ModifyProxy。修改指定网站已有反向代理的目标 URL、缓存等配置。需先用 CreateProxy 创建代理。 路由：POST /site action：ModifyProxy

        返回：status。
        官方参考：https://docs.bt.cn/api/site/ModifyProxy"""
        return self.client.client.request("site", "ModifyProxy", {"status": status})

    def CreateRedirect(
        self,
        *,
        action: Any = None,
        sitename: Any = None,
        redirectname: Any = None,
        tourl: Any = None,
        redirectdomain: Any = None,
        redirectpath: Any = None,
        redirecttype: Any = None,
        type: Any = None,
        domainorpath: Any = None,
        holdpath: Any = None,
        status: Any = None
    ) -> Any:
        """CreateRedirect。为指定网站创建重定向规则，支持域名重定向和路径重定向。 路由：POST /site action：CreateRedirect

        返回：status。
        官方参考：https://docs.bt.cn/api/site/CreateRedirect"""
        return self.client.client.request(
            "site",
            "CreateRedirect",
            {
                "action": action,
                "sitename": sitename,
                "redirectname": redirectname,
                "tourl": tourl,
                "redirectdomain": redirectdomain,
                "redirectpath": redirectpath,
                "redirecttype": redirecttype,
                "type": type,
                "domainorpath": domainorpath,
                "holdpath": holdpath,
                "status": status,
            },
        )

    def GetRedirectList(self, *, action: Any = None, sitename: Any = None) -> Any:
        """GetRedirectList。获取指定网站已配置的所有重定向规则。 路由：POST /site action：GetRedirectList

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/site/GetRedirectList"""
        return self.client.client.request(
            "site", "GetRedirectList", {"action": action, "sitename": sitename}
        )

    def ModifyRedirect(self, *, status: Any = None) -> Any:
        """ModifyRedirect。修改指定网站已有重定向规则的目标 URL、域名等配置。 参数与 CreateRedirect 相同，以 sitename + redirectname 定位要修改的规则。 路由：POST /site action：ModifyRedirect

        返回：status。
        官方参考：https://docs.bt.cn/api/site/ModifyRedirect"""
        return self.client.client.request("site", "ModifyRedirect", {"status": status})

    def DeleteRedirect(
        self,
        *,
        action: Any = None,
        sitename: Any = None,
        redirectname: Any = None,
        status: Any = None
    ) -> Any:
        """DeleteRedirect。删除指定网站的某条重定向规则。 路由：POST /site action：DeleteRedirect

        返回：status。
        官方参考：https://docs.bt.cn/api/site/DeleteRedirect"""
        return self.client.client.request(
            "site",
            "DeleteRedirect",
            {
                "action": action,
                "sitename": sitename,
                "redirectname": redirectname,
                "status": status,
            },
        )


class DatabaseAPI:
    def __init__(self, client):
        self.client = client.module("database")

    def AddDatabase(
        self,
        *,
        action: Any = None,
        sid: Any = None,
        name: Any = None,
        db_user: Any = None,
        password: Any = None,
        address: Any = None,
        codeing: Any = None,
        ps: Any = None,
        pid: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """AddDatabase。在指定 MySQL 服务器上创建新数据库，同时创建对应的数据库用户并授予全部权限。 路由：POST /database action：AddDatabase

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/AddDatabase"""
        return self.client.client.request(
            "database",
            "AddDatabase",
            {
                "action": action,
                "sid": sid,
                "name": name,
                "db_user": db_user,
                "password": password,
                "address": address,
                "codeing": codeing,
                "ps": ps,
                "pid": pid,
                "status": status,
                "msg": msg,
            },
        )

    def GetDatabaseList(self, *, action: Any = None, id: Any = None) -> Any:
        """GetDatabaseList。获取指定 MySQL 服务器上的所有数据库列表。 路由：POST /database action：GetDatabaseList 返回类型：Array（二维数组）

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/database/GetDatabaseList"""
        return self.client.client.request(
            "database", "GetDatabaseList", {"action": action, "id": id}
        )

    def GetMySQLInfo(
        self, *, action: Any = None, datadir: Any = None, port: Any = None
    ) -> Any:
        """GetMySQLInfo。获取本地 MySQL / MariaDB 的数据目录和监听端口。 路由：POST /database action：GetMySQLInfo

        返回：datadir、port。
        官方参考：https://docs.bt.cn/api/database/GetMySQLInfo"""
        return self.client.client.request(
            "database",
            "GetMySQLInfo",
            {"action": action, "datadir": datadir, "port": port},
        )

    def GetMysqlUser(
        self, *, action: Any = None, sid: Any = None, user: Any = None, list: Any = None
    ) -> Any:
        """GetMysqlUser。获取指定 MySQL 服务器上所有用户及其权限详情。 路由：POST /database action：GetMysqlUser

        返回：user、list。
        官方参考：https://docs.bt.cn/api/database/GetMysqlUser"""
        return self.client.client.request(
            "database",
            "GetMysqlUser",
            {"action": action, "sid": sid, "user": user, "list": list},
        )

    def GetRunStatus(
        self,
        *,
        action: Any = None,
        Connections: Any = None,
        Uptime: Any = None,
        Slow_queries: Any = None,
        Threads_connected: Any = None
    ) -> Any:
        """GetRunStatus。获取 MySQL 服务器的运行状态变量（SHOW GLOBAL STATUS 结果）。 路由：POST /database action：GetRunStatus

        返回：Connections、Uptime、Slow_queries、Threads_connected。
        官方参考：https://docs.bt.cn/api/database/GetRunStatus"""
        return self.client.client.request(
            "database",
            "GetRunStatus",
            {
                "action": action,
                "Connections": Connections,
                "Uptime": Uptime,
                "Slow_queries": Slow_queries,
                "Threads_connected": Threads_connected,
            },
        )

    def ClearMySQLBinlog(
        self,
        *,
        action: Any = None,
        days: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """ClearMySQLBinlog。清理指定天数前的 MySQL 二进制日志文件。 路由：POST /database action：ClearMySQLBinlog

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/ClearMySQLBinlog"""
        return self.client.client.request(
            "database",
            "ClearMySQLBinlog",
            {"action": action, "days": days, "status": status, "msg": msg},
        )

    def DeleteDatabase(
        self,
        *,
        action: Any = None,
        id: Any = None,
        sid: Any = None,
        name: Any = None,
        db_user: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """DeleteDatabase。删除指定数据库，同时删除关联用户及权限。 路由：POST /database action：DeleteDatabase

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/DeleteDatabase"""
        return self.client.client.request(
            "database",
            "DeleteDatabase",
            {
                "action": action,
                "id": id,
                "sid": sid,
                "name": name,
                "db_user": db_user,
                "status": status,
                "msg": msg,
            },
        )

    def GetTimeOut(
        self,
        *,
        action: Any = None,
        default_password_lifetime: Any = None,
        expire_logs_days: Any = None,
        interactive_timeout: Any = None,
        wait_timeout: Any = None
    ) -> Any:
        """GetTimeOut。获取 MySQL 的超时和过期相关配置参数。 路由：POST /database action：GetTimeOut

        返回：default_password_lifetime、expire_logs_days、interactive_timeout、wait_timeout。
        官方参考：https://docs.bt.cn/api/database/GetTimeOut"""
        return self.client.client.request(
            "database",
            "GetTimeOut",
            {
                "action": action,
                "default_password_lifetime": default_password_lifetime,
                "expire_logs_days": expire_logs_days,
                "interactive_timeout": interactive_timeout,
                "wait_timeout": wait_timeout,
            },
        )

    def ToBackup(
        self,
        *,
        action: Any = None,
        id: Any = None,
        sid: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """ToBackup。备份指定数据库，生成 .sql.gz 文件存入面板备份目录。 路由：POST /database action：ToBackup

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/ToBackup"""
        return self.client.client.request(
            "database",
            "ToBackup",
            {"action": action, "id": id, "sid": sid, "status": status, "msg": msg},
        )

    def AddMysqlUser(
        self,
        *,
        action: Any = None,
        sid: Any = None,
        username: Any = None,
        password: Any = None,
        address: Any = None,
        db_user: Any = None,
        host: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """AddMysqlUser。在指定 MySQL 服务器上创建新用户。 路由：POST /database action：AddMysqlUser

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/AddMysqlUser"""
        return self.client.client.request(
            "database",
            "AddMysqlUser",
            {
                "action": action,
                "sid": sid,
                "username": username,
                "password": password,
                "address": address,
                "db_user": db_user,
                "host": host,
                "status": status,
                "msg": msg,
            },
        )

    def GetDatabasesList(
        self,
        *,
        action: Any = None,
        sid: Any = None,
        p: Any = None,
        limit: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """GetDatabasesList。获取面板 databases SQLite 表中记录的所有数据库及权限信息。 与 GetDatabaseList 的区别：本接口返回面板管理的数据库（含用户/权限），GetDatabaseList 返回 MySQL 原生 SHOW DATABASES 结果。 路由：POST /database action：GetDatabasesList

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/GetDatabasesList"""
        return self.client.client.request(
            "database",
            "GetDatabasesList",
            {
                "action": action,
                "sid": sid,
                "p": p,
                "limit": limit,
                "status": status,
                "msg": msg,
            },
        )

    def GetDbStatus(
        self,
        *,
        action: Any = None,
        query_cache_size: Any = None,
        bt_query_cache_size: Any = None,
        query_cache_type: Any = None,
        query_cache_supprot: Any = None,
        table_open_cache: Any = None,
        thread_cache_size: Any = None,
        key_buffer_size: Any = None,
        tmp_table_size: Any = None,
        max_heap_table_size: Any = None,
        innodb_buffer_pool_size: Any = None,
        innodb_log_buffer_size: Any = None,
        max_connections: Any = None,
        sort_buffer_size: Any = None,
        read_buffer_size: Any = None,
        read_rnd_buffer_size: Any = None,
        join_buffer_size: Any = None,
        thread_stack: Any = None,
        binlog_cache_size: Any = None
    ) -> Any:
        """GetDbStatus。获取 MySQL 运行时的内存相关配置参数，通过解析 /etc/my.cnf 和 SHOW VARIABLES 获得。 路由：POST /database action：GetDbStatus

        返回：query_cache_size、bt_query_cache_size、query_cache_type、query_cache_supprot、table_open_cache、thread_cache_size、key_buffer_size、tmp_table_size、max_heap_table_size、innodb_buffer_pool_size、innodb_log_buffer_size、max_connections、sort_buffer_size、read_buffer_size、read_rnd_buffer_size、join_buffer_size、thread_stack、binlog_cache_size。
        官方参考：https://docs.bt.cn/api/database/GetDbStatus"""
        return self.client.client.request(
            "database",
            "GetDbStatus",
            {
                "action": action,
                "query_cache_size": query_cache_size,
                "bt_query_cache_size": bt_query_cache_size,
                "query_cache_type": query_cache_type,
                "query_cache_supprot": query_cache_supprot,
                "table_open_cache": table_open_cache,
                "thread_cache_size": thread_cache_size,
                "key_buffer_size": key_buffer_size,
                "tmp_table_size": tmp_table_size,
                "max_heap_table_size": max_heap_table_size,
                "innodb_buffer_pool_size": innodb_buffer_pool_size,
                "innodb_log_buffer_size": innodb_log_buffer_size,
                "max_connections": max_connections,
                "sort_buffer_size": sort_buffer_size,
                "read_buffer_size": read_buffer_size,
                "read_rnd_buffer_size": read_rnd_buffer_size,
                "join_buffer_size": join_buffer_size,
                "thread_stack": thread_stack,
                "binlog_cache_size": binlog_cache_size,
            },
        )

    def GetMysqlCommands(self, *, action: Any = None) -> Any:
        """GetMysqlCommands。获取 MySQL 支持的 SQL 命令类型列表。 路由：POST /database action：GetMysqlCommands 返回类型：Array（字符串数组）

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/database/GetMysqlCommands"""
        return self.client.client.request(
            "database", "GetMysqlCommands", {"action": action}
        )

    def get_database_table(
        self,
        *,
        action: Any = None,
        sid: Any = None,
        name: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """get_database_table。获取指定数据库中所有表的列表（执行 SHOW TABLES）。 路由：POST /database action：get_database_table 返回类型：Array（二维数组）

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/get_database_table"""
        return self.client.client.request(
            "database",
            "get_database_table",
            {"action": action, "sid": sid, "name": name, "status": status, "msg": msg},
        )

    def GetInfo(
        self,
        *,
        action: Any = None,
        db_name: Any = None,
        data_size: Any = None,
        database: Any = None,
        tables: Any = None
    ) -> Any:
        """GetInfo。获取面板 databases 表中指定数据库的详细信息（大小、表列表）。 路由：POST /database action：GetInfo

        返回：data_size、database、tables。
        官方参考：https://docs.bt.cn/api/database/GetInfo"""
        return self.client.client.request(
            "database",
            "GetInfo",
            {
                "action": action,
                "db_name": db_name,
                "data_size": data_size,
                "database": database,
                "tables": tables,
            },
        )

    def GetPushUser(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """GetPushUser。获取数据库相关消息推送的目标用户列表。 路由：POST /database action：GetPushUser

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/GetPushUser"""
        return self.client.client.request(
            "database", "GetPushUser", {"action": action, "status": status, "msg": msg}
        )

    def GetCloudServer(
        self,
        *,
        action: Any = None,
        id: Any = None,
        db_host: Any = None,
        db_port: Any = None,
        db_user: Any = None,
        ps: Any = None
    ) -> Any:
        """GetCloudServer。获取所有数据库服务器列表，包括本地 MySQL 和已添加的远程服务器。 路由：POST /database action：GetCloudServer

        返回：id、db_host、db_port、db_user、ps。
        官方参考：https://docs.bt.cn/api/database/GetCloudServer"""
        return self.client.client.request(
            "database",
            "GetCloudServer",
            {
                "action": action,
                "id": id,
                "db_host": db_host,
                "db_port": db_port,
                "db_user": db_user,
                "ps": ps,
            },
        )

    def GetSlowLogs(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """GetSlowLogs。获取 MySQL 慢查询日志的完整文本内容。 路由：POST /database action：GetSlowLogs

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/GetSlowLogs"""
        return self.client.client.request(
            "database", "GetSlowLogs", {"action": action, "status": status, "msg": msg}
        )

    def BinLog(
        self,
        *,
        action: Any = None,
        status: Any = None,
        msg: Any = None,
        days: Any = None
    ) -> Any:
        """BinLog / GetMySQLBinlogs / ClearMySQLBinlog。管理 MySQL 二进制日志。 路由：POST /database

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/BinLog"""
        return self.client.client.request(
            "database",
            "BinLog",
            {"action": action, "status": status, "msg": msg, "days": days},
        )

    def get_mysql_status(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """get_mysql_status。检查本地 MySQL 是否已安装。 路由：POST /database action：get_mysql_status

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/get_mysql_status"""
        return self.client.client.request(
            "database",
            "get_mysql_status",
            {"action": action, "status": status, "msg": msg},
        )

    def GetAllBackup(
        self,
        *,
        action: Any = None,
        p: Any = None,
        limit: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """GetAllBackup。获取所有数据库的备份文件列表。 路由：POST /database action：GetAllBackup

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/GetAllBackup"""
        return self.client.client.request(
            "database",
            "GetAllBackup",
            {"action": action, "p": p, "limit": limit, "status": status, "msg": msg},
        )

    def GetBackup(
        self,
        *,
        action: Any = None,
        p: Any = None,
        limit: Any = None,
        status: Any = None,
        data: Any = None,
        page: Any = None
    ) -> Any:
        """GetBackup / GetAllBackup。获取数据库备份文件列表。 路由：POST /database action：GetBackup 或 GetAllBackup

        返回：status、data、page。
        官方参考：https://docs.bt.cn/api/database/GetBackup"""
        return self.client.client.request(
            "database",
            "GetBackup",
            {
                "action": action,
                "p": p,
                "limit": limit,
                "status": status,
                "data": data,
                "page": page,
            },
        )

    def SetTimeOut(
        self,
        *,
        action: Any = None,
        interactive_timeout: Any = None,
        wait_timeout: Any = None,
        expire_logs_days: Any = None,
        default_password_lifetime: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """SetTimeOut。设置 MySQL 的超时和连接相关配置参数。 路由：POST /database action：SetTimeOut

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/SetTimeOut"""
        return self.client.client.request(
            "database",
            "SetTimeOut",
            {
                "action": action,
                "interactive_timeout": interactive_timeout,
                "wait_timeout": wait_timeout,
                "expire_logs_days": expire_logs_days,
                "default_password_lifetime": default_password_lifetime,
                "status": status,
                "msg": msg,
            },
        )

    def view_database_types(
        self,
        *,
        action: Any = None,
        db_type: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """view_database_types。获取数据库类型分类列表（本地服务器 + 自定义分类）。 路由：POST /database action：view_database_types

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/database/view_database_types"""
        return self.client.client.request(
            "database",
            "view_database_types",
            {"action": action, "db_type": db_type, "status": status, "msg": msg},
        )

    def DelMysqlUser(
        self,
        *,
        action: Any = None,
        sid: Any = None,
        username: Any = None,
        host: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """DelMysqlUser。删除 MySQL 服务器上的指定用户。 路由：POST /database action：DelMysqlUser

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/DelMysqlUser"""
        return self.client.client.request(
            "database",
            "DelMysqlUser",
            {
                "action": action,
                "sid": sid,
                "username": username,
                "host": host,
                "status": status,
                "msg": msg,
            },
        )

    def set_restart_task(self, *, action: Any = None) -> Any:
        """set_restart_task / get_restart_task。设置或获取 MySQL 守护进程的自动重启任务配置。 路由：POST /database

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/database/set_restart_task"""
        return self.client.client.request(
            "database", "set_restart_task", {"action": action}
        )

    def GetValidatePasswordConfig(
        self, *, action: Any = None, status: Any = None
    ) -> Any:
        """GetValidatePasswordConfig / GetLoginFailed。获取 MySQL 的安全相关配置。 路由：POST /database

        返回：status。
        官方参考：https://docs.bt.cn/api/database/GetValidatePasswordConfig"""
        return self.client.client.request(
            "database",
            "GetValidatePasswordConfig",
            {"action": action, "status": status},
        )

    def GetImportLog(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """GetImportLog / GetImportStatus。获取数据库导入操作的日志和状态。 路由：POST /database

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/GetImportLog"""
        return self.client.client.request(
            "database", "GetImportLog", {"action": action, "status": status, "msg": msg}
        )

    def GeUserHostList(self, *, action: Any = None, id: Any = None) -> Any:
        """GeUserHostList。查询指定 MySQL 服务器上所有用户及其允许登录的主机（Host），返回 user@host 格式列表。 路由：POST /database action：GeUserHostList

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/database/GeUserHostList"""
        return self.client.client.request(
            "database", "GeUserHostList", {"action": action, "id": id}
        )

    def GetErrorLog(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """GetErrorLog。获取 MySQL 数据库的错误日志文件路径。返回 MySQL 数据目录下 .err 结尾的错误日志文件。 路由：POST /database action：GetErrorLog

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/GetErrorLog"""
        return self.client.client.request(
            "database", "GetErrorLog", {"action": action, "status": status, "msg": msg}
        )

    def GetImportStatus(self, *, action: Any = None, db_name: Any = None) -> Any:
        """GetImportStatus。查询当前正在进行的 SQL 文件导入操作的进度和状态。 路由：POST /database action：GetImportStatus

        返回：db_name。
        官方参考：https://docs.bt.cn/api/database/GetImportStatus"""
        return self.client.client.request(
            "database", "GetImportStatus", {"action": action, "db_name": db_name}
        )

    def GetLoginFailed(
        self,
        *,
        action: Any = None,
        status: Any = None,
        connection_control_failed_connections_threshold: Any = None,
        connection_control_min_connection_delay: Any = None,
        connection_control_max_connection_delay: Any = None
    ) -> Any:
        """GetLoginFailed。查询 MySQL 的 CONNECTION_CONTROL 插件状态及登录失败跟踪配置。 路由：POST /database action：GetLoginFailed

        返回：status、connection_control_failed_connections_threshold、connection_control_min_connection_delay、connection_control_max_connection_delay。
        官方参考：https://docs.bt.cn/api/database/GetLoginFailed"""
        return self.client.client.request(
            "database",
            "GetLoginFailed",
            {
                "action": action,
                "status": status,
                "connection_control_failed_connections_threshold": connection_control_failed_connections_threshold,
                "connection_control_min_connection_delay": connection_control_min_connection_delay,
                "connection_control_max_connection_delay": connection_control_max_connection_delay,
            },
        )

    def find_databases_by_name_and_type(
        self,
        *,
        action: Any = None,
        db_type: Any = None,
        name: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """find_databases_by_name_and_type。根据数据库类型（如 mysql）和名称搜索数据库列表。 路由：POST /database action：find_databases_by_name_and_type

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/find_databases_by_name_and_type"""
        return self.client.client.request(
            "database",
            "find_databases_by_name_and_type",
            {
                "action": action,
                "db_type": db_type,
                "name": name,
                "status": status,
                "msg": msg,
            },
        )

    def get_restart_task(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """get_restart_task。查询 MySQL 守护进程定时任务的配置状态，该任务在 MySQL 异常停止时自动重启。 路由：POST /database action：get_restart_task

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/database/get_restart_task"""
        return self.client.client.request(
            "database",
            "get_restart_task",
            {"action": action, "status": status, "msg": msg},
        )


class FilesAPI:
    def __init__(self, client):
        self.client = client.module("files")

    def GetDir(
        self,
        *,
        action: Any = None,
        path: Any = None,
        p: Any = None,
        search: Any = None,
        sort: Any = None,
        PATH: Any = None,
        DIR: Any = None,
        FILES: Any = None,
        PAGE: Any = None,
        STORE: Any = None,
        FILE_RECYCLE: Any = None
    ) -> Any:
        """GetDir。获取指定路径下的目录和文件列表，支持分页、排序、搜索。返回每项的详细信息（大小、权限、修改时间等）。 路由：POST /files action：GetDir

        返回：PATH、DIR、FILES、PAGE、STORE、FILE_RECYCLE。
        官方参考：https://docs.bt.cn/api/files/GetDir"""
        return self.client.client.request(
            "files",
            "GetDir",
            {
                "action": action,
                "path": path,
                "p": p,
                "search": search,
                "sort": sort,
                "PATH": PATH,
                "DIR": DIR,
                "FILES": FILES,
                "PAGE": PAGE,
                "STORE": STORE,
                "FILE_RECYCLE": FILE_RECYCLE,
            },
        )

    def CreateFile(
        self,
        *,
        action: Any = None,
        path: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """CreateFile / CreateDir / DeleteFile / DeleteDir。文件和目录的基本 CRUD 操作。 路由：POST /files

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/CreateFile"""
        return self.client.client.request(
            "files",
            "CreateFile",
            {"action": action, "path": path, "status": status, "msg": msg},
        )

    def CopyFile(
        self,
        *,
        action: Any = None,
        sfile: Any = None,
        dfile: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """CopyFile / MvFile。复制或移动文件/目录。 路由：POST /files

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/CopyFile"""
        return self.client.client.request(
            "files",
            "CopyFile",
            {
                "action": action,
                "sfile": sfile,
                "dfile": dfile,
                "status": status,
                "msg": msg,
            },
        )

    def DeleteDir(
        self,
        *,
        action: Any = None,
        path: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """DeleteDir。将指定文件或目录移入面板回收站，不直接永久删除。 路由：POST /files action：DeleteDir

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/DeleteDir"""
        return self.client.client.request(
            "files",
            "DeleteDir",
            {"action": action, "path": path, "status": status, "msg": msg},
        )

    def GetFileBody(
        self,
        *,
        action: Any = None,
        path: Any = None,
        status: Any = None,
        data: Any = None,
        encoding: Any = None,
        size: Any = None,
        only_read: Any = None
    ) -> Any:
        """GetFileBody / SaveFileBody。读取或保存文件内容，用于面板在线编辑器。 路由：POST /files

        返回：status、data、encoding、size、only_read。
        官方参考：https://docs.bt.cn/api/files/GetFileBody"""
        return self.client.client.request(
            "files",
            "GetFileBody",
            {
                "action": action,
                "path": path,
                "status": status,
                "data": data,
                "encoding": encoding,
                "size": size,
                "only_read": only_read,
            },
        )

    def GetFileAccess(
        self,
        *,
        action: Any = None,
        filename: Any = None,
        chmod: Any = None,
        chown: Any = None,
        users: Any = None
    ) -> Any:
        """GetFileAccess。获取文件的权限（chmod）、所有者（chown）及系统用户列表。 路由：POST /files action：GetFileAccess

        返回：chmod、chown、users。
        官方参考：https://docs.bt.cn/api/files/GetFileAccess"""
        return self.client.client.request(
            "files",
            "GetFileAccess",
            {
                "action": action,
                "filename": filename,
                "chmod": chmod,
                "chown": chown,
                "users": users,
            },
        )

    def UploadFile(
        self,
        *,
        action: Any = None,
        path: Any = None,
        zunfile: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """UploadFile。上传文件到指定目录。与面板其他接口不同，本接口使用 multipart/form-data 格式。 路由：POST /files action：UploadFile Content-Type：multipart/form-data（非 form-urlencoded）

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/UploadFile"""
        return self.client.client.request(
            "files",
            "UploadFile",
            {
                "action": action,
                "path": path,
                "zunfile": zunfile,
                "status": status,
                "msg": msg,
            },
        )

    def GetDirNew(
        self,
        *,
        action: Any = None,
        path: Any = None,
        search: Any = None,
        all: Any = None,
        p: Any = None,
        dir: Any = None,
        page: Any = None,
        store: Any = None,
        file_recycle: Any = None
    ) -> Any:
        """GetDirNew。浏览服务器文件系统，查看指定目录下的文件和子目录列表，支持分页和搜索。 路由：POST /files action：GetDirNew

        返回：path、dir、page、store、file_recycle。
        官方参考：https://docs.bt.cn/api/files/GetDirNew"""
        return self.client.client.request(
            "files",
            "GetDirNew",
            {
                "action": action,
                "path": path,
                "search": search,
                "all": all,
                "p": p,
                "dir": dir,
                "page": page,
                "store": store,
                "file_recycle": file_recycle,
            },
        )

    def get_path_size(
        self, *, action: Any = None, path: Any = None, size: Any = None
    ) -> Any:
        """get_path_size。获取指定路径的磁盘占用大小。 路由：POST /files action：get_path_size

        返回：path、size。
        官方参考：https://docs.bt.cn/api/files/get_path_size"""
        return self.client.client.request(
            "files", "get_path_size", {"action": action, "path": path, "size": size}
        )

    def install_rar(self, *, action: Any = None) -> Any:
        """install_rar。检查并安装 RAR 格式支持工具（rar/unrar）。若已安装则直接返回 True，否则自动安装。 路由：POST /files action：install_rar

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/files/install_rar"""
        return self.client.client.request("files", "install_rar", {"action": action})

    def CheckExistsFiles(
        self, *, action: Any = None, dfile: Any = None, filename: Any = None
    ) -> Any:
        """CheckExistsFiles。检查源文件是否与目标路径下已有文件重名，用于上传/复制前确认。 路由：POST /files action：CheckExistsFiles

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/files/CheckExistsFiles"""
        return self.client.client.request(
            "files",
            "CheckExistsFiles",
            {"action": action, "dfile": dfile, "filename": filename},
        )

    def test_path(
        self,
        *,
        action: Any = None,
        path: Any = None,
        is_dir: Any = None,
        exists: Any = None
    ) -> Any:
        """test_path。检测指定路径是否存在，返回路径、类型（目录/文件）和存在状态。 路由：POST /files action：test_path

        返回：path、is_dir、exists。
        官方参考：https://docs.bt.cn/api/files/test_path"""
        return self.client.client.request(
            "files",
            "test_path",
            {"action": action, "path": path, "is_dir": is_dir, "exists": exists},
        )

    def get_composer_version(self, *, action: Any = None) -> Any:
        """get_composer_version。获取当前服务器已安装的 Composer 版本号。 路由：POST /files action：get_composer_version

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/files/get_composer_version"""
        return self.client.client.request(
            "files", "get_composer_version", {"action": action}
        )

    def remove_download_url(
        self, *, action: Any = None, id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """remove_download_url。删除指定 ID 的分享下载链接。 路由：POST /files action：remove_download_url

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/remove_download_url"""
        return self.client.client.request(
            "files",
            "remove_download_url",
            {"action": action, "id": id, "status": status, "msg": msg},
        )

    def get_videos(self, *, action: Any = None, path: Any = None) -> Any:
        """get_videos。列出指定路径下的视频文件。 路由：POST /files action：get_videos

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/files/get_videos"""
        return self.client.client.request(
            "files", "get_videos", {"action": action, "path": path}
        )

    def get_files_store(self, *, action: Any = None) -> Any:
        """get_files_store。获取用户收藏/标记的目录列表。 路由：POST /files action：get_files_store

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/files/get_files_store"""
        return self.client.client.request(
            "files", "get_files_store", {"action": action}
        )

    def Close_Recycle_bin(self, *, action: Any = None, status: Any = None) -> Any:
        """Close_Recycle_bin。清空所有回收站目录，永久删除已放入回收站的文件。 路由：POST /files action：Close_Recycle_bin

        返回：status。
        官方参考：https://docs.bt.cn/api/files/Close_Recycle_bin"""
        return self.client.client.request(
            "files", "Close_Recycle_bin", {"action": action, "status": status}
        )

    def Get_Recycle_bin(
        self,
        *,
        action: Any = None,
        p: Any = None,
        list: Any = None,
        status: Any = None,
        status_db: Any = None
    ) -> Any:
        """Get_Recycle_bin。查看面板回收站中的文件和目录列表，支持分页。 路由：POST /files action：Get_Recycle_bin

        返回：list、status、status_db。
        官方参考：https://docs.bt.cn/api/files/Get_Recycle_bin"""
        return self.client.client.request(
            "files",
            "Get_Recycle_bin",
            {
                "action": action,
                "p": p,
                "list": list,
                "status": status,
                "status_db": status_db,
            },
        )

    def get_bt_sync_status(
        self, *, action: Any = None, have_sync: Any = None, data: Any = None
    ) -> Any:
        """get_bt_sync_status。检查服务器上文件同步工具（rsync/lsyncd）的安装和配置状态。 路由：POST /files action：get_bt_sync_status

        返回：have_sync、data。
        官方参考：https://docs.bt.cn/api/files/get_bt_sync_status"""
        return self.client.client.request(
            "files",
            "get_bt_sync_status",
            {"action": action, "have_sync": have_sync, "data": data},
        )

    def mutil_unzip(
        self,
        *,
        action: Any = None,
        sfile_list: Any = None,
        dfile: Any = None,
        coding: Any = None,
        type1: Any = None,
        status: Any = None,
        msg: Any = None,
        success: Any = None,
        fail: Any = None
    ) -> Any:
        """mutil_unzip。批量解压多个压缩文件到指定目录，支持 zip/tar.gz 等格式。 路由：POST /files action：mutil_unzip

        返回：status、msg、success、fail。
        官方参考：https://docs.bt.cn/api/files/mutil_unzip"""
        return self.client.client.request(
            "files",
            "mutil_unzip",
            {
                "action": action,
                "sfile_list": sfile_list,
                "dfile": dfile,
                "coding": coding,
                "type1": type1,
                "status": status,
                "msg": msg,
                "success": success,
                "fail": fail,
            },
        )

    def RemoveTask(
        self, *, action: Any = None, id: Any = None, status: Any = None
    ) -> Any:
        """RemoveTask。删除指定 ID 的后台任务。若任务正在运行（状态 -1）则同时终止相关进程。 路由：POST /files action：RemoveTask

        返回：status。
        官方参考：https://docs.bt.cn/api/files/RemoveTask"""
        return self.client.client.request(
            "files", "RemoveTask", {"action": action, "id": id, "status": status}
        )

    def ActionTask(self, *, action: Any = None, status: Any = None) -> Any:
        """ActionTask。激活后台任务队列，使积压的文件操作任务开始执行。 路由：POST /files action：ActionTask

        返回：status。
        官方参考：https://docs.bt.cn/api/files/ActionTask"""
        return self.client.client.request(
            "files", "ActionTask", {"action": action, "status": status}
        )

    def Recycle_bin(
        self, *, action: Any = None, db: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """Recycle_bin。切换文件回收站功能的开启/关闭状态。若回收站关闭，删除的文件将被直接永久删除。 路由：POST /files action：Recycle_bin

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/Recycle_bin"""
        return self.client.client.request(
            "files",
            "Recycle_bin",
            {"action": action, "db": db, "status": status, "msg": msg},
        )

    def file_webshell_check(
        self,
        *,
        action: Any = None,
        filename: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """file_webshell_check。对指定文件进行 Webshell（木马）检测。 路由：POST /files action：file_webshell_check

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/file_webshell_check"""
        return self.client.client.request(
            "files",
            "file_webshell_check",
            {"action": action, "filename": filename, "status": status, "msg": msg},
        )

    def send_baota(
        self,
        *,
        action: Any = None,
        filename: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """send_baota。将误报的 Webshell 文件内容提交到宝塔官方服务器，用于改善木马检测准确性。 需要面板已绑定宝塔账号。 路由：POST /files action：send_baota

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/send_baota"""
        return self.client.client.request(
            "files",
            "send_baota",
            {"action": action, "filename": filename, "status": status, "msg": msg},
        )

    def GetFileHistory(
        self,
        *,
        action: Any = None,
        p: Any = None,
        limit: Any = None,
        content: Any = None,
        page: Any = None,
        data: Any = None
    ) -> Any:
        """GetFileHistory。查询面板文件管理的操作历史记录，支持分页和关键词搜索。 路由：POST /files action：GetFileHistory

        返回：page、data。
        官方参考：https://docs.bt.cn/api/files/GetFileHistory"""
        return self.client.client.request(
            "files",
            "GetFileHistory",
            {
                "action": action,
                "p": p,
                "limit": limit,
                "content": content,
                "page": page,
                "data": data,
            },
        )

    def file_history_list(self, *, action: Any = None) -> Any:
        """file_history_list。列出所有有编辑历史记录的文件及其历史版本信息。 路由：POST /files action：file_history_list

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/files/file_history_list"""
        return self.client.client.request(
            "files", "file_history_list", {"action": action}
        )

    def list_backups(self, *, action: Any = None) -> Any:
        """list_backups。列出已配置的云存储备份方案，包括本地和各类云存储。 路由：POST /files action：list_backups

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/files/list_backups"""
        return self.client.client.request("files", "list_backups", {"action": action})

    def upload_files_exists(self, *, action: Any = None, files: Any = None) -> Any:
        """upload_files_exists。上传文件前批量检查目标路径下是否已有同名文件，返回已存在的文件列表。 路由：POST /files action：upload_files_exists

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/files/upload_files_exists"""
        return self.client.client.request(
            "files", "upload_files_exists", {"action": action, "files": files}
        )

    def update_composer(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """update_composer。将服务器上已安装的 Composer 更新到最新版本。 路由：POST /files action：update_composer

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/update_composer"""
        return self.client.client.request(
            "files", "update_composer", {"action": action, "status": status, "msg": msg}
        )

    def dir_webshell_check(
        self,
        *,
        action: Any = None,
        path: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """dir_webshell_check。对指定目录发起 Webshell 木马扫描任务，结果写入面板安全日志。 路由：POST /files action：dir_webshell_check

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/dir_webshell_check"""
        return self.client.client.request(
            "files",
            "dir_webshell_check",
            {"action": action, "path": path, "status": status, "msg": msg},
        )

    def Re_Recycle_bin(
        self,
        *,
        action: Any = None,
        path: Any = None,
        rpath: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """Re_Recycle_bin。将回收站中的文件或目录恢复到其原始位置。 先通过 Get_Recycle_bin 获取回收站列表，取目标项的 rname 字段作为 path 参数传入。 路由：POST /files action：Re_Recycle_bin

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/Re_Recycle_bin"""
        return self.client.client.request(
            "files",
            "Re_Recycle_bin",
            {
                "action": action,
                "path": path,
                "rpath": rpath,
                "status": status,
                "msg": msg,
            },
        )

    def CreateLink(
        self,
        *,
        action: Any = None,
        sfile: Any = None,
        dfile: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """CreateLink。为文件或目录创建软链接（符号链接 symlink）。 路由：POST /files action：CreateLink

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/files/CreateLink"""
        return self.client.client.request(
            "files",
            "CreateLink",
            {
                "action": action,
                "sfile": sfile,
                "dfile": dfile,
                "status": status,
                "msg": msg,
            },
        )

    def SaveFileBody(
        self,
        *,
        action: Any = None,
        path: Any = None,
        data: Any = None,
        encoding: Any = None,
        status: Any = None,
        msg: Any = None,
        historys: Any = None,
        st_mtime: Any = None
    ) -> Any:
        """SaveFileBody。保存文本内容到指定文件，用于在线编辑代码或配置文件。 路由：POST /files action：SaveFileBody

        返回：status、msg、historys、st_mtime。
        官方参考：https://docs.bt.cn/api/files/SaveFileBody"""
        return self.client.client.request(
            "files",
            "SaveFileBody",
            {
                "action": action,
                "path": path,
                "data": data,
                "encoding": encoding,
                "status": status,
                "msg": msg,
                "historys": historys,
                "st_mtime": st_mtime,
            },
        )


class SslAPI:
    def __init__(self, client):
        self.client = client.module("ssl")

    def get_dns_data(
        self,
        *,
        data: Any = None,
        add_data: Any = None,
        id: Any = None,
        DNSPodDns: Any = None,
        AliyunDns: Any = None,
        TencentCloudDns: Any = None,
        HuaweiCloudDns: Any = None,
        CloudFlareDns: Any = None,
        WestDns: Any = None,
        BtDns: Any = None,
        AwsDns: Any = None,
        VolcengineCloudDns: Any = None
    ) -> Any:
        """get_dns_data。获取所有已配置的 DNS API 密钥，以及当前面板支持的 DNS 提供商列表。 路由：POST /ssl/dnsapi/get_dns_data action：URL 路径 /ssl/dnsapi/get_dns_data

        返回：data、add_data。
        官方参考：https://docs.bt.cn/api/ssl/get_dns_data"""
        return self.client.client.request(
            "ssl",
            "get_dns_data",
            {
                "data": data,
                "add_data": add_data,
                "id": id,
                "DNSPodDns": DNSPodDns,
                "AliyunDns": AliyunDns,
                "TencentCloudDns": TencentCloudDns,
                "HuaweiCloudDns": HuaweiCloudDns,
                "CloudFlareDns": CloudFlareDns,
                "WestDns": WestDns,
                "BtDns": BtDns,
                "AwsDns": AwsDns,
                "VolcengineCloudDns": VolcengineCloudDns,
            },
        )

    def add_dns_data(
        self,
        *,
        dns_name: Any = None,
        ps: Any = None,
        pdata: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """add_dns_data。添加一个 DNS 提供商的 API 密钥配置，用于 Let's Encrypt 等证书的 DNS 验证方式自动申请和续签。 路由：POST /ssl/dnsapi/add_dns_data action：URL 路径 /ssl/dnsapi/add_dns_data

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ssl/add_dns_data"""
        return self.client.client.request(
            "ssl",
            "add_dns_data",
            {
                "dns_name": dns_name,
                "ps": ps,
                "pdata": pdata,
                "status": status,
                "msg": msg,
            },
        )

    def upd_dns_data(
        self,
        *,
        dns_id: Any = None,
        ps: Any = None,
        pdata: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """upd_dns_data。更新已有的 DNS API 密钥配置，可修改备注名称和密钥参数。 路由：POST /ssl/dnsapi/upd_dns_data action：URL 路径 /ssl/dnsapi/upd_dns_data

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ssl/upd_dns_data"""
        return self.client.client.request(
            "ssl",
            "upd_dns_data",
            {"dns_id": dns_id, "ps": ps, "pdata": pdata, "status": status, "msg": msg},
        )

    def del_dns_data(
        self, *, dns_id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """del_dns_data。删除指定 ID 的 DNS API 密钥配置。 路由：POST /ssl/dnsapi/del_dns_data action：URL 路径 /ssl/dnsapi/del_dns_data

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ssl/del_dns_data"""
        return self.client.client.request(
            "ssl", "del_dns_data", {"dns_id": dns_id, "status": status, "msg": msg}
        )

    def get_order_list(self) -> Any:
        """get_order_list。获取当前面板账号下所有商用 SSL 证书的订单列表。 前置条件：面板已绑定宝塔账号。 路由：POST /ssl action：get_order_list

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/ssl/get_order_list"""
        return self.client.client.request("ssl", "get_order_list", {})

    def get_order_find(
        self,
        *,
        action: Any = None,
        oid: Any = None,
        pid: Any = None,
        status: Any = None,
        domainName: Any = None,
        certificate: Any = None,
        endDate: Any = None
    ) -> Any:
        """get_order_find。获取指定订单的完整信息，包括签发的证书内容。 路由：POST /ssl action：get_order_find

        返回：oid、pid、status、domainName、certificate、endDate。
        官方参考：https://docs.bt.cn/api/ssl/get_order_find"""
        return self.client.client.request(
            "ssl",
            "get_order_find",
            {
                "action": action,
                "oid": oid,
                "pid": pid,
                "status": status,
                "domainName": domainName,
                "certificate": certificate,
                "endDate": endDate,
            },
        )

    def get_product_list(self, *, data: Any = None) -> Any:
        """get_product_list。获取当前可购买的商用 SSL 证书产品，包含价格和折扣信息。 路由：POST /ssl action：get_product_list

        返回：data。
        官方参考：https://docs.bt.cn/api/ssl/get_product_list"""
        return self.client.client.request("ssl", "get_product_list", {"data": data})

    def GetCertList(self) -> Any:
        """GetCertList。获取面板所有网站已部署的 SSL 证书概览，包括自签名、Let's Encrypt 和商用证书。 路由：POST /ssl action：GetCertList

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/ssl/GetCertList"""
        return self.client.client.request("ssl", "GetCertList", {})

    def get_cert_list(self) -> Any:
        """get_cert_list。获取面板证书夹中已保存的 SSL 证书列表，包含签发者、到期时间等详细信息。 路由：POST /ssl action：get_cert_list

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/ssl/get_cert_list"""
        return self.client.client.request("ssl", "get_cert_list", {})

    def get_cert_info(self, *, action: Any = None, ssl_hash: Any = None) -> Any:
        """get_cert_info。获取证书夹中指定证书的完整信息。 路由：POST /ssl action：get_cert_info

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/ssl/get_cert_info"""
        return self.client.client.request(
            "ssl", "get_cert_info", {"action": action, "ssl_hash": ssl_hash}
        )

    def GetSiteDomain(self, *, all: Any = None, site: Any = None) -> Any:
        """GetSiteDomain。获取面板中所有可用于申请 SSL 证书的域名列表。 路由：POST /ssl action：GetSiteDomain

        返回：all、site。
        官方参考：https://docs.bt.cn/api/ssl/GetSiteDomain"""
        return self.client.client.request(
            "ssl", "GetSiteDomain", {"all": all, "site": site}
        )

    def GetSSLProduct(self, *, msg: Any = None, data: Any = None) -> Any:
        """GetSSLProduct。获取所有可购买的 SSL 证书产品的详细信息和价格。 路由：POST /ssl action：GetSSLProduct

        返回：msg、data。
        官方参考：https://docs.bt.cn/api/ssl/GetSSLProduct"""
        return self.client.client.request(
            "ssl", "GetSSLProduct", {"msg": msg, "data": data}
        )

    def GetUserInfo(self, *, status: Any = None) -> Any:
        """GetUserInfo。获取当前面板绑定的宝塔账号用户名。 前置条件：面板已绑定宝塔账号。 路由：POST /ssl action：GetUserInfo

        返回：status。
        官方参考：https://docs.bt.cn/api/ssl/GetUserInfo"""
        return self.client.client.request("ssl", "GetUserInfo", {"status": status})

    def set_ssl_ps(self, *, action: Any = None, id: Any = None, ps: Any = None) -> Any:
        """set_ssl_ps。修改证书夹中指定证书的备注。 路由：POST /ssl action：set_ssl_ps

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/ssl/set_ssl_ps"""
        return self.client.client.request(
            "ssl", "set_ssl_ps", {"action": action, "id": id, "ps": ps}
        )

    def get_ssl_ps(self, *, action: Any = None, id: Any = None) -> Any:
        """get_ssl_ps。获取证书夹中指定证书的备注。 路由：POST /ssl action：get_ssl_ps

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/ssl/get_ssl_ps"""
        return self.client.client.request(
            "ssl", "get_ssl_ps", {"action": action, "id": id}
        )

    def SetCertToSite(
        self,
        *,
        action: Any = None,
        ssl_hash: Any = None,
        siteName: Any = None,
        status: Any = None,
        msg: Any = None,
        csr: Any = None
    ) -> Any:
        """SetCertToSite (SSL)。将证书夹中已保存的 SSL 证书部署到指定网站，开启 HTTPS。 路由：POST /ssl action：SetCertToSite

        返回：status、msg、csr。
        官方参考：https://docs.bt.cn/api/ssl/SetCertToSite"""
        return self.client.client.request(
            "ssl",
            "SetCertToSite",
            {
                "action": action,
                "ssl_hash": ssl_hash,
                "siteName": siteName,
                "status": status,
                "msg": msg,
                "csr": csr,
            },
        )

    def set_cert(
        self,
        *,
        action: Any = None,
        siteName: Any = None,
        oid: Any = None,
        status: Any = None
    ) -> Any:
        """set_cert。从已购买的商用 SSL 证书订单中提取证书并部署到指定网站。与 SetCertToSite 不同，此方法直接通过订单 ID 获取证书。 路由：POST /ssl action：set_cert

        返回：status。
        官方参考：https://docs.bt.cn/api/ssl/set_cert"""
        return self.client.client.request(
            "ssl",
            "set_cert",
            {"action": action, "siteName": siteName, "oid": oid, "status": status},
        )


class AcmeAPI:
    def __init__(self, client):
        self.client = client.module("acme")

    def apply_cert_api(
        self,
        *,
        action: Any = None,
        id: Any = None,
        domains: Any = None,
        auth_type: Any = None,
        auth_to: Any = None,
        auto_wildcard: Any = None,
        ca: Any = None,
        status: Any = None,
        index: Any = None,
        authorizations: Any = None,
        expires: Any = None,
        create_time: Any = None
    ) -> Any:
        """apply_cert_api。创建 Let's Encrypt（或其他 ACME CA）证书申请订单。支持三种验证方式。 路由：POST /acme action：apply_cert_api

        返回：status、index、domains、authorizations、expires、create_time。
        官方参考：https://docs.bt.cn/api/acme/apply_cert_api"""
        return self.client.client.request(
            "acme",
            "apply_cert_api",
            {
                "action": action,
                "id": id,
                "domains": domains,
                "auth_type": auth_type,
                "auth_to": auth_to,
                "auto_wildcard": auto_wildcard,
                "ca": ca,
                "status": status,
                "index": index,
                "authorizations": authorizations,
                "expires": expires,
                "create_time": create_time,
            },
        )

    def apply_dns_auth(
        self,
        *,
        action: Any = None,
        index: Any = None,
        status: Any = None,
        msg: Any = None,
        cert: Any = None,
        private_key: Any = None,
        domains: Any = None,
        cert_timeout: Any = None
    ) -> Any:
        """apply_dns_auth。自动调用已配置的 DNS 提供商 API（如腾讯云 DNSPod）创建 ACME 所需的 _acme-challenge TXT 记录，完成域名验证，签发并下载证书。验证完成后自动删除临时 TXT 记录。 前置条件：已通过 /ssl/dnsapi/add_dns_data 配置 DNS API 密钥，并通过 /ssl/data/add_domain 添加域名

        返回：status、msg、cert、private_key、domains、cert_timeout。
        官方参考：https://docs.bt.cn/api/acme/apply_dns_auth"""
        return self.client.client.request(
            "acme",
            "apply_dns_auth",
            {
                "action": action,
                "index": index,
                "status": status,
                "msg": msg,
                "cert": cert,
                "private_key": private_key,
                "domains": domains,
                "cert_timeout": cert_timeout,
            },
        )

    def SetCertToSite(
        self,
        *,
        action: Any = None,
        index: Any = None,
        siteName: Any = None,
        status: Any = None,
        msg: Any = None,
        csr: Any = None
    ) -> Any:
        """SetCertToSite (ACME)。将通过 ACME（Let's Encrypt 等）签发的 SSL 证书部署到指定网站，开启 HTTPS。 路由：POST /acme action：SetCertToSite

        返回：status、msg、csr。
        官方参考：https://docs.bt.cn/api/acme/SetCertToSite"""
        return self.client.client.request(
            "acme",
            "SetCertToSite",
            {
                "action": action,
                "index": index,
                "siteName": siteName,
                "status": status,
                "msg": msg,
                "csr": csr,
            },
        )

    def get_orders(self, *, action: Any = None) -> Any:
        """get_orders。列出所有 ACME 证书申请订单，包括进行中、已完成和已过期的订单。 路由：POST /acme action：get_orders

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/acme/get_orders"""
        return self.client.client.request("acme", "get_orders", {"action": action})

    def get_order_find(
        self,
        *,
        action: Any = None,
        index: Any = None,
        domains: Any = None,
        status: Any = None,
        cert_timeout: Any = None,
        cert: Any = None
    ) -> Any:
        """get_order_find。获取指定订单的详细信息，包括证书内容。 路由：POST /acme action：get_order_find

        返回：index、domains、status、cert_timeout、cert。
        官方参考：https://docs.bt.cn/api/acme/get_order_find"""
        return self.client.client.request(
            "acme",
            "get_order_find",
            {
                "action": action,
                "index": index,
                "domains": domains,
                "status": status,
                "cert_timeout": cert_timeout,
                "cert": cert,
            },
        )

    def remove_order(
        self,
        *,
        action: Any = None,
        index: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """remove_order。删除指定索引的 ACME 证书订单记录。 路由：POST /acme action：remove_order

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/acme/remove_order"""
        return self.client.client.request(
            "acme",
            "remove_order",
            {"action": action, "index": index, "status": status, "msg": msg},
        )

    def renew_cert(
        self,
        *,
        action: Any = None,
        index: Any = None,
        status: Any = None,
        msg: Any = None,
        cert: Any = None,
        cert_timeout: Any = None
    ) -> Any:
        """renew_cert。续签已有的 ACME 证书，使用原订单的验证方式和 DNS 配置。 路由：POST /acme action：renew_cert

        返回：status、msg、cert、cert_timeout。
        官方参考：https://docs.bt.cn/api/acme/renew_cert"""
        return self.client.client.request(
            "acme",
            "renew_cert",
            {
                "action": action,
                "index": index,
                "status": status,
                "msg": msg,
                "cert": cert,
                "cert_timeout": cert_timeout,
            },
        )

    def download_cert(
        self,
        *,
        action: Any = None,
        index: Any = None,
        cert: Any = None,
        private_key: Any = None,
        fullchain: Any = None,
        cert_timeout: Any = None,
        domains: Any = None
    ) -> Any:
        """download_cert。下载指定订单的证书文件到本地保存路径。 路由：POST /acme action：download_cert

        返回：cert、private_key、fullchain、cert_timeout、domains。
        官方参考：https://docs.bt.cn/api/acme/download_cert"""
        return self.client.client.request(
            "acme",
            "download_cert",
            {
                "action": action,
                "index": index,
                "cert": cert,
                "private_key": private_key,
                "fullchain": fullchain,
                "cert_timeout": cert_timeout,
                "domains": domains,
            },
        )


class JavaAPI:
    def __init__(self, client):
        self.client = client.module("mod/java/project")

    def get_system_info(self, *, status: Any = None) -> Any:
        """get_system_info。获取服务器上已安装和可安装的 JDK、Tomcat 版本信息。 路由：GET /mod/java/project/get_system_info/stype 方法：GET

        返回：status。
        官方参考：https://docs.bt.cn/api/java/get_system_info"""
        return self.client.client.request(
            "mod/java/project", "get_system_info", {"status": status}
        )

    def install_jdk_new(
        self, *, version: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """install_jdk_new。提交 JDK 安装任务到后台队列，异步执行。通过消息盒子查看安装进度。 路由：GET /mod/java/project/install_jdk_new/stype 方法：GET

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/java/install_jdk_new"""
        return self.client.client.request(
            "mod/java/project",
            "install_jdk_new",
            {"version": version, "status": status, "msg": msg},
        )

    def install_tomcat_new(
        self, *, version: Any = None, java_path: Any = None, status: Any = None
    ) -> Any:
        """install_tomcat_new。提交 Tomcat 安装任务到后台队列，异步执行。 路由：GET /mod/java/project/install_tomcat_new/stype 方法：GET

        返回：status。
        官方参考：https://docs.bt.cn/api/java/install_tomcat_new"""
        return self.client.client.request(
            "mod/java/project",
            "install_tomcat_new",
            {"version": version, "java_path": java_path, "status": status},
        )

    def project_list(self, *, data: Any = None, page: Any = None) -> Any:
        """project_list。获取面板中所有 Java 项目（Spring Boot / Tomcat）的列表及运行状态。 路由：GET /mod/java/project/project_list/stype 方法：GET

        返回：data、page。
        官方参考：https://docs.bt.cn/api/java/project_list"""
        return self.client.client.request(
            "mod/java/project", "project_list", {"data": data, "page": page}
        )

    def process_info_for_create(
        self, *, pid: Any = None, status: Any = None, data: Any = None
    ) -> Any:
        """process_info_for_create。通过 PID 获取正在运行的 Java 进程的详细信息（端口、启动命令、环境变量等），用于将已有 Java 应用导入面板管理。 路由：GET /mod/java/project/process_info_for_create/stype 方法：GET

        返回：status、data。
        官方参考：https://docs.bt.cn/api/java/process_info_for_create"""
        return self.client.client.request(
            "mod/java/project",
            "process_info_for_create",
            {"pid": pid, "status": status, "data": data},
        )

    def create_spring_boot_project(
        self,
        *,
        project_name: Any = None,
        project_jar: Any = None,
        project_jdk: Any = None,
        run_user: Any = None,
        project_cmd: Any = None,
        domains: Any = None,
        port: Any = None,
        project_ps: Any = None,
        proxy_path: Any = None,
        status: Any = None
    ) -> Any:
        """create_spring_boot_project。将已有的 Spring Boot jar 包创建为面板管理的 Java 项目，支持开机启动、日志管理和状态监控。 前置条件：JDK 已安装，jar 文件已上传到服务器。 路由：POST /mod/java/project/create_spring_boot_project/stype 方法：POST

        返回：status。
        官方参考：https://docs.bt.cn/api/java/create_spring_boot_project"""
        import json

        return self.client.client.request(
            "mod/java/project",
            "create_spring_boot_project",
            {
                "data": json.dumps(
                    {
                        "project_name": project_name,
                        "project_jar": project_jar,
                        "project_jdk": project_jdk,
                        "run_user": run_user,
                        "project_cmd": project_cmd,
                        "domains": domains,
                        "port": port,
                        "project_ps": project_ps,
                        "proxy_path": proxy_path,
                        "status": status,
                    },
                    ensure_ascii=False,
                    separators=(",", ":"),
                )
            },
        )

    def start_project(self, *, project_name: Any = None) -> Any:
        """start_project。启动已创建的 Java 项目。 路由：GET /mod/java/project/start_project/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/start_project"""
        return self.client.client.request(
            "mod/java/project", "start_project", {"project_name": project_name}
        )

    def stop_project(self, *, project_name: Any = None) -> Any:
        """stop_project。停止正在运行的 Java 项目。 路由：GET /mod/java/project/stop_project/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/stop_project"""
        return self.client.client.request(
            "mod/java/project", "stop_project", {"project_name": project_name}
        )

    def restart_project(self, *, project_name: Any = None) -> Any:
        """restart_project。重启已创建的 Java 项目。 路由：GET /mod/java/project/restart_project/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/restart_project"""
        return self.client.client.request(
            "mod/java/project", "restart_project", {"project_name": project_name}
        )

    def remove_project(self, *, project_name: Any = None) -> Any:
        """remove_project。从面板管理中移除 Java 项目（不删除实际的 jar 或项目文件）。 路由：GET /mod/java/project/remove_project/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/remove_project"""
        return self.client.client.request(
            "mod/java/project", "remove_project", {"project_name": project_name}
        )

    def project_domain_list(self, *, project_name: Any = None) -> Any:
        """project_domain_list。获取指定 Java 项目已绑定的域名和端口映射。 路由：GET /mod/java/project/project_domain_list/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/project_domain_list"""
        return self.client.client.request(
            "mod/java/project", "project_domain_list", {"project_name": project_name}
        )

    def config_file_list(self, *, project_name: Any = None) -> Any:
        """config_file_list。获取 Java 项目关联的配置文件列表。 路由：GET /mod/java/project/config_file_list/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/config_file_list"""
        return self.client.client.request(
            "mod/java/project", "config_file_list", {"project_name": project_name}
        )

    def bind_extranet(self, *, project_name: Any = None, status: Any = None) -> Any:
        """bind_extranet。为 Java 项目生成 Nginx 反向代理配置文件，开放外网访问。部署 SSL 证书前必须执行此步骤。 前置条件：创建项目时已通过 domains 参数绑定了域名。 路由：GET /mod/java/project/bind_extranet/stype 方法：GET

        返回：status。
        官方参考：https://docs.bt.cn/api/java/bind_extranet"""
        return self.client.client.request(
            "mod/java/project",
            "bind_extranet",
            {"project_name": project_name, "status": status},
        )

    def unbind_extranet(self, *, project_name: Any = None) -> Any:
        """unbind_extranet。取消 Java 项目的外网映射。 路由：GET /mod/java/project/unbind_extranet/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/unbind_extranet"""
        return self.client.client.request(
            "mod/java/project", "unbind_extranet", {"project_name": project_name}
        )

    def check_spring_boot_args(
        self,
        *,
        project_name: Any = None,
        project_jar: Any = None,
        project_jdk: Any = None,
        run_user: Any = None,
        project_cmd: Any = None,
        project_ps: Any = None
    ) -> Any:
        """check_spring_boot_args。在创建 Spring Boot 项目前校验参数的合法性，返回处理后的参数对象或错误描述。 路由：GET /mod/java/project/check_spring_boot_args/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/check_spring_boot_args"""
        return self.client.client.request(
            "mod/java/project",
            "check_spring_boot_args",
            {
                "project_name": project_name,
                "project_jar": project_jar,
                "project_jdk": project_jdk,
                "run_user": run_user,
                "project_cmd": project_cmd,
                "project_ps": project_ps,
            },
        )

    def get_spring_log_list(self, *, project_name: Any = None) -> Any:
        """get_spring_log_list。获取指定 Spring Boot 项目的日志文件列表。 路由：GET /mod/java/project/get_spring_log_list/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/get_spring_log_list"""
        return self.client.client.request(
            "mod/java/project", "get_spring_log_list", {"project_name": project_name}
        )

    def get_project_info(self, *, project_name: Any = None) -> Any:
        """get_project_info。获取指定 Java 项目的完整配置和运行信息。 路由：GET /mod/java/project/get_project_info/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/get_project_info"""
        return self.client.client.request(
            "mod/java/project", "get_project_info", {"project_name": project_name}
        )

    def set_project_log_status(
        self, *, project_name: Any = None, status: Any = None
    ) -> Any:
        """set_project_log_status。开启或关闭 Java 项目的日志记录，重启项目后生效。 路由：GET /mod/java/project/set_project_log_status/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/set_project_log_status"""
        return self.client.client.request(
            "mod/java/project",
            "set_project_log_status",
            {"project_name": project_name, "status": status},
        )

    def get_keep_status(self, *, project_name: Any = None) -> Any:
        """get_keep_status。查询是否有正在进行的项目更新任务。 路由：GET /mod/java/project/get_keep_status/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/get_keep_status"""
        return self.client.client.request(
            "mod/java/project", "get_keep_status", {"project_name": project_name}
        )

    def create_tomcat_project(
        self,
        *,
        project_name: Any = None,
        domain: Any = None,
        tomcat_version: Any = None,
        project_path: Any = None,
        port: Any = None,
        jdk_path: Any = None,
        project_ps: Any = None
    ) -> Any:
        """create_tomcat_project。基于已安装的 Tomcat 创建 Java Web 项目。 前置条件：Tomcat 已通过 install_tomcat_new 安装。 路由：GET /mod/java/project/create_tomcat_project/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/create_tomcat_project"""
        return self.client.client.request(
            "mod/java/project",
            "create_tomcat_project",
            {
                "project_name": project_name,
                "domain": domain,
                "tomcat_version": tomcat_version,
                "project_path": project_path,
                "port": port,
                "jdk_path": jdk_path,
                "project_ps": project_ps,
            },
        )

    def start_tomcat(
        self, *, project_name: Any = None, tomcat_version: Any = None
    ) -> Any:
        """start_tomcat。启动 Tomcat 类型的 Java 项目。 路由：GET /mod/java/project/start_tomcat/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/start_tomcat"""
        return self.client.client.request(
            "mod/java/project",
            "start_tomcat",
            {"project_name": project_name, "tomcat_version": tomcat_version},
        )

    def fix_project(self, *, project_name: Any = None) -> Any:
        """fix_project。修复 Java 项目的配置文件，恢复默认设置。 路由：GET /mod/java/project/fix_project/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/fix_project"""
        return self.client.client.request(
            "mod/java/project", "fix_project", {"project_name": project_name}
        )

    def force_stop(self, *, project_name: Any = None) -> Any:
        """force_stop。强制终止 Java 项目的所有相关进程（kill -9）。 路由：GET /mod/java/project/force_stop/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/force_stop"""
        return self.client.client.request(
            "mod/java/project", "force_stop", {"project_name": project_name}
        )

    def modify_project(
        self,
        *,
        project_name: Any = None,
        project_cmd: Any = None,
        project_ps: Any = None,
        project_jdk: Any = None,
        port: Any = None
    ) -> Any:
        """modify_project。修改 Java 项目的运行配置（JDK、启动命令、端口、备注等）。 路由：GET /mod/java/project/modify_project/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/modify_project"""
        return self.client.client.request(
            "mod/java/project",
            "modify_project",
            {
                "project_name": project_name,
                "project_cmd": project_cmd,
                "project_ps": project_ps,
                "project_jdk": project_jdk,
                "port": port,
            },
        )

    def get_tomcat_list(self, *, tomcatX: Any = None) -> Any:
        """get_tomcat_list。获取服务器上所有已安装 Tomcat 的版本、路径、端口和运行状态。 路由：GET /mod/java/project/get_tomcat_list/stype 方法：GET

        返回：tomcatX。
        官方参考：https://docs.bt.cn/api/java/get_tomcat_list"""
        return self.client.client.request(
            "mod/java/project", "get_tomcat_list", {"tomcatX": tomcatX}
        )

    def get_load_info(self, *, project_name: Any = None) -> Any:
        """get_load_info。获取运行中 Java 项目的 CPU 和内存使用情况。 路由：GET /mod/java/project/get_load_info/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/get_load_info"""
        return self.client.client.request(
            "mod/java/project", "get_load_info", {"project_name": project_name}
        )

    def get_jmx_status(self, *, project_name: Any = None) -> Any:
        """get_jmx_status。检查指定 Spring Boot 项目是否已启用 JMX 监控。 路由：GET /mod/java/project/get_jmx_status/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/get_jmx_status"""
        return self.client.client.request(
            "mod/java/project", "get_jmx_status", {"project_name": project_name}
        )

    def get_version_list(self, *, sitename: Any = None) -> Any:
        """get_version_list。获取指定 Java 项目的版本备份列表。 路由：GET /mod/java/project/get_version_list/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/get_version_list"""
        return self.client.client.request(
            "mod/java/project", "get_version_list", {"sitename": sitename}
        )

    def now_file_backup(
        self, *, sitename: Any = None, version: Any = None, ps: Any = None
    ) -> Any:
        """now_file_backup。为指定 Java 项目的当前文件创建版本备份。 路由：GET /mod/java/project/now_file_backup/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/now_file_backup"""
        return self.client.client.request(
            "mod/java/project",
            "now_file_backup",
            {"sitename": sitename, "version": version, "ps": ps},
        )

    def add_server_proxy(
        self,
        *,
        site_name: Any = None,
        proxy_port: Any = None,
        status: Any = None,
        proxy_dir: Any = None
    ) -> Any:
        """add_server_proxy。为指定 Java 项目添加反向代理规则。 路由：GET /mod/java/project/add_server_proxy/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/add_server_proxy"""
        return self.client.client.request(
            "mod/java/project",
            "add_server_proxy",
            {
                "site_name": site_name,
                "proxy_port": proxy_port,
                "status": status,
                "proxy_dir": proxy_dir,
            },
        )

    def server_proxy_list(self, *, site_name: Any = None) -> Any:
        """server_proxy_list。获取指定 Java 项目已配置的所有反向代理规则。 路由：GET /mod/java/project/server_proxy_list/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/server_proxy_list"""
        return self.client.client.request(
            "mod/java/project", "server_proxy_list", {"site_name": site_name}
        )

    def remove_server_proxy(
        self, *, site_name: Any = None, proxy_id: Any = None
    ) -> Any:
        """remove_server_proxy。删除指定 Java 项目的某条反向代理规则。 路由：GET /mod/java/project/remove_server_proxy/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/remove_server_proxy"""
        return self.client.client.request(
            "mod/java/project",
            "remove_server_proxy",
            {"site_name": site_name, "proxy_id": proxy_id},
        )

    def change_log_path(self, *, project_name: Any = None, path: Any = None) -> Any:
        """change_log_path。修改 Java 项目的日志文件存储路径。 路由：GET /mod/java/project/change_log_path/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/change_log_path"""
        return self.client.client.request(
            "mod/java/project",
            "change_log_path",
            {"project_name": project_name, "path": path},
        )

    def multi_set_project(
        self, *, project_names: Any = None, operation: Any = None
    ) -> Any:
        """multi_set_project。批量启动或停止多个 Java 项目。需通过 POST body data 参数传递 JSON。 路由：POST /mod/java/project/multi_set_project/stype 方法：POST

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/multi_set_project"""
        return self.client.client.request(
            "mod/java/project",
            "multi_set_project",
            {"project_names": project_names, "operation": operation},
        )

    def multi_remove_project(self, *, project_names: Any = None) -> Any:
        """multi_remove_project。批量删除多个 Java 项目。需通过 POST body data 参数传递 JSON。 路由：POST /mod/java/project/multi_remove_project/stype 方法：POST

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/multi_remove_project"""
        return self.client.client.request(
            "mod/java/project", "multi_remove_project", {"project_names": project_names}
        )

    def get_spring_log_data(
        self,
        *,
        project_name: Any = None,
        log_file: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """get_spring_log_data。读取 Spring Boot 项目的日志文件内容。 路由：GET /mod/java/project/get_spring_log_data/stype 方法：GET

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/java/get_spring_log_data"""
        return self.client.client.request(
            "mod/java/project",
            "get_spring_log_data",
            {
                "project_name": project_name,
                "log_file": log_file,
                "status": status,
                "msg": msg,
            },
        )

    def create_site_tomcat_project(
        self,
        *,
        project_name: Any = None,
        domains: Any = None,
        tomcat_version: Any = None,
        project_path: Any = None,
        port: Any = None,
        run_user: Any = None,
        project_ps: Any = None,
        project_jdk: Any = None
    ) -> Any:
        """create_site_tomcat_project。在已有网站目录下创建 Tomcat 项目。需通过 POST body data 参数传递 JSON。 路由：POST /mod/java/project/create_site_tomcat_project/stype 方法：POST

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/create_site_tomcat_project"""
        return self.client.client.request(
            "mod/java/project",
            "create_site_tomcat_project",
            {
                "project_name": project_name,
                "domains": domains,
                "tomcat_version": tomcat_version,
                "project_path": project_path,
                "port": port,
                "run_user": run_user,
                "project_ps": project_ps,
                "project_jdk": project_jdk,
            },
        )

    def modify_tomcat(
        self,
        *,
        tomcat_name: Any = None,
        port: Any = None,
        user: Any = None,
        jdk_path: Any = None,
        ps: Any = None,
        log_path: Any = None,
        auto_restart: Any = None
    ) -> Any:
        """modify_tomcat。修改已安装 Tomcat 的配置参数。 路由：GET /mod/java/project/modify_tomcat/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/modify_tomcat"""
        return self.client.client.request(
            "mod/java/project",
            "modify_tomcat",
            {
                "tomcat_name": tomcat_name,
                "port": port,
                "user": user,
                "jdk_path": jdk_path,
                "ps": ps,
                "log_path": log_path,
                "auto_restart": auto_restart,
            },
        )

    def check_env_for_project(
        self,
        *,
        project_jar: Any = None,
        project_cmd: Any = None,
        env_list: Any = None,
        env_file: Any = None
    ) -> Any:
        """check_env_for_project。检查指定 jar 包的 Spring Boot 配置，检测潜在的环境问题。 路由：GET /mod/java/project/check_env_for_project/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/check_env_for_project"""
        return self.client.client.request(
            "mod/java/project",
            "check_env_for_project",
            {
                "project_jar": project_jar,
                "project_cmd": project_cmd,
                "env_list": env_list,
                "env_file": env_file,
            },
        )

    def set_static_path(
        self,
        *,
        project_name: Any = None,
        status: Any = None,
        index: Any = None,
        path: Any = None
    ) -> Any:
        """set_static_path。为 Spring Boot 项目配置静态文件目录和默认首页。 路由：GET /mod/java/project/set_static_path/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/set_static_path"""
        return self.client.client.request(
            "mod/java/project",
            "set_static_path",
            {
                "project_name": project_name,
                "status": status,
                "index": index,
                "path": path,
            },
        )

    def keep_option(self, *, project_name: Any = None, option: Any = None) -> Any:
        """keep_option。在进行中的项目更新任务中，切换使用新版 jar、回退旧版或停止新版。 需要先通过 update_project_by_keep 启动一个更新任务。 路由：GET /mod/java/project/keep_option/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/keep_option"""
        return self.client.client.request(
            "mod/java/project",
            "keep_option",
            {"project_name": project_name, "option": option},
        )

    def set_version_ps(
        self, *, sitename: Any = None, version: Any = None, ps: Any = None
    ) -> Any:
        """set_version_ps。修改指定版本备份的备注信息。 路由：GET /mod/java/project/set_version_ps/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/set_version_ps"""
        return self.client.client.request(
            "mod/java/project",
            "set_version_ps",
            {"sitename": sitename, "version": version, "ps": ps},
        )

    def remove_version(self, *, sitename: Any = None, version: Any = None) -> Any:
        """remove_version。删除指定版本备份。 路由：GET /mod/java/project/remove_version/stype 方法：GET

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/java/remove_version"""
        return self.client.client.request(
            "mod/java/project",
            "remove_version",
            {"sitename": sitename, "version": version},
        )


class CrontabAPI:
    def __init__(self, client):
        self.client = client.module("crontab")

    def GetCrontab(
        self,
        *,
        action: Any = None,
        id: Any = None,
        name: Any = None,
        type: Any = None,
        where1: Any = None,
        where_hour: Any = None,
        where_minute: Any = None,
        status: Any = None,
        sType: Any = None,
        sBody: Any = None,
        echo: Any = None,
        save: Any = None
    ) -> Any:
        """GetCrontab。获取面板中所有计划任务的完整列表，包含任务配置、状态、执行周期等信息。 路由：POST /crontab action：GetCrontab

        返回：id、name、type、where1、where_hour、where_minute、status、sType、sBody、echo、save。
        官方参考：https://docs.bt.cn/api/crontab/GetCrontab"""
        return self.client.client.request(
            "crontab",
            "GetCrontab",
            {
                "action": action,
                "id": id,
                "name": name,
                "type": type,
                "where1": where1,
                "where_hour": where_hour,
                "where_minute": where_minute,
                "status": status,
                "sType": sType,
                "sBody": sBody,
                "echo": echo,
                "save": save,
            },
        )

    def AddCrontab(
        self,
        *,
        action: Any = None,
        name: Any = None,
        type: Any = None,
        where1: Any = None,
        sType: Any = None,
        sBody: Any = None,
        sName: Any = None,
        save: Any = None,
        backupTo: Any = None,
        toShell: Any = None,
        toUrl: Any = None,
        toPython: Any = None,
        database: Any = None,
        site: Any = None,
        logs: Any = None,
        rememory: Any = None,
        hour: Any = None,
        day: Any = None,
        week: Any = None,
        month: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """AddCrontab。创建新的计划任务。 路由：POST /crontab action：AddCrontab

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/AddCrontab"""
        return self.client.client.request(
            "crontab",
            "AddCrontab",
            {
                "action": action,
                "name": name,
                "type": type,
                "where1": where1,
                "sType": sType,
                "sBody": sBody,
                "sName": sName,
                "save": save,
                "backupTo": backupTo,
                "toShell": toShell,
                "toUrl": toUrl,
                "toPython": toPython,
                "database": database,
                "site": site,
                "logs": logs,
                "rememory": rememory,
                "hour": hour,
                "day": day,
                "week": week,
                "month": month,
                "status": status,
                "msg": msg,
            },
        )

    def DelCrontab(
        self, *, action: Any = None, id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """DelCrontab。删除指定的计划任务。 路由：POST /crontab action：DelCrontab

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/DelCrontab"""
        return self.client.client.request(
            "crontab",
            "DelCrontab",
            {"action": action, "id": id, "status": status, "msg": msg},
        )

    def modify_crond(
        self,
        *,
        action: Any = None,
        id: Any = None,
        name: Any = None,
        type: Any = None,
        where1: Any = None,
        sType: Any = None,
        sBody: Any = None,
        sName: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """modify_crond。修改已有计划任务的配置。 路由：POST /crontab action：modify_crond

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/modify_crond"""
        return self.client.client.request(
            "crontab",
            "modify_crond",
            {
                "action": action,
                "id": id,
                "name": name,
                "type": type,
                "where1": where1,
                "sType": sType,
                "sBody": sBody,
                "sName": sName,
                "status": status,
                "msg": msg,
            },
        )

    def set_cron_status(
        self, *, action: Any = None, id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """set_cron_status。启用或暂停指定的计划任务。 路由：POST /crontab action：set_cron_status

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/set_cron_status"""
        return self.client.client.request(
            "crontab",
            "set_cron_status",
            {"action": action, "id": id, "status": status, "msg": msg},
        )

    def get_zone(self, *, action: Any = None) -> Any:
        """get_zone。获取系统支持的所有时区，按大洲分组。 路由：POST /crontab action：get_zone

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/get_zone"""
        return self.client.client.request("crontab", "get_zone", {"action": action})

    def get_domain(self, *, action: Any = None) -> Any:
        """get_domain。获取面板中所有网站的域名列表，用于计划任务中关联网站。 路由：POST /crontab action：get_domain

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/get_domain"""
        return self.client.client.request("crontab", "get_domain", {"action": action})

    def get_crontab_types(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """get_crontab_types。获取用户自定义的计划任务分类列表。 路由：POST /crontab action：get_crontab_types

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/get_crontab_types"""
        return self.client.client.request(
            "crontab",
            "get_crontab_types",
            {"action": action, "status": status, "msg": msg},
        )

    def get_system_user_list(self) -> Any:
        """get_system_user_list。获取系统用户列表，用于配置计划任务以指定用户身份运行。 路由：POST /crontab action：get_system_user_list

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/get_system_user_list"""
        return self.client.client.request("crontab", "get_system_user_list", {})

    def get_crontab_service(self, *, status: Any = None, data: Any = None) -> Any:
        """get_crontab_service。检查系统 crond 服务的运行状态。 路由：POST /crontab action：get_crontab_service

        返回：status、data。
        官方参考：https://docs.bt.cn/api/crontab/get_crontab_service"""
        return self.client.client.request(
            "crontab", "get_crontab_service", {"status": status, "data": data}
        )

    def GetDatabases(self) -> Any:
        """GetDatabases。获取面板中所有数据库及其表结构信息，用于配置数据库备份任务。 路由：POST /crontab action：GetDatabases

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/GetDatabases"""
        return self.client.client.request("crontab", "GetDatabases", {})

    def get_databases(self, *, status: Any = None, data: Any = None) -> Any:
        """get_databases。获取数据库名称的简化列表，用于计划任务配置。 路由：POST /crontab action：get_databases

        返回：status、data。
        官方参考：https://docs.bt.cn/api/crontab/get_databases"""
        return self.client.client.request(
            "crontab", "get_databases", {"status": status, "data": data}
        )

    def get_crond_find(
        self,
        *,
        action: Any = None,
        id: Any = None,
        name: Any = None,
        type: Any = None,
        status: Any = None,
        sBody: Any = None
    ) -> Any:
        """get_crond_find。获取指定 ID 的计划任务的完整配置信息。 路由：POST /crontab action：get_crond_find

        返回：id、name、type、status、sBody。
        官方参考：https://docs.bt.cn/api/crontab/get_crond_find"""
        return self.client.client.request(
            "crontab",
            "get_crond_find",
            {
                "action": action,
                "id": id,
                "name": name,
                "type": type,
                "status": status,
                "sBody": sBody,
            },
        )

    def GetDataList(
        self,
        *,
        action: Any = None,
        type: Any = None,
        data: Any = None,
        orderOpt: Any = None
    ) -> Any:
        """GetDataList。根据类型获取网站或数据库列表，用于计划任务中选择操作对象。 路由：POST /crontab action：GetDataList

        返回：data、orderOpt。
        官方参考：https://docs.bt.cn/api/crontab/GetDataList"""
        return self.client.client.request(
            "crontab",
            "GetDataList",
            {"action": action, "type": type, "data": data, "orderOpt": orderOpt},
        )

    def get_rotate_log_config(self, *, status: Any = None, msg: Any = None) -> Any:
        """get_rotate_log_config。获取面板日志自动切割任务的配置信息。 路由：POST /crontab action：get_rotate_log_config

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/get_rotate_log_config"""
        return self.client.client.request(
            "crontab", "get_rotate_log_config", {"status": status, "msg": msg}
        )

    def set_rotate_log_status(self, *, action: Any = None, status: Any = None) -> Any:
        """set_rotate_log_status。开启或关闭日志自动切割任务。 路由：POST /crontab action：set_rotate_log_status

        返回：status。
        官方参考：https://docs.bt.cn/api/crontab/set_rotate_log_status"""
        return self.client.client.request(
            "crontab", "set_rotate_log_status", {"action": action, "status": status}
        )

    def set_atuo_start_syssafe(self, *, action: Any = None, time: Any = None) -> Any:
        """set_atuo_start_syssafe。临时关闭系统加固功能指定分钟数，超时后自动恢复。 路由：POST /crontab action：set_atuo_start_syssafe

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/set_atuo_start_syssafe"""
        return self.client.client.request(
            "crontab", "set_atuo_start_syssafe", {"action": action, "time": time}
        )

    def set_cron_status_all(
        self, *, action: Any = None, type: Any = None, id_list: Any = None
    ) -> Any:
        """set_cron_status_all。批量操作计划任务：启动、停止、删除或立即执行。 路由：POST /crontab action：set_cron_status_all

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/set_cron_status_all"""
        return self.client.client.request(
            "crontab",
            "set_cron_status_all",
            {"action": action, "type": type, "id_list": id_list},
        )

    def cancel_top(self, *, action: Any = None, id: Any = None) -> Any:
        """cancel_top。取消指定计划任务的置顶。 路由：POST /crontab action：cancel_top

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/cancel_top"""
        return self.client.client.request(
            "crontab", "cancel_top", {"action": action, "id": id}
        )

    def set_task_top(self, *, action: Any = None, id: Any = None) -> Any:
        """set_task_top。将指定计划任务置顶显示。 路由：POST /crontab action：set_task_top

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/set_task_top"""
        return self.client.client.request(
            "crontab", "set_task_top", {"action": action, "id": id}
        )

    def export_crontab_to_json(
        self, *, action: Any = None, id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """export_crontab_to_json。将指定计划任务的数据导出为 JSON 文件到 /tmp/ 目录。 路由：POST /crontab action：export_crontab_to_json

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/export_crontab_to_json"""
        return self.client.client.request(
            "crontab",
            "export_crontab_to_json",
            {"action": action, "id": id, "status": status, "msg": msg},
        )

    def set_execute_script(self, *, action: Any = None, id: Any = None) -> Any:
        """set_execute_script。立即执行指定计划任务的脚本。 路由：POST /crontab action：set_execute_script

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/set_execute_script"""
        return self.client.client.request(
            "crontab", "set_execute_script", {"action": action, "id": id}
        )

    def repair_crontab_service(self) -> Any:
        """repair_crontab_service。尝试修复 crond 计划任务服务。 路由：POST /crontab action：repair_crontab_service

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/repair_crontab_service"""
        return self.client.client.request("crontab", "repair_crontab_service", {})

    def get_auto_config(
        self,
        *,
        action: Any = None,
        name: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """get_auto_config。获取指定类型的自动备份计划任务配置。 路由：POST /crontab action：get_auto_config

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/get_auto_config"""
        return self.client.client.request(
            "crontab",
            "get_auto_config",
            {"action": action, "name": name, "status": status, "msg": msg},
        )

    def check_url_connecte(
        self,
        *,
        action: Any = None,
        url: Any = None,
        status: Any = None,
        status_code: Any = None,
        txt: Any = None
    ) -> Any:
        """check_url_connecte。检测指定 URL 的可连通性，返回 HTTP 状态码和页面内容。 路由：POST /crontab action：check_url_connecte

        返回：status、status_code、txt。
        官方参考：https://docs.bt.cn/api/crontab/check_url_connecte"""
        return self.client.client.request(
            "crontab",
            "check_url_connecte",
            {
                "action": action,
                "url": url,
                "status": status,
                "status_code": status_code,
                "txt": txt,
            },
        )

    def get_restart_project_config(
        self, *, action: Any = None, project_name: Any = None, model_name: Any = None
    ) -> Any:
        """get_restart_project_config。获取指定项目的定时重启任务配置。 路由：POST /crontab action：get_restart_project_config

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/get_restart_project_config"""
        return self.client.client.request(
            "crontab",
            "get_restart_project_config",
            {"action": action, "project_name": project_name, "model_name": model_name},
        )

    def set_restart_project(
        self,
        *,
        action: Any = None,
        project_name: Any = None,
        model_name: Any = None,
        status: Any = None
    ) -> Any:
        """set_restart_project。为指定项目设置定时重启任务。 路由：POST /crontab action：set_restart_project

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/set_restart_project"""
        return self.client.client.request(
            "crontab",
            "set_restart_project",
            {
                "action": action,
                "project_name": project_name,
                "model_name": model_name,
                "status": status,
            },
        )

    def GetLogs(
        self, *, action: Any = None, id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """GetLogs。获取指定计划任务的执行日志内容。 路由：POST /crontab action：GetLogs

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/GetLogs"""
        return self.client.client.request(
            "crontab",
            "GetLogs",
            {"action": action, "id": id, "status": status, "msg": msg},
        )

    def DelLogs(self, *, action: Any = None, id: Any = None, status: Any = None) -> Any:
        """DelLogs。清空指定计划任务的全部执行日志。 路由：POST /crontab action：DelLogs

        返回：status。
        官方参考：https://docs.bt.cn/api/crontab/DelLogs"""
        return self.client.client.request(
            "crontab", "DelLogs", {"action": action, "id": id, "status": status}
        )

    def download_logs(
        self,
        *,
        action: Any = None,
        id: Any = None,
        filename: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """download_logs。将指定计划任务的执行日志导出到 /tmp/ 目录下的文件中。 路由：POST /crontab action：download_logs

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/crontab/download_logs"""
        return self.client.client.request(
            "crontab",
            "download_logs",
            {
                "action": action,
                "id": id,
                "filename": filename,
                "status": status,
                "msg": msg,
            },
        )

    def clear_logs(self) -> Any:
        """clear_logs。

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/clear_logs"""
        return self.client.client.request("crontab", "clear_logs", {})

    def get_log_path(
        self, *, action: Any = None, id: Any = None, status: Any = None
    ) -> Any:
        """get_log_path。获取指定计划任务的日志文件路径和大小。 路由：POST /crontab action：get_log_path

        返回：status。
        官方参考：https://docs.bt.cn/api/crontab/get_log_path"""
        return self.client.client.request(
            "crontab", "get_log_path", {"action": action, "id": id, "status": status}
        )

    def add_crontab_type(self, *, action: Any = None, name: Any = None) -> Any:
        """add_crontab_type。创建自定义的计划任务分类标签。 路由：POST /crontab action：add_crontab_type

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/add_crontab_type"""
        return self.client.client.request(
            "crontab", "add_crontab_type", {"action": action, "name": name}
        )

    def set_crontab_type(
        self, *, action: Any = None, id: Any = None, crontab_ids: Any = None
    ) -> Any:
        """set_crontab_type。将选中的计划任务归入指定的分类中。 前置条件：需先通过 add_crontab_type 创建分类。 路由：POST /crontab action：set_crontab_type

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/set_crontab_type"""
        return self.client.client.request(
            "crontab",
            "set_crontab_type",
            {"action": action, "id": id, "crontab_ids": crontab_ids},
        )

    def set_rotate_log(
        self,
        *,
        action: Any = None,
        num: Any = None,
        hour: Any = None,
        minute: Any = None,
        stype: Any = None,
        log_size: Any = None,
        compress: Any = None
    ) -> Any:
        """set_rotate_log。修改日志自动切割任务的配置参数。 前置条件：需先通过 set_rotate_log_status 开启日志切割服务。 路由：POST /crontab action：set_rotate_log

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/set_rotate_log"""
        return self.client.client.request(
            "crontab",
            "set_rotate_log",
            {
                "action": action,
                "num": num,
                "hour": hour,
                "minute": minute,
                "stype": stype,
                "log_size": log_size,
                "compress": compress,
            },
        )

    def set_auto_config(
        self,
        *,
        action: Any = None,
        name: Any = None,
        status: Any = None,
        hour: Any = None,
        minute: Any = None,
        save: Any = None,
        backupTo: Any = None
    ) -> Any:
        """set_auto_config。为网站或数据库设置自动备份计划任务。任务不存在时自动创建，已存在时更新状态。 路由：POST /crontab action：set_auto_config

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/crontab/set_auto_config"""
        return self.client.client.request(
            "crontab",
            "set_auto_config",
            {
                "action": action,
                "name": name,
                "status": status,
                "hour": hour,
                "minute": minute,
                "save": save,
                "backupTo": backupTo,
            },
        )


class FtpAPI:
    def __init__(self, client):
        self.client = client.module("ftp")

    def AddUser(
        self,
        *,
        action: Any = None,
        ftp_username: Any = None,
        ftp_password: Any = None,
        path: Any = None,
        ps: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """AddUser。创建新的 FTP 用户。 路由：POST /ftp action：AddUser 前置条件：面板已安装 Pure-FTPd

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ftp/AddUser"""
        return self.client.client.request(
            "ftp",
            "AddUser",
            {
                "action": action,
                "ftp_username": ftp_username,
                "ftp_password": ftp_password,
                "path": path,
                "ps": ps,
                "status": status,
                "msg": msg,
            },
        )

    def DeleteUser(
        self,
        *,
        action: Any = None,
        id: Any = None,
        username: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """DeleteUser。删除 FTP 用户。 路由：POST /ftp action：DeleteUser

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ftp/DeleteUser"""
        return self.client.client.request(
            "ftp",
            "DeleteUser",
            {
                "action": action,
                "id": id,
                "username": username,
                "status": status,
                "msg": msg,
            },
        )

    def SetStatus(
        self,
        *,
        action: Any = None,
        id: Any = None,
        username: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """SetStatus。启用或暂停指定的 FTP 用户。 路由：POST /ftp action：SetStatus

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ftp/SetStatus"""
        return self.client.client.request(
            "ftp",
            "SetStatus",
            {
                "action": action,
                "id": id,
                "username": username,
                "status": status,
                "msg": msg,
            },
        )

    def SetUserPassword(
        self,
        *,
        action: Any = None,
        id: Any = None,
        ftp_username: Any = None,
        new_password: Any = None,
        status: Any = None,
        msg: Any = None,
        username: Any = None
    ) -> Any:
        """SetUserPassword。修改指定 FTP 用户的密码。 路由：POST /ftp action：SetUserPassword

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ftp/SetUserPassword"""
        return self.client.client.request(
            "ftp",
            "SetUserPassword",
            {
                "action": action,
                "id": id,
                "ftp_username": ftp_username,
                "new_password": new_password,
                "status": status,
                "msg": msg,
                "username": username,
            },
        )

    def setPort(
        self,
        *,
        action: Any = None,
        port: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """setPort。修改 Pure-FTPd 的监听端口，并自动更新防火墙规则。 路由：POST /ftp action：setPort

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ftp/setPort"""
        return self.client.client.request(
            "ftp",
            "setPort",
            {"action": action, "port": port, "status": status, "msg": msg},
        )

    def get_login_logs(
        self,
        *,
        action: Any = None,
        user_name: Any = None,
        p: Any = None,
        limit: Any = None,
        page: Any = None,
        data: Any = None
    ) -> Any:
        """get_login_logs。获取指定 FTP 用户的登录历史记录。 路由：POST /ftp action：get_login_logs

        返回：page、data。
        官方参考：https://docs.bt.cn/api/ftp/get_login_logs"""
        return self.client.client.request(
            "ftp",
            "get_login_logs",
            {
                "action": action,
                "user_name": user_name,
                "p": p,
                "limit": limit,
                "page": page,
                "data": data,
            },
        )

    def get_action_logs(
        self,
        *,
        action: Any = None,
        user_name: Any = None,
        p: Any = None,
        page: Any = None,
        data: Any = None
    ) -> Any:
        """get_action_logs。获取指定 FTP 用户的操作行为日志，包括上传、下载、重命名、删除等操作记录。 路由：POST /ftp action：get_action_logs

        返回：page、data。
        官方参考：https://docs.bt.cn/api/ftp/get_action_logs"""
        return self.client.client.request(
            "ftp",
            "get_action_logs",
            {
                "action": action,
                "user_name": user_name,
                "p": p,
                "page": page,
                "data": data,
            },
        )

    def set_ftp_logs(self, *, action: Any = None, exec_name: Any = None) -> Any:
        """set_ftp_logs。控制 FTP 操作日志的记录状态。 路由：POST /ftp action：set_ftp_logs

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/ftp/set_ftp_logs"""
        return self.client.client.request(
            "ftp", "set_ftp_logs", {"action": action, "exec_name": exec_name}
        )

    def BatchSetUserPassword(self, *, action: Any = None, data: Any = None) -> Any:
        """BatchSetUserPassword。批量修改多个 FTP 用户的密码。需同时传入用户 ID 和用户名。 路由：POST /ftp action：BatchSetUserPassword

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/ftp/BatchSetUserPassword"""
        return self.client.client.request(
            "ftp", "BatchSetUserPassword", {"action": action, "data": data}
        )

    def view_ftp_types(self, *, status: Any = None, msg: Any = None) -> Any:
        """view_ftp_types。获取 FTP 用户的自定义分类列表。 路由：POST /ftp action：view_ftp_types

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ftp/view_ftp_types"""
        return self.client.client.request(
            "ftp", "view_ftp_types", {"status": status, "msg": msg}
        )

    def ModifyFtpUserAccess(
        self,
        *,
        action: Any = None,
        username: Any = None,
        download_bandwidth: Any = None,
        upload_bandwidth: Any = None,
        max_size: Any = None,
        status: Any = None
    ) -> Any:
        """ModifyFtpUserAccess。修改指定 FTP 用户的下载带宽、上传带宽和最大存储空间限制。 路由：POST /ftp action：ModifyFtpUserAccess

        返回：status。
        官方参考：https://docs.bt.cn/api/ftp/ModifyFtpUserAccess"""
        return self.client.client.request(
            "ftp",
            "ModifyFtpUserAccess",
            {
                "action": action,
                "username": username,
                "download_bandwidth": download_bandwidth,
                "upload_bandwidth": upload_bandwidth,
                "max_size": max_size,
                "status": status,
            },
        )

    def find_ftp(
        self, *, action: Any = None, id: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """find_ftp。根据 FTP 用户 ID 查找用户详情。 路由：POST /ftp action：find_ftp

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/ftp/find_ftp"""
        return self.client.client.request(
            "ftp",
            "find_ftp",
            {"action": action, "id": id, "status": status, "msg": msg},
        )


class SshSecurityAPI:
    def __init__(self, client):
        self.client = client.module("ssh_security")

    def san_ssh_security(
        self, *, action: Any = None, num: Any = None, result: Any = None
    ) -> Any:
        """san_ssh_security。扫描 /etc/ssh/sshd_config 中的安全漏洞，返回风险列表及加固建议。 路由：POST /ssh_security action：san_ssh_security

        返回：num、result。
        官方参考：https://docs.bt.cn/api/ssh_security/san_ssh_security"""
        return self.client.client.request(
            "ssh_security",
            "san_ssh_security",
            {"action": action, "num": num, "result": result},
        )

    def get_config(
        self,
        *,
        action: Any = None,
        rsa_auth: Any = None,
        pubkey: Any = None,
        password: Any = None,
        root_is_login: Any = None,
        root_login_type: Any = None,
        root_login_types: Any = None
    ) -> Any:
        """get_config。获取当前 SSH 安全配置状态。 路由：POST /ssh_security action：get_config

        返回：rsa_auth、pubkey、password、root_is_login、root_login_type、root_login_types。
        官方参考：https://docs.bt.cn/api/ssh_security/get_config"""
        return self.client.client.request(
            "ssh_security",
            "get_config",
            {
                "action": action,
                "rsa_auth": rsa_auth,
                "pubkey": pubkey,
                "password": password,
                "root_is_login": root_is_login,
                "root_login_type": root_login_type,
                "root_login_types": root_login_types,
            },
        )


class PushAPI:
    def __init__(self, client):
        self.client = client.module("push")

    def get_modules_list(
        self,
        *,
        action: Any = None,
        panel_push: Any = None,
        mail: Any = None,
        dingding: Any = None,
        feishu: Any = None,
        weixin: Any = None,
        sms: Any = None
    ) -> Any:
        """get_modules_list。获取可用的消息推送模块列表。 路由：POST /push action：get_modules_list

        返回：panel_push、mail、dingding、feishu、weixin、sms。
        官方参考：https://docs.bt.cn/api/push/get_modules_list"""
        return self.client.client.request(
            "push",
            "get_modules_list",
            {
                "action": action,
                "panel_push": panel_push,
                "mail": mail,
                "dingding": dingding,
                "feishu": feishu,
                "weixin": weixin,
                "sms": sms,
            },
        )

    def get_push_list(
        self,
        *,
        action: Any = None,
        p: Any = None,
        limit: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """get_push_list / get_push_logs。查看推送规则和推送日志。 路由：POST /push

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/push/get_push_list"""
        return self.client.client.request(
            "push",
            "get_push_list",
            {"action": action, "p": p, "limit": limit, "status": status, "msg": msg},
        )

    def get_task_template(self, *, action: Any = None) -> Any:
        """get_task_template。获取消息推送的告警任务模板列表。 路由：POST /push action：get_task_template

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/push/get_task_template"""
        return self.client.client.request(
            "push", "get_task_template", {"action": action}
        )


class TaskAPI:
    def __init__(self, client):
        self.client = client.module("task")

    def get_task_lists(self, *, action: Any = None) -> Any:
        """get_task_lists / get_task_find。获取面板后台任务队列信息。 路由：POST /task action：get_task_lists 或 get_task_find

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/task/get_task_lists"""
        return self.client.client.request("task", "get_task_lists", {"action": action})


class XtermAPI:
    def __init__(self, client):
        self.client = client.module("xterm")

    def completion_tool_status(
        self,
        *,
        action: Any = None,
        use_completion: Any = None,
        terminal_theme: Any = None,
        ai_shell: Any = None,
        ai_shell_analyze: Any = None,
        status: Any = None,
        msg: Any = None
    ) -> Any:
        """completion_tool_status。获取 Web SSH 终端的当前配置。 路由：POST /xterm action：completion_tool_status

        返回：use_completion、terminal_theme、ai_shell、ai_shell_analyze。
        官方参考：https://docs.bt.cn/api/xterm/completion_tool_status"""
        return self.client.client.request(
            "xterm",
            "completion_tool_status",
            {
                "action": action,
                "use_completion": use_completion,
                "terminal_theme": terminal_theme,
                "ai_shell": ai_shell,
                "ai_shell_analyze": ai_shell_analyze,
                "status": status,
                "msg": msg,
            },
        )


class DataAPI:
    def __init__(self, client):
        self.client = client.module("data")

    def getData(
        self,
        *,
        action: Any = None,
        table: Any = None,
        type: Any = None,
        search: Any = None,
        p: Any = None,
        limit: Any = None,
        list: Any = None,
        data: Any = None,
        page: Any = None,
        where: Any = None
    ) -> Any:
        """getData。查询面板 SQLite 数据库中的任意表，支持搜索、分页、排序。这是获取各类资源 ID 的核心接口。 路由：POST /data action：getData

        返回：data、page、where。
        官方参考：https://docs.bt.cn/api/data/getData"""
        return self.client.client.request(
            "data",
            "getData",
            {
                "action": action,
                "table": table,
                "type": type,
                "search": search,
                "p": p,
                "limit": limit,
                "list": list,
                "data": data,
                "page": page,
                "where": where,
            },
        )


class WarningAPI:
    def __init__(self, client):
        self.client = client.module("warning")

    def get_list(
        self, *, action: Any = None, status: Any = None, msg: Any = None
    ) -> Any:
        """get_list / get_result / get_scan_bar。获取服务器的安全漏洞扫描结果。 路由：POST /warning

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/warning/get_list"""
        return self.client.client.request(
            "warning", "get_list", {"action": action, "status": status, "msg": msg}
        )


class PasswordAPI:
    def __init__(self, client):
        self.client = client.module("password")

    def GetConfig(
        self,
        *,
        action: Any = None,
        password: Any = None,
        pubkey: Any = None,
        rsa_auth: Any = None
    ) -> Any:
        """GetConfig。获取面板密码认证和 SSH 密钥认证的配置状态。 路由：POST /password action：GetConfig

        返回：password、pubkey、rsa_auth。
        官方参考：https://docs.bt.cn/api/password/GetConfig"""
        return self.client.client.request(
            "password",
            "GetConfig",
            {
                "action": action,
                "password": password,
                "pubkey": pubkey,
                "rsa_auth": rsa_auth,
            },
        )


class DeploymentAPI:
    def __init__(self, client):
        self.client = client.module("deployment")

    def GetList(self, *, list: Any = None) -> Any:
        """GetList。获取面板"一键部署"中所有可用的软件包列表（WordPress、ThinkPHP、可道云等）。 路由：POST /deployment action：GetList

        返回：list。
        官方参考：https://docs.bt.cn/api/deployment/GetList"""
        return self.client.client.request("deployment", "GetList", {"list": list})

    def GetSiteList(self, *, list: Any = None) -> Any:
        """GetSiteList。获取面板中可用于一键部署的网站和框架列表。 路由：POST /deployment action：GetSiteList

        返回：list。
        官方参考：https://docs.bt.cn/api/deployment/GetSiteList"""
        return self.client.client.request("deployment", "GetSiteList", {"list": list})

    def GetSpeed(self) -> Any:
        """GetSpeed。获取当前正在执行的一键部署任务的进度信息。 路由：POST /deployment action：GetSpeed

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/deployment/GetSpeed"""
        return self.client.client.request("deployment", "GetSpeed", {})

    def GetInLog(self, *, status: Any = None, msg: Any = None) -> Any:
        """GetInLog。获取一键部署任务的最新执行日志。 路由：POST /deployment action：GetInLog

        返回：status、msg。
        官方参考：https://docs.bt.cn/api/deployment/GetInLog"""
        return self.client.client.request(
            "deployment", "GetInLog", {"status": status, "msg": msg}
        )

    def DelPackage(
        self, *, action: Any = None, dname: Any = None, site_name: Any = None
    ) -> Any:
        """DelPackage。删除通过一键部署安装的项目。 路由：POST /deployment action：DelPackage

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/deployment/DelPackage"""
        return self.client.client.request(
            "deployment",
            "DelPackage",
            {"action": action, "dname": dname, "site_name": site_name},
        )

    def check_project_env(
        self,
        *,
        mysql_version: Any = None,
        mysql: Any = None,
        nginx: Any = None,
        redis: Any = None,
        ftp: Any = None
    ) -> Any:
        """check_project_env。检查当前服务器环境是否满足项目部署的基本要求（MySQL、Nginx、Redis 等）。 路由：POST /deployment action：check_project_env

        返回：mysql_version、mysql、nginx、redis、ftp。
        官方参考：https://docs.bt.cn/api/deployment/check_project_env"""
        return self.client.client.request(
            "deployment",
            "check_project_env",
            {
                "mysql_version": mysql_version,
                "mysql": mysql,
                "nginx": nginx,
                "redis": redis,
                "ftp": ftp,
            },
        )

    def SetupPackage(
        self,
        *,
        action: Any = None,
        dname: Any = None,
        site_name: Any = None,
        project_type: Any = None,
        status: Any = None
    ) -> Any:
        """SetupPackage。将选中的一键部署软件包（内置或自定义）安装到指定网站。 路由：POST /deployment action：SetupPackage

        返回：status。
        官方参考：https://docs.bt.cn/api/deployment/SetupPackage"""
        return self.client.client.request(
            "deployment",
            "SetupPackage",
            {
                "action": action,
                "dname": dname,
                "site_name": site_name,
                "project_type": project_type,
                "status": status,
            },
        )

    def AddPackage(
        self,
        *,
        action: Any = None,
        name: Any = None,
        title: Any = None,
        version: Any = None,
        project_type: Any = None,
        php: Any = None,
        enable_functions: Any = None,
        java_version: Any = None,
        mysql_version: Any = None,
        status: Any = None
    ) -> Any:
        """AddPackage。添加自定义的一键部署软件包，支持 PHP 和 Java 两种项目类型。 路由：POST /deployment action：AddPackage

        返回：status。
        官方参考：https://docs.bt.cn/api/deployment/AddPackage"""
        return self.client.client.request(
            "deployment",
            "AddPackage",
            {
                "action": action,
                "name": name,
                "title": title,
                "version": version,
                "project_type": project_type,
                "php": php,
                "enable_functions": enable_functions,
                "java_version": java_version,
                "mysql_version": mysql_version,
                "status": status,
            },
        )

    def GetPackageOther(self, *, action: Any = None, p_name: Any = None) -> Any:
        """GetPackageOther。获取通过 AddPackage 自定义添加的软件包详细信息。 路由：POST /deployment action：GetPackageOther

        返回：官方响应对象。
        官方参考：https://docs.bt.cn/api/deployment/GetPackageOther"""
        return self.client.client.request(
            "deployment", "GetPackageOther", {"action": action, "p_name": p_name}
        )
