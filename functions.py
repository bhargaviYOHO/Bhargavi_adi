'''def greet():
    print("hello bhargavi")
greet()#2 times greet isthe o/p 2times vasthundhi 
greet()'''

earnings = [650, 0, 920, -100, 1100, 850]
total=0
for e in earnings:
    if e<=0:
        print(f"skiped values{e}")
        continue
    total +=e
    print(f"add {e} in a total {total}")
    if e>2500:
        break
if total>2500:
    print("target reached")
elif total==2500:
    print("exact target met")
else:
    print("target not reached")

    