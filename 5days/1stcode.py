dt = "2026/11/16"
print(dt)
a = dt.split("/")
print(a)

s = a[2] + "_" + a[1] + "_" + a[0]

print(s)



#sunset.jpg ==> logo.jpg

s = "sunset.jpg"

a = s.split(".")
print(s)

new_file = "logo." + a[1]

print(new_file)
