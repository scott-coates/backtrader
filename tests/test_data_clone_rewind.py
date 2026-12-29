import pandas as pd

import testcommon  # puts this checkout on sys.path

import backtrader as bt


def fake_bars(index):
    columns = {name: 10.0 for name in ("open", "high", "low", "close", "volume")}
    return pd.DataFrame(columns, index=index)


def test_daily_bars_do_not_cost_5m_bars():
    cerebro = bt.Cerebro(preload=False, runonce=False)
    feed = bt.feeds.PandasData(
        dataname=fake_bars(pd.date_range("2026-12-10 09:30", periods=100, freq="5min")),
        timeframe=bt.TimeFrame.Minutes,
        compression=5,
    )
    cerebro.adddata(feed)
    cerebro.resampledata(feed, timeframe=bt.TimeFrame.Minutes, compression=5, name="5m")
    days = fake_bars(pd.bdate_range(end="2026-12-09", periods=40))
    cerebro.adddata(bt.feeds.PandasData(dataname=days, timeframe=bt.TimeFrame.Days))
    cerebro.addstrategy(bt.Strategy)

    strategy = cerebro.run()[0]

    assert len(strategy.getdatabyname("5m")) == 100
