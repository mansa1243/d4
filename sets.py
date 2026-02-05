
A = {1, 2, 3, 4,5,6,7,8}

print("Initial Sets")
print("A =", A)

# add()
A.add(7)
print("\nAfter add(7):", A)


# update()
A.update([8, 9])
print("After update([8,9]):", A)

# remove()
A.remove(1)
print("After remove(1):", A)

# discard()
A.discard(100)   # no error
print("After discard(100):", A)


# -------------------------
# pop()
removed = A.pop()
print("After pop(): removed =", removed)
print("A =", A)


# union()
print("\nUnion:", A.union)


# intersection()
print("Intersection:", A.intersection)



# difference()
print("Difference A-B:", A.difference)


# copy()
C = A.copy()
print("\nCopied set C:", C)

# clear()
C.clear()
print("After clear(), C =", C)
