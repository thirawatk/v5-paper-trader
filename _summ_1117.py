import json

PROBE_PATH = '/root/.hermes/profiles/trader/scripts/_probe_1117.json'


def summarize(probe):
    for ticker, data in probe.items():
        if 'error' in data:
            print(ticker, 'ERR')
            continue
        print(
            f"{ticker}: C {data['close']} ({data['pct']:+}%) prev {data['prev']} "
            f"ATR {data['atr14']} RSI {data['rsi14']} MACDh {data['macd_hist']} "
            f"SMA20 {data['sma20']} SMA50 {data['sma50']} SMA100 {data['sma100']} "
            f"3Mhi {data['hi3m']} 3Mlo {data['lo3m']} vol {data['vol_ratio']}x"
        )
        for bar in data['bars'][-4:]:
            print('   ', bar)


if __name__ == '__main__':
    summarize(json.load(open(PROBE_PATH)))
