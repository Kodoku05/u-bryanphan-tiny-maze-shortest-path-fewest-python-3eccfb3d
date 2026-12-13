
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
size, = os.listdir('/input')
y = open('/output/' + size[:-2] + 'out', 'w')
rows = open('/input/' + size)
next(rows)
for line in rows:
        x, n = [int(token) for token in line.split()]
        n += 1
        line = rows.read(x * n) + '\n' * n
        dist = [-(token>'#') for token in line]
        start = line.find('S')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node - n, node + n:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find('E')], file = y)