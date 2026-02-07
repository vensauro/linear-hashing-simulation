def linear_hash(data: int, level: int = 0, init_pages_count: int = 2) -> int:
  return data % ((2 ** level) * init_pages_count)
