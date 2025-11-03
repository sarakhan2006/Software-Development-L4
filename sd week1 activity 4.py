userheight=(0)
userheight=input("userheight:cm ")
userheight=int(userheight)
neighbourheight1= input("neighbourheight1:cm ")
neighbourheight2= input("neighbourheight2:cm ")
neighbourheight1=int(neighbourheight1)
neighbourheight2=int(neighbourheight2)
x=userheight+neighbourheight1+neighbourheight2
x=x/3
print(str(x)+"cm")
i=x/2.54
print(str(i)+"inches")
i=x*0.394
print(str(i)+"inches")