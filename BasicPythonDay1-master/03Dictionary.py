scores = {'j':1200,'b':5000,'a':4500}
scores['a']=500

print(scores)
print(scores['a'])

#เพิ่มสมาชิก
scores['r']=3000
print(scores)


#สร้าง Dictionaryว่าง

points ={}

#เพิ่มค้่า
points['misa' ]= 10.2
points['misb' ]= 10.3
points['misv' ] = 10.1

print(points)

#loop อ่านสมาชิก dictionary ออกมา

for k,v in scores.items():
    print(k,v)
    


