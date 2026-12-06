准备阶段真实失败：prepare 在完整 bootstrap 完成前启动，context 尚不存在；capture_inputs 已保存真实公共数据包后，读取上一轮不存在的 first-fold contract 失败。未 reserve、未计算策略、未推进账户。恢复只读取已有成功数据包，不重复 GET/账户或策略执行；保留原退出码和日志。
