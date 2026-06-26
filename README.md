# PyTest-X

一个适合练手的 Python 自动化测试小项目，包含：

- API 自动化测试
- UI 自动化测试
- 简单的本地电商靶场服务
- `allure` 测试报告

项目当前已经可以直接执行 `pytest` 并跑通全部用例。

## 项目结构

```text
PyTest-X/
|-- common/                 # 公共封装：配置、日志、请求、页面对象
|-- config/                 # 环境配置
|-- shop_app/               # 本地被测商城服务
|-- scripts/                # 常用 PowerShell 脚本
|-- testcases/
|   |-- api/                # API 测试
|   `-- ui/                 # UI 测试
|-- .gitignore              # Git 忽略规则
|-- conftest.py             # pytest 公共配置
|-- pytest.ini              # pytest 运行配置
`-- requirements.txt        # 依赖列表
```

## 环境要求

- Python 3.10 或 3.11，推荐 64 位版本
- `pip`
- Google Chrome 或 Playwright Chromium

推荐原因：

- 项目 CI 使用的是 Python 3.10
- 某些 Windows 32 位 Python 环境下，`playwright` 相关依赖可能安装失败

## 1. 安装依赖

建议先创建虚拟环境。

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

如果你只想先跑 API 测试，浏览器安装这一步可以稍后再做。

## 2. 启动被测服务

项目里的 UI 和 API 测试都依赖本地商城服务。

```powershell
python -m uvicorn shop_app.main:app --host 127.0.0.1 --port 8000
```

启动成功后，可访问：

- 首页: `http://127.0.0.1:8000/`
- 商品接口: `http://127.0.0.1:8000/api/products`

## 3. 运行测试

除了直接执行 `pytest`，你也可以使用项目内置脚本：

```powershell
.\scripts\dev.ps1 -Action help
```

### 运行全部测试

```powershell
pytest
```

### 只跑 API 测试

```powershell
pytest testcases/api
```

### 只跑 UI 测试

```powershell
pytest testcases/ui
```

### 只跑单条 UI 用例

```powershell
pytest testcases/ui/test_shop_ui.py -k test_add_to_cart_flow
```

## 4. 常用脚本

### 启动服务

```powershell
.\scripts\dev.ps1 -Action server
```

### 跑全部测试

```powershell
.\scripts\dev.ps1 -Action test
```

### 跑 API 测试

```powershell
.\scripts\dev.ps1 -Action test-api
```

### 跑 UI 测试

```powershell
.\scripts\dev.ps1 -Action test-ui
```

### 可视化观看 UI 自动化过程

```powershell
.\scripts\dev.ps1 -Action ui-live
```

默认会以较慢速度执行，方便观察页面跳转和点击过程。你也可以自定义速度：

```powershell
.\scripts\dev.ps1 -Action ui-live -SlowMo 3000
```

### 可视化观看全部 UI 用例

```powershell
.\scripts\dev.ps1 -Action ui-live-all
```

同样支持自定义速度：

```powershell
.\scripts\dev.ps1 -Action ui-live-all -SlowMo 2500
```

### 跑单条用例

```powershell
.\scripts\dev.ps1 -Action one -TestPath testcases/ui/test_shop_ui.py -Keyword test_add_to_cart_flow
```

### 打开 Allure 报告

```powershell
.\scripts\dev.ps1 -Action allure
```

## 5. 查看 Allure 报告

`pytest.ini` 已经配置了 `allure` 结果输出目录：

```text
reports/temp_json
```

执行完测试后，可生成并打开本地报告：

```powershell
allure serve reports/temp_json
```

如果你本机还没有安装 Allure Commandline，可以先装：

