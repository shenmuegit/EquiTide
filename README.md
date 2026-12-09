<p align="center">
  <img src="docs/assets/equitide.svg" width="72" height="72" alt="EquiTide 潮汐标识">
</p>

<h1 align="center">EquiTide</h1>

<p align="center"><strong>BTC / ETH 量化研究与前向模拟</strong></p>

<p align="center">
  <a href="https://equitide-monitor.shenmuegm.chatgpt.site/"><strong>在线监控台</strong></a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#研究与证据">研究证据</a>
</p>

EquiTide 记录从策略登记到前向观察的完整过程。历史回测逐窗报告扣除交易成本后的收益和回撤。入选策略冻结参数，用 Binance 现货公开买卖报价和虚拟资金持续观察。

## 快速开始

在线监控台可直接查阅研究排名、成本情景和模拟账户。使用 Git 和 Docker Compose 可在 Linux 本地提交历史分析和回测。

```bash
git clone https://github.com/shenmuegit/EquiTide.git
cd EquiTide
docker compose up -d --build
```

[建仓分析](http://127.0.0.1:5178/) · [API 文档](http://127.0.0.1:8000/docs) · [本地监控页](http://127.0.0.1:5178/monitor.html)

建仓分析按北京时间选取历史时点，展示当时的模型判断（M1）和随后 24 小时的基准回放（B0）。提交前需准备覆盖所选时点的[历史行情](#数据与开发)。

## 项目模块

| 模块 | 内容 |
| --- | --- |
| [策略研究](research/experiments/) | 因子与策略配置、数据来源、收益和回撤、复现命令 |
| [前向模拟](research/paper10/README.md) | N01–N10 冻结策略，每组 2,000 USDT 虚拟本金，独立记账 |
| [只读监控](research/monitor/README.md) | 公开数据源、账户净值、研究排名与运行记录 |
| [本地引擎](src/usdt_quant/) | 行情采集、NautilusTrader 回测、FastAPI 和任务进程 |

## 研究与证据

实验在回测前登记信号、参数、初始权重和通过标准。结果保留样本外逐窗表现、相邻参数对比以及 1×、2×、3× 交易成本测试。报告中的 `passed` 表示满足该轮历史筛选标准。前向表现由模拟账户独立记录。

[研究流程](research/automation/README.md) · [策略与因子设计](usdt_quant_strategy_factor_research.md)

N01–N10 使用已闭合的 UTC 日线决策，按当轮公开报价模拟成交。前向评审覆盖六个连续的 30 天窗口，回撤按实际保存的净值采样计算。

[冻结计划](research/paper10/top10/plan.json) · [账户状态](research/paper10/top10/state.json) · [逐轮观察](research/paper10/top10/observations/)

<details>
<summary><strong>回测示例 · N01 的六个 30 天窗口</strong></summary>

2026 年 3 月 18 日至 9 月 14 日的历史回测。初始本金 2,000 USDT，BTC 占 45%，ETH 占 55%。两币以 15 日收盘通道和指数移动平均线确认入场，BTC 另要求成交额达到前 40 日均额的 1.1 倍。

<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/n01-folds-compact.svg">
  <img src="docs/assets/n01-folds.svg" width="760" alt="N01 在三倍成本下的六个 30 天窗口净收益，依次为 +4.11%、−0.08%、−1.78%、+4.33%、−2.26%、+26.88%。">
</picture>

| 成本情景 | 累计净收益 | 最大回撤 |
| --- | ---: | ---: |
| 1× | +33.61% | 8.84% |
| 2× | +32.91% | 9.02% |
| 3× | +32.21% | 9.20% |

三倍成本下，前 150 天累计收益为 **+4.20%**，最后 30 天为 **+26.88%**。表中回撤按分钟净值采样计算。十组入选配置在这段历史上产生了两条不同的净值路径。

[原始报告](research/experiments/20261012T035429Z/result.md) · [N01 配置](research/experiments/20261012T035429Z/specs/budgetcombo_2026_BTC0.45_ETH0.55_entry0.0075.json)

</details>

## 数据与开发

历史数据采集覆盖 Binance 和 OKX 的 BTC、ETH。以下命令在运行中的 API 容器采集 Binance BTC 指定区间的行情，含起点、排除终点。采集结果和覆盖报告写入 `data/`，可用 `GET /api/coverage` 检查缺口。

```bash
docker compose exec api python -m usdt_quant.data history --exchange binance --base BTC \
  --start 2026-07-18T00:00:00Z --end 2026-09-16T00:00:00Z
```

<details>
<summary><strong>开发命令与离线重放</strong></summary>

后端使用 Python 3.12 和 uv，前端使用 Node.js 24、React 和 TypeScript。

```bash
uv sync --locked --python 3.12
uv run --locked python checks/data.py
uv run --locked python checks/backtest.py
uv run --locked python checks/research.py
python3 checks/strategy_registry.py
npm --prefix web ci
npm --prefix web run build
```

手动启动 API 前设置 PostgreSQL 连接地址 `DATABASE_URL`，再运行 `uv run --locked uvicorn usdt_quant.api:app --host 127.0.0.1 --port 8000`。`USDT_QUANT_DATA_ROOT` 可指定行情与产物目录。Compose 的页面和 API 端口分别由 `USDT_QUANT_PORT`、`USDT_QUANT_API_PORT` 指定。

OKX 离线导入选项见 `uv run --locked python -m usdt_quant.data import-okx --help`。运行 [Freqtrade 指标实验](freqtrade_trial/)前，执行 `git submodule update --init Freqtrade`。

以下命令使用已保存的报价和账本核验 N01–N10 的首轮观察。[首轮报告](research/paper10/top10/observations/20261206T054925275557Z/result.md)

```bash
python3 research/paper10/run.py --reproduce 20261206T054925275557Z
```

</details>

真实订单执行和交易所账户级保证金处置仍待独立验证。[工程验收记录](docs/superpowers/plans/2026-09-16-usdt-project-build.md) · [仓库规则](AGENTS.md)
