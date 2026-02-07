from itertools import product

import random, time

from pprint import pprint

import asyncio
import nest_asyncio

from collection_struct import CollectionStruct


size_pages = [1, 5, 10, 20, 50]
max_load_factors = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]

buckets = [random.sample(range(50 * 1000 * 10) , int(50 * 1000 * 1.2)) for _ in range(10)]
cartesian_sp_to_mlf = list(product(size_pages, max_load_factors))

param_struct_list = [ {'size_page': param[0], 'max_load_factor': param[1] } for param in cartesian_sp_to_mlf]

# pprint(param_struct_list)
def get_enrich_params(entries, param_struct):
  collection_struct = CollectionStruct(
      max_load_factor=param_struct['max_load_factor'],
      size_per_page=param_struct['size_page'],
  )
  start_time = time.time()
  for entry in entries:
    collection_struct.add(entry)
  return {
    **param_struct,
    'load_factor': collection_struct.get_load_factor(),
    'page_factor': collection_struct.get_page_factor(),
    'total_time': (time.time() - start_time),
  }

def get_average_enrich_params(param_struct):
  results = []
  max_number_in_bucket = param_struct['size_page']*1000
  for bucket in buckets:
    results.append(get_enrich_params(bucket[:max_number_in_bucket], param_struct))
    print('#', end='')

  result = {
      **param_struct,
    'load_factor': 0,
    'page_factor': 0,
    'total_time': 0
  }
  for _ in results:
    result['load_factor'] += _['load_factor']
    result['page_factor'] += _['page_factor']
    result['total_time'] += _['total_time']
  return {
      **result,
      'load_factor': result['load_factor'] / 10,
      'page_factor': result['page_factor'] / 10,
      'total_time': result['total_time'] / 10,
  }


nest_asyncio.apply()

enrich_params = []

async def execute_test_case(index_param_struct):
  result = get_average_enrich_params(param_struct_list[index_param_struct])
  print('Test case ' + '#' + str(index_param_struct))
  print(result)
  print('\n')
  enrich_params.append(result)
  return result


async def main():
  print('Started with ' + str(len(param_struct_list)) + ' cases ')
  routines = []
  for index_param_struct in range(len(param_struct_list)):
    routines.append(execute_test_case(index_param_struct))

  await asyncio.gather(*routines)
  # report a message
  print('main done')

asyncio.run(main())
