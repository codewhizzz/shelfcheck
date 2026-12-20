def low_stock(items, limit):
  return [name for name, qty in items if qty <= limit]
