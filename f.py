#6
# son=[1,5,87,8,4,6,2]

# def yigindi(son1)->int:
#      b=0
#      for i in son1 :
#         b=b+i
#      return b

# print(yigindi(son))

#7
# matn="salom dunyo"
# def uzunlik(h) :
#     f=len(h)
#     return f

# print(uzunlik(matn))
#8
# son1=int(input("son kiriting: "))
# def faktorial(son):
#     h=1
#     for i in range(1,son+1):
#         h=h*i
#     return h
    
    
# print(faktorial(son1))
#9
# son1=int(input("son kiriting: "))
#10
# sonlar=[1,5,7,8,45,12,46,54]
# def juft(n):
#     yangi=[]
#     for h in n:
#         if h%2==0 :
#             yangi.append(h)
#     return yangi

# print(juft(sonlar))    
#11
# matn=input("soz kiriting: ")
# def palindrom(soz):
#     if soz==soz[::-1]:
#         return "Palindrom "
#     else:
#         return "Palindrom emas"
          
# print(palindrom(matn))
#12
# son1=int(input("son kiriting: "))
# son2=int(input("son kiriting: "))
# def daraja(son,darajasi):
#     natija=son**darajasi
#     return natija

# print(daraja(son1,son2))
#13
# ismlar=["carvajal","ramos","pepe","marselo"]
# def ism(katta_harf)->str:
#     yangi=[]
#     for i in katta_harf:
#         yangi.append(i.capitalize())
#     return yangi

# print(ism(ismlar))
#14
# sonlar=[1,5,47,8,6,4,3,8,9,75]
# def eng_katta(son):
#     eng=max(son)
#     return eng
    
# print(eng_katta(sonlar))
#15
# sonlar=[1,2,2,4,5,7,7,8,8,6,3,2,2]
# def unikal(son):
#     yangi=[]
#     for i in son:
#         if i not in yangi:
#             yangi.append(i)
#         else:
#             continue
#     return yangi
    
# print(unikal(sonlar))
#16
# matn="salom mening ismim Dilshod"
# def le_n(soz)->str:
#     n=soz.split()
#     m=len(n)
#     return m

# print(le_n(matn))
#17
# royxat=[1,7,5,4,8,9,6,2,3,5]
# def ortacha(son):
#     son1=0
#     uzunlik=len(son)
#     for i in son:
#         son1=son1+i
#         ortacha1=son1/uzunlik
#     return ortacha1
    
# print(ortacha(royxat))
#18
# matn1="lorem ipsum dollor lalalalalalalala  "
# matn2="tututututututututututututututuut tututututu"
# def birlashtirish(matn,matn3):
#     n=matn+matn3   
#     return n

# print(birlashtirish(matn1,matn2))
#19
# royxat=[1,-546,-1,4,5,-7,4156,421,523,43,]
# def musbat(son):
#     yangi=[]
#     for i in son:
#         if i<=0:
#             continue
#         else:
#             yangi.append(i)
#     return yangi
# print(musbat(royxat))
#20
# son=int(input("Son kiriting: "))
# def yigindi(sonlar):
#     h=0
#     for i in range(1,sonlar):
#         h=h+i
#     return h
# print(yigindi(son))
#21

#22
# royxat1=[1,4,7,5,45,65]
# royxat2=[1,5,3,6,9,8,7,87,41,23,20,0]
# def kesishma(royxat,royxatt)->int:
#     yangi=[]
#     for i in royxat:
#             if i in royxatt:
#                 yangi.append(i)
#     return yangi

# print(kesishma(royxat1,royxat2))
#23
# son=int(input("Son kiriting: "))
# def tub_son(son):
#     if son<0:
#         print("togri son kiriting")
#     elif son==1:
#         print("Ikkalasiga ham togri kelmaydi")
#     else:
#         for n in range(2,son):
#             if son%n==0:
#                 return "Tub emas"
#             else:
#                 continue
#         else:
#             return "Tub son"

# print(tub_son(son))
# ism=(input("Ismingiz:"))
# baholar={"Ona tili":5,"matematika":4,"Informatika":5,"Biologiya":4,"Geografiya":5,"Adabiyot":3}
# def ortacha_baho(baho):
#     n=baho.values()
#     fan=len(baho)
#     b=0
#     for i in n:
#         b=b+i
#         ortacha=b/fan
#     return ortacha

# print(ortacha_baho(baholar))


son=[1,5,7,8,4,6,9,2,45,44,54]
uzunlik=len(son)
for i in range(uzunlik):
    for n in range(uzunlik+1):
        if son[i]>son[n]:
            son[i],son[n]=son[n],son[i]
        print(son)