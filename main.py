import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
file, = os.listdir('/input')
y = open('/output/' + file[:-2] + 'out', 'w')
rows = open('/input/' + file)
next(rows)
for line in rows:
        x, n = [int(token) for token in line.split()]
        n += 1
        line = rows.read(x * n) + '\n' * n
        start= line.index('S')
        dist = [-(token>'#') for token in line]
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node - n, node + n:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.index('E')], file=y)
