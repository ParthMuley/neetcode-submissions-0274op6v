from collections import defaultdict, deque
from typing import List


class Solution:

  def foreignDictionary(self, words: List[str]) -> str:
    # 1. Initialize graph and indegree only for characters present in words
    adj = defaultdict(set)
    indegree = {char: 0 for word in words for char in word}

    # 2. Build edges from adjacent word pairs
    for j in range(len(words) - 1):
      w1, w2 = words[j], words[j + 1]
      min_len = min(len(w1), len(w2))

      # Edge case: w1 is a longer prefix of w2 (e.g., "abc", "ab") -> invalid
      if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
        return ""

      for i in range(min_len):
        if w1[i] != w2[i]:
          # Use a set to avoid duplicate edges incrementing indegree twice
          if w2[i] not in adj[w1[i]]:
            adj[w1[i]].add(w2[i])
            indegree[w2[i]] += 1
          break

    # 3. Kahn's Algorithm (BFS)
    topo = []
    queue = deque([char for char, deg in indegree.items() if deg == 0])

    while queue:
      node = queue.popleft()
      topo.append(node)

      for neighbor in adj[node]:
        indegree[neighbor] -= 1
        if indegree[neighbor] == 0:
          queue.append(neighbor)

    # 4. If we couldn't order all unique characters, there is a cycle
    if len(topo) != len(indegree):
      return ""

    return "".join(topo)
