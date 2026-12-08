<h1 align="center"><img src="docs/assets/equitide.svg" width="960" alt="EquiTide · BTC / ETH 量化研究"></h1>

<p align="center">
  <strong><a href="https://equitide-monitor.shenmuegm.chatgpt.site/">在线监控台 ↗</a></strong> ·
  <a href="#回测示例">回测示例</a> ·
  <a href="#本地运行">本地运行</a>
</p>

EquiTide 研究 BTC 和 ETH 策略在支付交易成本后的收益与回撤。每轮实验先登记信号规则与参数，再按时间窗口回测。入选配置随后使用 Binance 现货买卖报价和虚拟资金进行[前向模拟](#前向模拟)。

## 回测示例

**N01** 的初始资金为 2,000 USDT，BTC 占 45%，ETH 占 55%。两币均以 15 日收盘通道和指数移动平均线（EMA）确认入场，BTC 另要求成交额达到前 40 日均额的 1.1 倍。以下为 2026 年 3 月 18 日至 9 月 14 日的样本外回测。

<p>
  <picture>
    <source media="(max-width: 600px)" srcset="docs/assets/n01-folds-compact.svg">
    <img src="docs/assets/n01-folds.svg" width="760" alt="N01 历史回测的六个 30 天窗口。三倍成本下依次为 +4.11%、−0.08%、−1.78%、+4.33%、−2.26%、+26.88%。">
  </picture>
</p>

| 成本情景 | 累计净收益 | 最大回撤 |
| --- | ---: | ---: |
| 1× | +33.61% | 8.84% |
| 2× | +32.91% | 9.02% |
| 3× | +32.21% | 9.20% |

三倍成本下，前 150 天累计收益为 **+4.20%**，最后 30 天为 **+26.88%**。表中回撤按连续的分钟净值采样计算。同一段历史中，十个入选配置只产生了两条不同的净值曲线。[原始报告与逐窗结果](research/experiments/20261012T035429Z/result.md) · [N01 完整配置](research/experiments/20261012T035429Z/specs/budgetcombo_2026_BTC0.45_ETH0.55_entry0.0075.json)

## 前向模拟

N01–N10 自 2026 年 12 月 6 日起分别建账，每个主账户初始 **2,000 USDT**，并行记录两倍、三倍成本情景。策略在 UTC 日线收盘后计算信号，按观察当时的 Binance 公开报价模拟成交。账本跨轮累计现金、币数、手续费和盈亏，采样中断会留下时间缺口。

监控台「模拟盘」显示实际观察时长、持仓和净值，回撤按保存的报价观察点计算。前向评审目标为六个连续的 30 天窗口。[冻结计划](research/paper10/top10/plan.json) · [当前账户状态](research/paper10/top10/state.json) · [逐轮账本](research/paper10/top10/observations/)

用下面的命令离线重放首轮观察，核对原始报价、虚拟成交与期末余额。[首轮观察报告](research/paper10/top10/observations/20261206T054925275557Z/result.md)

```bash
python3 research/paper10/run.py --reproduce 20261206T054925275557Z
```

## 本地运行

在装有 Git 和 Docker Compose 的 Linux 环境中启动本地分析页面、FastAPI 和 PostgreSQL。

```bash
git clone https://github.com/shenmuegit/EquiTide.git
cd EquiTide
docker compose up -d --build
```

| 本地入口 | 用途 |
| --- | --- |
| [历史建仓分析](http://127.0.0.1:5178/) | 选择北京时间的历史建仓时点，查看当时的模型判断（M1）和随后 24 小时的基准回放（B0） |
| [只读监控页](http://127.0.0.1:5178/monitor.html) | 浏览公开研究排名、模拟盘账本和运行记录 |
| [API 文档](http://127.0.0.1:8000/docs) | 查询数据覆盖、提交研究或回测、读取任务报告 |

历史建仓分析需要覆盖所选时点的行情文件。以下示例在 API 容器内采集 Binance BTC 历史数据，时间区间含起点、排除终点。完成后可用 `GET /api/coverage` 检查缺口。

```bash
docker compose exec api python -m usdt_quant.data history --exchange binance --base BTC \
  --start 2026-07-18T00:00:00Z --end 2026-09-16T00:00:00Z
```

<details>
<summary><strong>本地开发与检查</strong></summary>

后端使用 Python 3.12 和 uv，前端使用 Node.js 24、React、TypeScript 和 Vite。

```bash
uv sync --locked --python 3.12
uv run --locked python checks/data.py
uv run --locked python checks/backtest.py
uv run --locked python checks/research.py
python3 checks/strategy_registry.py
npm --prefix web ci
npm --prefix web run build
```

手动启动 API 前设置 PostgreSQL 连接地址 `DATABASE_URL`，然后运行 `uv run --locked uvicorn usdt_quant.api:app --host 127.0.0.1 --port 8000`。任务记录写入 PostgreSQL。行情与计算产物保存在 `data/`，可通过 `USDT_QUANT_DATA_ROOT` 指定其他位置。Compose 的页面与 API 端口分别由 `USDT_QUANT_PORT`、`USDT_QUANT_API_PORT` 指定。

历史采集支持 Binance 和 OKX 的 BTC、ETH。OKX 离线导入选项见 `uv run --locked python -m usdt_quant.data import-okx --help`。运行 [Freqtrade 指标实验](freqtrade_trial/)前，先执行 `git submodule update --init Freqtrade`。

</details>

## 研究与证据

每个参数和权重组合先登记，再按时间顺序验证，并与相邻参数及三档成本情景比较。每轮都保存数据来源、逐窗结果和通过或淘汰的理由。报告中的 `passed` 表示满足当轮历史筛选标准。历史区间被多次用于研究时，独立验证依赖之后采集的前向记录。

| 要查的内容 | 仓库入口 |
| --- | --- |
| 因子定义、行情覆盖与执行假设 | [策略与因子设计](usdt_quant_strategy_factor_research.md) · [采集与回测代码](src/usdt_quant/) |
| 参数如何登记、结果如何判定 | [研究约定](research/automation/task.md) · [历轮实验](research/experiments/) |
| 虚拟成交如何计费、账本如何重放 | [模拟盘说明](research/paper10/README.md) |
| 网页取数、刷新和校验方式 | [监控说明](research/monitor/README.md) · [前端实现](web/) |

系统已覆盖历史研究和虚拟资金模拟，真实订单执行及交易所账户级保证金处置仍待独立验证。代码和研究证据统一维护在 `main`。[工程验收记录](docs/superpowers/plans/2026-09-16-usdt-project-build.md) · [仓库规则](AGENTS.md)
