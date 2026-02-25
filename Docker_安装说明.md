# Windows 安装 Docker Desktop 说明

## 当前状态

已通过 **winget** 在后台执行安装命令，正在下载 Docker Desktop（约 625 MB）：

```powershell
winget install Docker.DockerDesktop --source winget --accept-package-agreements --accept-source-agreements
```

若你看到安装向导或 UAC 提示，请**允许**并完成安装。

---

## 若 winget 安装未完成或失败，可手动安装

### 方式一：官方安装包（推荐）

1. 打开：<https://www.docker.com/products/docker-desktop/>
2. 点击 **Download for Windows**
3. 运行下载的 `Docker Desktop Installer.exe`
4. 安装时勾选 **Use WSL 2 instead of Hyper-V**（推荐）
5. 安装完成后按提示**重启电脑**（若提示需要重启）

### 方式二：Microsoft Store

- 打开 Microsoft Store，搜索 **Docker Desktop** 并安装。

---

## 安装前需满足的条件

### 1. 启用 WSL 2（Docker 推荐后端）

若从未安装过 WSL，请**以管理员身份**打开 PowerShell，执行：

```powershell
wsl --install
```

执行后按提示**重启电脑**。重启后再打开 PowerShell 执行：

```powershell
wsl --update
```

### 2. 硬件与系统

- **系统**：Windows 10 64 位（22H2 及以上）或 Windows 11 64 位
- **内存**：至少 4GB（建议 8GB+）
- **BIOS**：已开启**虚拟化**（Virtualization），一般在 BIOS 的 CPU 或 Security 相关选项中

---

## 安装完成后要做的事

1. **启动 Docker Desktop**  
   从开始菜单打开 **Docker Desktop**。

2. **接受许可协议**  
   首次启动会弹出 Docker 订阅服务协议，点击 **Accept** 继续。

3. **等待引擎就绪**  
   托盘中的 Docker 图标不再转圈、显示为正常状态即表示已就绪。

4. **验证安装**  
   打开 **PowerShell** 或 **CMD**，执行：

   ```powershell
   docker --version
   docker run hello-world
   ```

   若能看到版本号且 `hello-world` 容器运行成功，说明 Docker 已安装并可用。

---

## 安装好 Docker 后启动 OpenGauss

在本项目目录下执行：

```powershell
docker compose -f docker-compose.opengauss.yml up -d
```

连接信息见 **OPENGAUSS_安装说明.md**（主机 `localhost`，端口 `15432`，用户 `gaussdb`，密码 `OpenGauss@123`）。

---

## 拉取镜像失败：无法连接 Docker Hub（registry-1.docker.io）

若出现 **"Unable to find image 'xxx:latest' locally"** 且随后报错 **connectex / connection failed / no HTTPS proxy**，说明本机访问 Docker Hub 超时或不可达（网络限制、防火墙或需代理）。

### 办法一：配置国内镜像加速（推荐）

1. 打开 **Docker Desktop** → 右上角 **设置（齿轮）** → **Docker Engine**。
2. 在 JSON 里为 `registry-mirrors` 增加一个或多个镜像。**注意**：`registry-mirrors` 的值必须是**数组**（用中括号 `[]` 包住多个地址），不能改成大括号 `{}`。例如：

```json
{
  "registry-mirrors": [
    "https://docker.1ms.run",
    "https://docker.xuanyuan.me"
  ],
  "insecure-registries": [],
  "debug": false,
  "experimental": false
}
```

3. 点击 **Apply & restart**，等待 Docker 重启。
4. 再在终端执行：`docker run hello-world` 或 `docker compose -f docker-compose.opengauss.yml up -d`。

其他可选镜像（需自行确认可用性）：
- `https://docker.1ms.run`
- `https://docker.xuanyuan.me`
- 阿里云：需登录 [容器镜像服务](https://cr.console.aliyun.com/) 获取个人加速地址

### 办法二：使用公司/学校代理

若环境必须走 HTTPS 代理才能上网：

1. Docker Desktop → **设置** → **Resources** → **Proxies**。
2. 开启 **Manual proxy configuration**，填写 **Web Server (HTTP)** 和 **Secure Web Server (HTTPS)** 的代理地址与端口。
3. **Apply & restart** 后重试拉取。

### 办法三：检查网络与防火墙

- 暂时关闭 VPN 或换一个网络（如手机热点）试一次。
- 确认本机或公司防火墙未拦截对 `registry-1.docker.io:443` 的访问。

---

## 常见问题

| 现象 | 处理 |
|------|------|
| 提示“WSL 2 需要更新” | 运行 `wsl --update`，必要时重启 |
| 提示“虚拟化未开启” | 进 BIOS 开启 Virtualization / VT-x / AMD-V |
| `docker` 命令找不到 | 关闭并重新打开终端，或重启电脑后再试 |
| 安装需要管理员权限 | 右键 PowerShell → “以管理员身份运行”，再执行安装命令 |
| **Unable to find image locally** + 连接 registry 超时 | 见上文「拉取镜像失败」：配置镜像加速或代理 |

如有报错，把完整错误信息贴出来便于进一步排查。
