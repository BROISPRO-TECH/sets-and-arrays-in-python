setx= {'green','blue','violet'}
sety= {'blue','yellow','red'}

print("\n Intersection of two said sets:")
setz= setx.intersection(sety)
print(setz)

setf=setx.difference(sety)
print("\n Union of two said sets:",setf)

setf=setx.union(sety)
print("\n Difference of two said seys(setx-sety)")

setm=sety.symmetric_difference(setx)
print("\n Symmetric difference of two said sets:")