#Day1 practice-------------------
print(-7//2) # Quotient =-4 [-3.5 ki Floor value : -4] : Divisor * quotient + remainder = Dividend > 2*(-4) + Remiander = -7 
                #:> Remainder = -7+8 = 1.
def f():
    pass #Pass bhai tune nhi pdhaya abhi tak muje, so no idea. But muje lagat hai ki ye syd NONE print krega, bczo return nahi hai.
print(f()) 

#Day2 List ------------------
a = [1, 2, 3]
a.append([4])
print(a, len(a)) #a=[1, 2, 3, [4]] and len(a) = 4

a = [1, 2, 3]
a.extend("hi")
print(a) #[1, 2, 3, "hi"]

a = [5, 3, 8]
print(a.sort()); #sort -> sort() sorts the orignal list which is in a and retuns NONE. So, output here is NONE
print(a) #[3, 5, 8]

a = [10, 20, 30, 20]
a.remove(20)
print(a) #Ab dikat ye hai ki 20 two times arha. So im not sure ki koi ek hatega, ya dono 20 hategy, ya first wala 20 or last. 
# but indexing 0 se hoti hai, isliey syd phle wala hatega. : [10, 30, 20]

a = [1, 2, 3, 4, 5]
print(a[-2:], a[1:-1], a[10:]) #[3, 2, 1] [2, 1] Third wala syd error aygega, bcoz len(a)=5, but we are looking for 10th element?


####################################################################
print("Slicing with list")
a =       [10, 20, 30, 40, 50]
#index =   0,  1,  2,  3,  4
#neg =     -5, -4, -3, -2, -1

print(a[-3:]) # start -3, Stop = Default till end. Step : +1 >> [30, 40, 50]
print(a[:-2]) # start = Default from zero, Stop =-2 index -1 = -3. Step = +1 >> [10, 20, 30]
print(a[-4:-1]) #start =-4, stop -1-1=-2, step = +1 >> [20, 30, 40]
print(a[3:100]) #start = 3, stop = 100-1=99, step =+1 >> But 99 index is not there  and slicing don't give error.
                # Therefore jaha tak list hogi vha tak dedo. >> [40, 50]