- 官网: [https://allurereport.org/](https://allurereport.org/)

## 6. Jenkins 集成

项目已经新增 Jenkins 流水线文件：[Jenkinsfile](Jenkinsfile)。

当前默认方案是：`Jenkins + Docker Agent + Allure`。

### 推荐前置条件

- 如果使用本文的本地 `docker-compose` 方案，不需要提前安装 Jenkins Controller
- Jenkins 节点可使用 Docker
- Jenkins 节点已安装 Java
- Jenkins 节点已安装 Docker，并且 Jenkins 运行账号有 Docker 权限
- Jenkins 已安装以下插件：
- `Pipeline`
- `Git`
- `JUnit`
- `Docker Pipeline`
- `Allure Jenkins Plugin`

### 为什么推荐 Docker Agent

- 避免 Jenkins 节点缺少 Playwright 浏览器依赖
- 降低不同机器之间的环境差异
- 更容易复用到测试、预发等环境

### 当前流水线使用的镜像

[`Jenkinsfile`](Jenkinsfile) 默认使用：

```text
mcr.microsoft.com/playwright/python:v1.42.0-jammy
```

这个镜像适合跑当前项目的 Playwright UI 测试。

### 本地快速搭建 Jenkins

项目已经提供本地 Jenkins 容器化部署文件：

- [`jenkins/docker-compose.yml`](jenkins/docker-compose.yml)
- [`jenkins/Dockerfile`](jenkins/Dockerfile)
- [`jenkins/plugins.txt`](jenkins/plugins.txt)

#### 启动 Jenkins

在项目根目录执行：

```powershell
cd jenkins
docker compose up -d --build
```

如果你在 Windows 上运行，请先确认 Docker Desktop 当前使用的是 `Linux containers` 模式。

启动完成后，打开：

```text
http://localhost:8080
```

#### 获取初始管理员密码

```powershell
docker exec -it pytestx-jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

#### 这套本地方案做了什么

- 自动启动 Jenkins 容器
- 容器内安装 Docker CLI
- 挂载宿主机 Docker Socket，供 Jenkins 调用 Docker Agent

#### 建议安装插件

为了跑通本项目流水线，建议在 Jenkins 的 `Manage Jenkins -> Plugins` 安装：

- `workflow-aggregator`
- `git`
- `junit`
- `docker-workflow`
- `allure-jenkins-plugin`

#### 停止 Jenkins

```powershell
cd jenkins
docker compose down
```

如果你还想保留 Jenkins 数据卷，不需要额外处理；如果你想彻底清理：

```powershell
cd jenkins
docker compose down -v
```

### 流水线能力

- 自动拉取代码
- 创建虚拟环境并安装依赖
- 启动本地商城服务
- 执行 `pytest`
- 归档 `reports/` 和 `logs/`
- 发布 JUnit 结果
- 生成 Allure 报告

### Jenkins 中如何配置

#### 1. 安装 Jenkins 插件

进入 `Manage Jenkins -> Plugins`，确认至少安装：

- `Pipeline`
- `Git`
- `JUnit`
- `Docker Pipeline`
- `Allure Jenkins Plugin`

#### 2. 配置 Allure Commandline

进入 `Manage Jenkins -> Tools`：

1. 找到 `Allure Commandline`
2. 点击新增
3. 选择自动安装，或手动指定本机 Allure 安装目录

如果这一步没做，流水线里的 Allure 发布步骤会失败。

#### 3. 确认 Docker 可用

如果你使用本文提供的 `docker-compose` 本地方案，先执行：

```powershell
docker exec -it pytestx-jenkins docker version
```

如果 Jenkins 无法调用 Docker，流水线会在启动容器阶段失败。

#### 4. 新建 Pipeline 任务

1. 在 Jenkins 新建一个 `Pipeline` 任务
2. 配置代码仓库地址
3. 选择 `Pipeline script from SCM`
4. `Script Path` 填写为 `Jenkinsfile`
5. 保存后直接构建

如果你只是本地练习，也可以先把代码推到你自己的 Git 仓库，再让 Jenkins 从这个仓库拉取。

#### 5. 首次构建建议

第一次建议先用参数：

- `RUN_UI=false`

先确认以下内容都正常：

- 容器能启动
- Python 依赖能安装
- 本地商城服务能启动
- API 测试能通过

确认后再把 `RUN_UI` 改成 `true`，执行完整的 API + UI 流水线。

### 可用参数

- `RUN_UI`
  - `true`：执行 API + UI 全部测试
  - `false`：只执行 API 测试
- `PYTHON_BIN`
  - Docker 容器内的 Python 命令
  - 默认值是 `python`
  - 如无特殊需求，不建议修改

### 构建完成后你能看到什么

- Jenkins `Console Output` 里可以看测试日志
- `Test Result` 中可以看 JUnit 用例通过/失败情况
- `Artifacts` 中可以下载 `reports/` 和 `logs/`
- 如果 Allure 插件配置正确，还能直接看到 Allure 报告入口

### 常见 Jenkins 问题

#### 1. `allure` 步骤失败

通常是 Jenkins 没装 `Allure Jenkins Plugin`，或 Jenkins 全局工具里没有配置 Allure Commandline。

#### 2. Docker 容器启动失败

通常是 Jenkins 节点没有 Docker 权限，或 Docker 服务未启动。

#### 3. UI 测试在 Jenkins 上失败，本地却正常

通常是 Jenkins 节点环境不完整，比如：

- 端口被占用
- Docker 权限不足
- 节点资源不足

## 7. 配置说明

运行环境配置位于 [`config/config.yaml`](config/config.yaml)。

当前测试环境默认使用：

- `api_base_url: http://127.0.0.1:8000`
- `ui_base_url: http://127.0.0.1:8000`

如果你修改了服务地址或端口，需要同步更新这里。

## 8. 当前测试覆盖

### API

- 获取商品列表
- 加入购物车并校验购物车内容

### UI

- 打开首页
- 点击加入购物车
- 处理浏览器弹窗
- 进入购物车页面
- 校验商品 ID 和数量

## 9. 常见问题

### 1. `pytest: error: unrecognized arguments: --alluredir`

说明当前环境缺少 `allure-pytest` 插件。

```powershell
pip install allure-pytest==2.13.5
```

### 2. `fixture 'page' not found`

说明当前环境缺少 `pytest-playwright` 插件。

```powershell
pip install pytest-playwright==0.4.4
playwright install chromium
```

### 3. `ModuleNotFoundError: No module named 'common'`

项目根目录已经加入了 [`conftest.py`](conftest.py)，正常情况下直接执行 `pytest` 即可。

如果你是从其他目录启动测试，请先切换到项目根目录：

```powershell
cd d:\Trae\PyTest-X
pytest
```

### 4. `address already in use` 或端口占用

说明 `8000` 端口已经被其他进程占用。

可选处理方式：

- 关闭原有服务后重启
- 保持现有服务运行，只要它就是当前商城服务即可
- 修改启动端口，同时同步修改 [`config/config.yaml`](config/config.yaml)

### 5. Git 里出现大量日志、报告或缓存文件

项目已经补充了 [`.gitignore`](.gitignore)，默认会忽略：

- `.venv/`
- `logs/`
- `reports/`
- `__pycache__/`
- `.pytest_cache/`

如果这些文件已经被 Git 跟踪，需要先手动移出暂存或版本控制。

## 10. 新人建议练习顺序

建议按下面顺序熟悉项目：

1. 先读 [`shop_app/main.py`](shop_app/main.py)
2. 再看 [`common/request_client.py`](common/request_client.py)
3. 然后跑 [`test_shop_api.py`](testcases/api/test_shop_api.py)
4. 最后看 [`base_page.py`](common/base_page.py) 和 [`test_shop_ui.py`](testcases/ui/test_shop_ui.py)

这样能比较快理解这套项目的 API/UI 自动化分层思路。
