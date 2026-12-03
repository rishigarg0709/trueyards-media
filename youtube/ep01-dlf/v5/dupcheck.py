import re,collections,sys
s=open(sys.argv[1]).read()
p=s[s.index('PLAN = {'):s.index('ORDER =')]
names=re.findall(r'"(dlf-[a-z0-9-]+)"',p)
c=collections.Counter(names)
print({k:v for k,v in c.items() if v>1}); print(len(c),"unique")
