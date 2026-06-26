import json

class OrderBookProcessor:
    def __init__(self):
        self.bids = []
        self.asks = []
        self.by_symbol = {}
        self.inconsistencies = []

    def process_json(self, json_string):
        try:
            data = json.loads(json_string)
        except json.JSONDecodeError:
            raise ValueError("Formato JSON inválido")

        marketdata = data.get("marketdata", [])
        for order in marketdata:
            if "preco" not in order or "symbol" not in order or "lado" not in order:
                self.inconsistencies.append(order)
                continue

            symbol = order["symbol"]
            if symbol not in self.by_symbol:
                self.by_symbol[symbol] = {"bids": [], "asks": []}

            if order["lado"] == 1:
                self.bids.append(order)
                self.by_symbol[symbol]["bids"].append(order)
            elif order["lado"] == 2:
                self.asks.append(order)
                self.by_symbol[symbol]["asks"].append(order)

    def get_best_bids(self, limit=5):
        return sorted(self.bids, key=lambda x: x["preco"], reverse=True)[:limit]

    def get_best_asks(self, limit=5):
        return sorted(self.asks, key=lambda x: x["preco"])[:limit]

    def get_worst_bids(self, limit=5):
        return sorted(self.bids, key=lambda x: x["preco"])[:limit]

    def get_worst_asks(self, limit=5):
        return sorted(self.asks, key=lambda x: x["preco"], reverse=True)[:limit]

    def get_best_offer_asset(self):
        if not self.asks: return None
        return min(self.asks, key=lambda x: x["preco"])["symbol"]

    def get_worst_offer_asset(self):
        if not self.asks: return None
        return max(self.asks, key=lambda x: x["preco"])["symbol"]