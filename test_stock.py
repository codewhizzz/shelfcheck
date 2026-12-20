from stock import low_stock

def test_low_stock():
  assert low_stock([("pens", 9), ("tape", 2), ("glue", 3)], 3) == ["tape", "glue"]
