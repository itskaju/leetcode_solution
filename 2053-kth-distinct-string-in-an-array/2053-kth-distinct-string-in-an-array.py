from collections import Counter
from typing import List


class Solution:

  def kthDistinct(self, arr: List[str], k: int) -> str:
    freq = Counter(arr)

    for word in arr:
      if freq[word] == 1:
        k -= 1
        if k == 0:
          return word

    return ""
