
# set1.union(set2)
set1 = {1, 2, 3}
set2 = {4, 5, 6}

union_sets = set1.union(set2)
# print(union_sets)

# intersection() => devuelve los elementos en común en conjunto
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
intersection_sets = set1.intersection(set2)
# print(intersection_sets)

# difference() => devuelve los elementos que están en el primer set pero no en el segundo
difference = set1.difference(set2)
print(difference)
