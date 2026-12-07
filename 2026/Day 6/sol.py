'''
857-685,1168,730
1381-568,398
1080-83,1668,1293
249-961,764,1114
735-167
1110-17,1211
1278-448,905
'''

with open('input.txt') as f:
    rules = f.read().strip().splitlines()


dict_rules = {}
for rule in rules:
    key, value = rule.split('-')
    dict_rules[key] = value.split(',')

# print(dict_rules.keys())

adj_matrix = [[0 for r in dict_rules.keys()] for c in dict_rules.keys()]

print(adj_matrix[:2][:2])