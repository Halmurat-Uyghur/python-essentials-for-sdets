class OutOfStockError(Exception):
    """Raised when an order asks for more units than a product has in stock."""

    def __init__(self, sku: str, requested: int, available: int) -> None:
        super().__init__(f"{sku}: requested {requested} but only {available} in stock")
        self.sku = sku
        self.requested = requested
        self.available = available
