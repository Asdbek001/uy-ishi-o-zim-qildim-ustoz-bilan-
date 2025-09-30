#1.Ichma-ich funksiyadan foydalangan holda, xabar chiqaradigan funksiya yozing.
def ichma_ich(n):
    def ich():
        print(n)
    ich()

ism = "Asadbek privet👋!"
ichma_ich(ism)
#2.Lambda funksiyasi yordamida uchburchak yuzasini hisoblash formulasini yozing.
a = int (input("Uchburchakning 1-tomonini kiriting: "))
b = int (input("Uchburchakning 2-tomonini kiriting: "))
c = int (input("Uchburchakning 3-tomonini kiriting: "))

perimetir = lambda a,b,c:(a+b+c)/2
g = perimetir(a, b, c)

s = lambda a,b,c,g: (g*(g-a)*(g-b)*(g-c))**0.5
print(s(a,b,c,g))
#3.Lambda va filter() yordamida ro‘yxatdagi manfiy sonlarni olib tashlang. 
a = int (input("Sonni kiriting: "))
sonlar = [12, -7, 5, 64, -14, 0, 23, -3, 45,-66, 36, 65,-45, 23,]
musbat_sonlar = list(filter(lambda x: x >= 0, sonlar))
print("Musbat sonlar:", musbat_sonlar)
#4.Lambda va map() yordamida harflarni katta harfga o‘tkazadigan funksiya yozing. 
def katta_hrflar(matn):
    return matn.upper()
print(katta_hrflar("salom dunyo mening asadbek! asadbek privet👋!"))
#5.Lambda va sorted() yordamida ism uzunligi bo‘yicha ro‘yxatni tartiblang.
print("Ustoz sorted() mavzusini o'tmagan ekanmiz tez orada o'tsak qilib qo'yaman afsus😢!😜😎 ")
