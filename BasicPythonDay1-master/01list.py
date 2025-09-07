n =[5,8,13,24,7,16]
name =['c','s','d','s']
mixed = [5,8,13,24,'true','smole']

print(n[1])
#นับจำนวนทัวหมดของ n
print(len(n))
print(n)

#-----------------------------------------------------------------------------------------
#การสร้างตัวปแลแบบว่าง empty list
data = []

#การเพิ่มสมาชิกแบบว่าง
data.append(10)
data.append(15)
data.append(200)

print(data)

#update สมาชิก

data[1] = 12
print(data)

#funcion วน loop สมาชิกทั้งหมด
for a in n:
    print(a)

#loop แล้วหาผลรวม
sum=0
for num in n:
    sum += num
    
    print(sum)
    
