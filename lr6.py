from collections import defaultdict
listt = [{"user": "ann","sum": 120},
         {"user": "bob","sum": 200},
         {"user": "ann","sum": 1000},
         {"invalid": "ex"},
         {"user": "rob","sum": "wrong"}]
res = defaultdict(int)
for i in listt:
    if "user" in i and "sum" in i:
        if isinstance(i["user"], str) and isinstance(i["sum"], (int,float)) :
            user = i["user"]
            summ = i["sum"]
            res[user] += summ
print(res)