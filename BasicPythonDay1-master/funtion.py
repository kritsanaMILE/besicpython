#create funtion no return
def hello(name):
    print(f"hello{name}")
    
#create funtion  return    
def area(width,heigth):
    total = width * heigth
    return total
    
#เรียบใฃ้งาน funtion
hello("mie")

#เรียบใฃ้งาน aread
print(area(5,8))
print(area(55,18))


#funcion แบบมีค่าเริ่มต้น
def show_infi(name="",salary=0.00,lang="not define"):
    print(f"Name:{name}")
    print(f"Salary:{salary}")
    print(f"Lang:{lang}")
    
    
    show_infi()