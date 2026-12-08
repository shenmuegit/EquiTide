# EquiTide

**BTC / ETH 量化研究、历史回测与前向模拟。**

EquiTide 为每轮因子实验预登记参数和评估标准，保存数据版本与成本后回测结果，并用 Binance 现货公开报价跟踪固定策略的虚拟资金表现。

**[在线监控台](https://equitide-monitor.shenmuegm.chatgpt.site/)** · [快速开始](#快速开始) · [研究流程](#研究流程) · [仓库结构](#仓库结构)

## 快速开始

监控台的「策略研究」展示同一回测区间、同一初始本金下的净收益、最大回撤和三档成本结果。「模拟盘」展示 N01–N10 冻结策略的净值、持仓、虚拟成交和观察进度。

### 在本地运行历史分析

本地启动需要 Git 和 Docker Compose。以下命令适用于 Linux。

```bash
git clone https://github.com/shenmuegit/EquiTide.git
cd EquiTide
docker compose up -d --build
```

| 入口 | 用途 |
| --- | --- |
| [历史建仓分析](http://127.0.0.1:5178/) | 按北京时间选取历史建仓时点，查看当时的策略判断（M1）及随后 24 小时的基准回放（B0） |
| [API 文档](http://127.0.0.1:8000/docs) | 提交研究和回测，查询数据覆盖、任务状态及结果 |
| [本地监控页](http://127.0.0.1:5178/monitor.html) | 使用公开数据源查看研究和模拟盘记录 |

Compose 启动 Web、FastAPI 和 PostgreSQL。任务在独立进程执行，任务记录写入 PostgreSQL，行情和计算产物存放在 `data/`。端口可通过 `USDT_QUANT_PORT` 和 `USDT_QUANT_API_PORT` 调整。提交历史分析需先[准备覆盖所选时点的数据](#行情与复现)。

## 研究流程

1. **登记配置。** 在回测前固定信号规则、参数、资金权重、数据区间和通过标准。登记簿按完整配置查重，并为每个参数或权重变体保留记录。
2. **按时间验证。** 使用滚动或扩展窗口检验样本外表现。模型仅用当时可得的训练数据拟合，并剔除跨窗重叠或尚未成熟的标签。报告保留各窗口结果，并用连续样本外净值计算整体回撤。
3. **检验参数与成本。** 比较相邻参数，并测试 1×、2×、3× 成本情景。各实验披露手续费、价差、滑点和成交量相关冲击的口径。永续及空头研究另按适用范围记录资金费、借币和保证金约束。
4. **保存结果。** 每轮在 `research/experiments/<UTC轮次>/` 保留配置、数据来源与哈希、`report.json`、中文结论和复现命令。盈利、亏损及受阻的尝试均留档。

历史报告中的 `passed` 表示该配置满足当轮历史筛选条件。反复用于选策略的历史区间仍属于研究样本，前向表现从账户启动时起独立评估。[定时研究流程](research/automation/README.md) · [回测报告示例](research/experiments/20261012T035429Z/result.md)

## 前向模拟

N01–N10 按选定的历史通过榜冻结，每组从 **2,000 USDT** 虚拟资金起步，独立记录 1×、2×、3× 成本情景。信号取已闭合的 UTC 日线，虚拟成交使用当轮收到的买卖报价。停机期间保留观察缺口，恢复后从上次有效账本继续。

验证目标为 **180 天，分为六个连续的 30 天窗口**。研究和模拟盘各有独立的定时任务。监控台的账户净值和采样回撤以已保存的报价观察为准。[冻结计划](research/paper10/top10/plan.json) · [模拟盘运行与重放](research/paper10/README.md) · [监控数据说明](research/monitor/README.md)

## 仓库结构

| 路径 | 职责 |
| --- | --- |
| [`src/usdt_quant/`](src/usdt_quant/) | 行情采集与标准化、因子研究、NautilusTrader 回测、FastAPI 和任务进程 |
| [`research/automation/`](research/automation/) | 策略登记、查重与定时研究约定 |
| [`research/experiments/`](research/experiments/) | 可追溯的策略配置、回测报告及复现证据 |
| [`research/paper10/`](research/paper10/) | 冻结的前向模拟计划、账户账本、执行及重放 |
| [`research/monitor/`](research/monitor/) · [`web/`](web/) | 监控快照、公开监控台和本地分析界面 |
| [`checks/`](checks/) | 数据、回测、账户、登记及前端检查 |
| [`freqtrade_trial/`](freqtrade_trial/) | 基于 Freqtrade 的 BTC/USDT 15 分钟策略实验 |

## 本地开发

本地开发使用 Python 3.12、uv 和 Node.js 24。后端依赖由 `uv.lock` 固定，前端使用 React、TypeScript 和 Vite。

```bash
uv sync --locked --python 3.12
uv run --locked python checks/data.py
uv run --locked python checks/backtest.py
uv run --locked python checks/research.py
python3 checks/strategy_registry.py
npm --prefix web ci
npm --prefix web run build
```

### 行情与复现

历史采集支持 Binance 和 OKX 的 BTC、ETH。以下示例获取 Binance BTC 研究数据，包含起点并排除终点。

```bash
uv run --locked python -m usdt_quant.data history --exchange binance --base BTC \
  --start 2026-07-18T00:00:00Z --end 2026-09-16T00:00:00Z
```

使用 Compose 时，可将上述命令的 `uv run --locked python` 换成 `docker compose exec api python`。原始响应、标准化 Parquet 和覆盖报告分别存放在 `data/raw/`、`data/normalized/` 和 `data/coverage/`。提交历史分析前，可在 API 的 `GET /api/coverage` 查看可用数据版本及缺口。

用 `uv run --locked python -m usdt_quant.data import-okx --help` 查看 OKX 离线导入选项。复现历史回测时，使用原报告指定的数据版本、参数文件和命令。

下面的命令用保存的报价和账本离线核验 N01–N10 的首轮观察。[首轮观察报告](research/paper10/top10/observations/20261206T054925275557Z/result.md)

```bash
python3 research/paper10/run.py --reproduce 20261206T054925275557Z
```

手动启动 API 前，设置 `DATABASE_URL` 指向 PostgreSQL。可选的 `USDT_QUANT_DATA_ROOT` 默认为项目下的 `data/`。

```bash
uv run --locked uvicorn usdt_quant.api:app --host 127.0.0.1 --port 8000
```

复现 Freqtrade 实验时，单独运行 `git submodule update --init Freqtrade`。

## 能力边界

本仓库面向研究、回测和虚拟资金模拟。模拟盘使用 Binance 公开行情，真实订单执行、交易所账户级费用和保证金处置仍待独立验证。历史盘口、结算标记价等字段缺失时，以对应数据版本的覆盖报告和实验限制为准。[策略与因子设计](usdt_quant_strategy_factor_research.md) · [工程验收记录](docs/superpowers/plans/2026-09-16-usdt-project-build.md)

代码和研究证据统一维护在 `main`。定时任务的工作目录与并发约定分别见 [AGENTS.md](AGENTS.md) 和[研究任务约定](research/automation/task.md)。
