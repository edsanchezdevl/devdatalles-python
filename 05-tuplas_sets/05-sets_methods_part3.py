
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# .symmetric_difference => devuelve un set con los elementos que están en un set o en el otro pero no en ambos
symmetric_difference = set1.symmetric_difference(set2)
print(symmetric_difference)

# issubset => evalua si un set es un subconjunto de otro
set1 = {1, 2}
set2 = {1, 2, 3, 4}
subset = set1.issubset(set2)
print(subset)

# issuperset => evalua si un set tiene todos los elementos de otro set
super_set = set2.issuperset(set1)
print(super_set)
