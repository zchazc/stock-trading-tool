# Stock Trading Tool

面向协作开发的金融交易工具集，使用 [uv](https://docs.astral.sh/uv/) 管理 Python 环境与依赖。当前主要依赖：

- **rqalpha** — 量化回测框架（事件驱动，支持股票/期货回测），目前回测功能主要基于它实现
- **rqdatac** — Ricequant 数据服务 SDK
- **ta-lib** — 技术指标计算库（RSI、MACD 等）

## 环境要求

- Python **3.14**+（由 `.python-version` 锁定，uv 会自动安装对应版本）
- [uv](https://docs.astral.sh/uv/getting-started/installation/)（PyCharm 用户同样建议本机安装 uv）
- Windows / macOS / Linux 均可；当前项目在 Windows 下开发
- ta-lib 的较新版本 wheel 已捆绑 TA-Lib C 库二进制，通常无需单独安装 C 库；如安装失败请参考 [ta-lib 官方文档](https://ta-lib.github.io/ta-lib-python/)

## 目录结构

```
stock-trading-tool/
├── .idea/
│   └── runConfigurations/      # PyCharm 预置运行配置（见下文"预置运行配置"）
├── data_bundle/                # rqalpha 金融数据目录（本地缓存，已加入 .gitignore）
│   └── bundle/                 # download-bundle / update-bundle 的实际数据存放位置
├── examples/                   # 初始示例交易策略
│   ├── data_source/            # 自定义数据源示例（读取 CSV）
│   ├── extend_api/             # 扩展 API 示例
│   ├── buy_and_hold.py         # 买入持有
│   ├── golden_cross.py         # 均线金叉策略
│   ├── macd.py                 # MACD 策略
│   ├── rsi.py                  # RSI 策略（config.yml 当前默认策略）
│   ├── turtle.py               # 海龟交易策略
│   ├── pair_trading.py         # 期货配对交易
│   ├── IF_macd.py              # 股指期货 MACD 策略
│   ├── subscribe_event.py      # 事件订阅（on_trade 等）示例
│   ├── test_pt.py              # 组合测试样例
│   ├── run_code_demo.py        # 以源代码字符串方式启动回测
│   ├── run_file_demo.py        # 以 run_file 方式启动回测
│   └── run_func_demo.py        # 以 run_func 方式启动回测
├── src/
│   └── stock_trading_tool/
│       └── __init__.py         # uv 项目入口（[project.scripts]）：读取 config.yml 并运行其中策略
├── config.yml                  # rqalpha 运行配置（回测参数、数据路径、默认策略等）
├── pyproject.toml              # 项目与依赖定义（含 [project.scripts] 入口）
├── uv.lock                     # 依赖锁定文件，提交到仓库以保证团队环境一致
└── .python-version             # Python 版本（3.14）
```

## Getting Started：仅使用 uv

1. **安装 uv**（已安装可跳过）：

   ```bash
   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. **克隆项目并同步依赖**（uv 会自动创建 `.venv` 并按 `uv.lock` 安装精确版本）：

   ```bash
   git clone <仓库地址>
   cd stock-trading-tool
   uv sync
   ```

3. **首次下载数据**（仅需一次，`data_bundle/` 不入库）：

   ```bash
   uv run rqalpha download-bundle -d data_bundle
   ```

   > 若跳过此步直接运行回测，会因数据缺失而报错；后续使用无需再手动下载。

4. **日常运行回测**（务必在项目根目录执行，`rqalpha run` 会读取当前目录的 `config.yml`）：

   ```bash
   uv run stock-trading-tool        # 项目入口：读取 config.yml 并运行 base.strategy_file 指定的策略
   ```

   等价于 `uv run rqalpha run`；也可以临时切换策略运行：

   ```bash
   uv run rqalpha run -f examples/macd.py
   ```

5. **保持数据新鲜**（可选，建议定期执行）：

   ```bash
   uv run rqalpha update-bundle -d data_bundle   # 增量更新
   uv run rqalpha check-bundle -d data_bundle    # 校验数据完整性
   ```

## Getting Started：PyCharm + uv

> 建议 PyCharm 2024.2 及以上版本，已内置对 uv 的原生支持。

1. **克隆项目并用 PyCharm 打开**（File → Open，选择项目根目录）。

2. **配置解释器**：PyCharm 会识别 `pyproject.toml` 并提示配置解释器，选择 **uv** 作为包管理器：

   - 已有本机 `.venv`（执行过 `uv sync`）：File → Settings → Project → Python Interpreter → Add Interpreter → **Existing**，指向项目下的 `.venv`；
   - 全新克隆：选择 **uv** 方式新建虚拟环境，PyCharm 会调用 uv 自动完成 `uv sync`。

3. **使用预置运行配置**：项目已预设 4 个常用命令，在右上角运行配置下拉框中直接选择后点击运行即可：

   | 运行配置 | 实际命令 | 用途 |
   |---|---|---|
   | `rqalpha-run` | `rqalpha run` | 读取 `config.yml` 并运行回测 |
   | `rqalpha-download-data` | `rqalpha download-bundle -d data_bundle` | 下载数据 bundle |
   | `rqalpha-update-data` | `rqalpha update-bundle -d data_bundle` | 增量更新数据 bundle |
   | `rqalpha-check-data` | `rqalpha check-bundle -d data_bundle` | 校验数据 bundle |

4. **首次运行前**：先执行一次 `rqalpha-download-data`，之后日常直接运行 `rqalpha-run` 即可。

5. **添加依赖**：推荐统一用 uv 管理（Settings → Python Interpreter → packages 的 `+` 号会走 uv，或直接在终端执行 `uv add <package>`），修改后 `pyproject.toml` 与 `uv.lock` 一并提交。

> 以上预置运行配置来自仓库中的 `.idea/runConfigurations/` 目录，PyCharm 打开项目时会自动识别导入，无需手动创建。

## 数据说明（data_bundle）

- `data_bundle/bundle` 是 rqalpha 官方源下载的金融历史数据（日行情等），是回测的数据基础；
- 路径在 `config.yml` 的 `base.data_bundle_path` 中指定，也与预置数据命令的 `-d data_bundle` 参数对应；
- 该目录已加入 `.gitignore`，**新克隆仓库后必须先执行一次下载**才能回测；
- `config.yml` 中虽有 `auto_update_bundle: true` 配置项，但当前 rqalpha 6.5.1 版本并未实现该功能，数据需要手动 `update-bundle` 保持新鲜。

## 配置说明（config.yml）

常用配置项（完整项见文件内注释及 [RQAlpha 文档](https://rqalpha.readthedocs.io/zh_CN/stable/intro/run_algorithm.html)）：

| 配置项 | 当前值 | 说明 |
|---|---|---|
| `base.strategy_file` | `examples/rsi.py` | 回测运行的策略文件，改这里即可切换策略 |
| `base.data_bundle_path` | `data_bundle/bundle` | 数据 bundle 路径 |
| `base.start_date` / `end_date` | `2015-06-01` / `2050-01-01` | 回测起止日期 |
| `base.frequency` | `1d` | 回测频率（日线） |
| `base.accounts.stock` | `10000` | 股票账户初始资金 |
| `base.run_type` | `b` | 运行类型：`b` 回测 / `p` 模拟 / `r` 实盘 |

## 示例策略（examples/）

`examples/` 提供了一批可直接运行的入门策略，修改 `config.yml` 中的 `base.strategy_file`（或 `rqalpha run -f examples/macd.py`）即可切换运行：

- **rsi.py** — RSI 超买超卖高抛低吸（当前默认策略）
- **macd.py** / **golden_cross.py** — MACD 信号 / 均线金叉趋势策略
- **buy_and_hold.py** — 买入持有基准
- **turtle.py** — 海龟交易法则
- **pair_trading.py** — 白银/黄金期货配对交易
- **IF_macd.py** — 股指期货 MACD 策略
- **subscribe_event.py** — 事件订阅（成交回报等）示例
- **run_code_demo.py / run_file_demo.py / run_func_demo.py** — 演示以代码、文件、函数三种方式程序化启动回测
- **data_source/** — 接入外部 CSV 数据源示例
- **extend_api/** — 扩展策略 API 示例

## 协作开发约定

1. Python 版本、依赖一律通过 uv 管理：改依赖用 `uv add` / `uv remove`，**提交 `pyproject.toml` 与 `uv.lock`**；
2. 不要将 `.venv/`、`data_bundle/` 提交到仓库；
3. 新策略放入 `examples/`（或约定的新策略目录），并在本 README 或 `config.yml` 注释中说明用途；
4. 涉及回测参数调整（如起止日期、初始资金）请同步更新 `config.yml` 并在提交说明中注明。
