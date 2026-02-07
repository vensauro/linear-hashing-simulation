class PageStruct:
  def __init__(self, size: int):
    self.boxes = []
    self.max_size = size

  def get_count(self) -> int:
    return len(self.boxes)

  def get_elements(self):
    return self.boxes

  def add(self, element):
    if len(self.boxes) >= self.max_size:
      return False
    self.boxes.append(element)
    return True

  def has_key(self, key: int):
    try:
      return True, self.boxes.index(key) + 1
    except ValueError:
        return False, len(self.boxes)

  def __str__(self):
    return str(self.boxes)

class ChainStruct:
  def __init__(self, size: int = 2):
    self.size = size
    self.pages = [PageStruct(size)]

  def get_count_pages(self) -> int:
    return len(self.pages)

  def get_count(self) -> int:
    return self.get_size() + (self.get_last_page().get_count() - self.size)

  def get_size(self) -> int:
    return len(self.pages) * self.size

  def get_last_page(self) -> PageStruct:
    return self.pages[-1]

  def get_elements(self):
    return (element for page in self.pages for element in page.get_elements())

  def add(self, element):
    if not self.get_last_page().add(element):
      self.pages.append(PageStruct(self.size))
      self.get_last_page().add(element)

    return True

  def has_key(self, key: int):
    result = next((index for index, item in enumerate(self.get_elements()) if item == key), None)
    return (False, self.get_count()) if result is None else (True, result + 1)

  def print(self):
    for page_index in range(len(self.pages)):
      print(page_index, self.pages[page_index].get_elements())

  def __str__(self):
    strs = [f"{index} -> {page.get_elements()}" for index, page in enumerate(self.pages, start=1)]
    return "\n".join(strs)

  def __format__(self, spec):
    strs = []
    for index, page in enumerate(self.pages, start=1):
      s_value = f"{index} -> {page.get_elements()}"
      strs.append(format(s_value, spec))

    return "\n".join(strs)
