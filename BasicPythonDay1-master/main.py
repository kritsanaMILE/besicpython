#import  ทังหมดทุก fuctionใน Modules
#import numbers

#import  บาง fuctionใน Modules
#from numbers import factorial,fibonacci

#import ทุก fuctionใน 
#from numbers import*

#import และ เปลี่ยนชื่อ fuction  (alias)
from numbers import factorial as fa ,fibonacci as fi

#เรีนยกใช้งาน
#print(numbers.factorial(5))
#print(numbers.fibonacci(1005))

print(fa(5))
print(fi(1005))
