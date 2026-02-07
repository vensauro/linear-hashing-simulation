from chain_struct import ChainStruct
from linear_hash import linear_hash


class CollectionStruct:
  """
  max_load_factor = a
  chain_count = m
  candidate_page = N
  """
  def __init__(self, max_load_factor: float = 0.8, chain_count: int = 2, size_per_page: int = 2):
    self.level = 0
    self.candidate_page = 0
    self.max_load_factor = max_load_factor
    self.init_chain_count = chain_count
    self.size_per_page = size_per_page
    self.chains = [ChainStruct(size_per_page) for _ in range(self.init_chain_count)]

  def get_count_chains(self) -> int:
    return len(self.chains)

  def get_count_chains_to_current_level(self):
    return 2 ** (self.level + 1)

  def get_count_pages(self) -> int:
    return sum([chain.get_count_pages() for chain in self.chains])

  def get_size(self) -> int:
    return sum([chain.get_size() for chain in self.chains])

  def get_count(self) -> int:
    return sum([chain.get_count() for chain in self.chains])

  def get_load_factor(self) -> float:
    return self.get_count() / self.get_size()

  def get_page_factor(self) -> float:
    return self.get_count() / self.get_count_chains()

  def has_key(self, key: int):
    return self.chains[self.get_hash(key)].has_key(key)

  def is_on_transition_level(self):
    return self.get_count_chains() > self.get_count_chains_to_current_level()

  def get_hash(self, element):
    result = linear_hash(
        element,
        self.level,
        self.init_chain_count
      )

    if result >= self.candidate_page or not self.is_on_transition_level():
      return result

    return linear_hash(
        element,
        self.level + 1,
        self.init_chain_count
      )


  def add(self, element, is_safe: bool = True):
    index = self.get_hash(element)
    self.chains[index].add(element)
    while self.get_load_factor() > self.max_load_factor and is_safe:
      self.use_candidate_page()
    return True

  def use_candidate_page(self):
    popped_chain = self.chains[self.candidate_page]
    self.chains[self.candidate_page] = ChainStruct(self.size_per_page)
    self.chains.append(ChainStruct(self.size_per_page))
    if self.candidate_page + 1 >= self.get_count_chains_to_current_level():
      self.candidate_page = 0
      self.level += 1
    else:
      self.candidate_page += 1
    for _ in popped_chain.get_elements():
      self.add(_, False)
    return True

  def print(self):
    for _ in range(len(self.chains)):
      print(_, list(self.chains[_].get_elements()))

  def __str__(self):
    strs = [f"{index}:\n {chain:>14}" for index, chain in enumerate(self.chains)]
    return "\n".join(strs)
