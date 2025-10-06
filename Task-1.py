# Algo LCS
def lcs(a, b):
m = len(a)

n = len(b)
c = [[{'val': 0, 'dir': ''} for i in range(n+1)] for j in range(m+1)]

for i in range(1, m+1):
for j in range(1, n+1):
if a[i-1] == b[j-1]:
c[i][j]['val'] = c[i-1][j-1]['val'] + 1
c[i][j]['dir'] = 'd' # 'd' for diagonal (match)
else:
if c[i-1][j]['val'] >= c[i][j-1]['val']:
c[i][j]['val'] = c[i-1][j]['val']
c[i][j]['dir'] = 'u' # 'u' for up (move upwards)
else:
c[i][j]['val'] = c[i][j-1]['val']
c[i][j]['dir'] = 's' # 's' for left (move sideways)

return c[m][n]['val'], c

def backtrack(c, a, b):
i = len(a)
j = len(b)
lcs_seq = []
while i > 0 and j > 0:
if c[i][j]['dir'] == 'd':
lcs_seq.append(a[i-1])
i -= 1
j -= 1

elif c[i][j]['dir'] == 'u':
i -= 1
else: # 's'
j -= 1
return ''.join(reversed(lcs_seq))

a = ['A','G','C','C','C','T','A','A','G','G','G','C','T','A','C','C','T','A','G','C','T','T']
b = ['G','A','C','A','G','C','C','T','A','C','A','A','G','C','G','T','T','A','G','C','T','T','G']

length, c = lcs(a, b)

print("Cost Matrix (value, direction):")
for row in c:
print([(cell['val'], cell['dir']) for cell in row])

print("\nLength of LCS =", length)
print("LCS =", backtrack(c, a, b))