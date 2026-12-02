def gene_func():
    yield 10 # Generator value
    yield 20
    yield 30
    
result = gene_func() # Generator Object
print(next(result))
print(next(result))
print(next(result))

# print(next(gene_func()))
# print(next(gene_func()))
# print(next(gene_func()))

print("*"*30)

for i in gene_func():
    print(i)
