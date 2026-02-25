# 在 Windows 本地运行 OpenGauss

OpenGauss **不提供 Windows 原生安装包**，官方支持：Linux（openEuler/CentOS/Ubuntu）和 **Docker**。在 Windows 上推荐用 **Docker** 运行。

---

## 一、安装 Docker Desktop（若尚未安装）

1. 打开 [Docker Desktop for Windows 下载页](https://www.docker.com/products/docker-desktop/)
2. 下载并安装，安装时勾选使用 **WSL 2** 引擎
3. 安装完成后重启电脑，再启动 Docker Desktop，确认托盘图标正常、无报错
4. 在 PowerShell 中执行 `docker --version` 能输出版本即表示安装成功

---

## 二、用本项目配置启动 OpenGauss

在本项目目录下执行：

```powershell
docker compose -f docker-compose.opengauss.yml up -d
```

首次会拉取镜像，稍等几分钟。启动成功后可用下面命令查看容器状态：

```powershell
docker ps
```

---

## 三、连接信息

| 项目     | 值 |
|----------|----|
| 主机     | `localhost` 或 `127.0.0.1` |
| 端口     | **15432**（已映射到容器内 5432） |
| 数据库   | `postgres` |
| 超级用户 | `omm`（密码见下方） |
| 普通用户 | `gaussdb`（密码与 omm 相同） |
| 默认密码 | `OpenGauss@123`（在 `docker-compose.opengauss.yml` 中可改） |

**密码要求**：至少 8 位，且包含大写、小写、数字和特殊符号（如 `\#?!@$%^&*-`）。

---

## 四、如何连接

### 1. 用 DBeaver、DataGrip、Navicat 等图形工具

- 驱动：选 **PostgreSQL**（OpenGauss 兼容 PostgreSQL 协议）
- 主机：`localhost`，端口：`15432`
- 数据库：`postgres`，用户：`gaussdb` 或 `omm`，密码：`OpenGauss@123`

### 2. 在容器内用 gsql 命令行

```powershell
docker exec -it opengauss bash
su omm
gsql -d postgres -p 5432
```

### 3. 本机用 gsql（需先安装 OpenGauss 客户端）

若已安装 gsql，可在本机执行：

```bash
gsql -d postgres -U gaussdb -W OpenGauss@123 -h 127.0.0.1 -p 15432
```

---

## 五、常用命令

```powershell
# 停止
docker compose -f docker-compose.opengauss.yml stop

# 再次启动
docker compose -f docker-compose.opengauss.yml start

# 停止并删除容器（数据在 volume 里会保留）
docker compose -f docker-compose.opengauss.yml down

# 修改密码：编辑 docker-compose.opengauss.yml 中的 GS_PASSWORD，然后重新创建容器
docker compose -f docker-compose.opengauss.yml up -d --force-recreate
```

---

## 六、不想用 Docker 的替代方式

- **WSL2**：在 WSL2 里装 Linux（如 Ubuntu），再按 [官方安装文档](https://docs.opengauss.org/zh/docs/latest/installation_guide/installation_overview.html) 在 Linux 中安装 OpenGauss。
- **虚拟机**：在 VirtualBox/VMware 中安装 openEuler 或 CentOS，再在虚拟机内安装 OpenGauss。

当前仓库中的 `docker-compose.opengauss.yml` 已配置好数据卷，重启容器后数据会保留。
