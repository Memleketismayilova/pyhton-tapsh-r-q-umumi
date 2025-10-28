# Üçrəqəmli tam ədəd verilir. Soldan birinci rəqəmi silib,Sonra onu sağa əlavə edirik. Alınan ədədi çıxışa verin.
n = int(input("Üçrəqəmli ədədi daxil edin: "))

birinci = n // 100
qalan = n % 100

yeni = qalan * 10 + birinci

print("Nəticə:", yeni)

# üçrəqəmli müsbət tam ədəd verilib. Həmin ədədin başlanğıcına və sonuna 3 rəqəmini yazmaqla yeni ədəd alın.
n = int(input("Üçrəqəmli ədədi daxil edin: "))

yeni = int("3" + str(n) + "3")

print("Yeni ədəd:", yeni)

#üç həqiqi ədəd verilmişdir. Bu ədədlər üçün ədədi ortanı və həndəsi ortanı tapın.
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))

ededi_orta = (a + b + c) / 3

hendesi_orta = (a * b * c) ** (1/3)

print("Ədədi orta:", ededi_orta)
print("Həndəsi orta:", hendesi_orta)

#Həqiqi a,b,c,d,e ədədlərindən ibarət ardıcıllıq verilmişdir. Birinci və axırıncıdan başqa hər bir ədədi öz qonşularının ədədi ortası ilə əvəz edin.
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))
d = float(input("d = "))
e = float(input("e = "))

yeni_b = (a + c) / 2
yeni_c = (b + d) / 2
yeni_d = (c + e) / 2

print("Yeni ardıcıllıq:")
print(a, yeni_b, yeni_c, yeni_d, e)

#Beşrəqəmli natural ədəd verilmişdir. Bu ədədin ilk iki rəqəminin  cəmi ilə  son iki rəqəminin cəmi arasındaki fərqli tapın.
n = input("Beşrəqəmli ədədi daxil edin: ")

ilk_cem = int(n[0]) + int(n[1])
son_cem = int(n[-2]) + int(n[-1])

ferq = abs(ilk_cem - son_cem)

print("Fərq:", ferq)

#beşrəqəmli ədəd verilib. Bu ədədin rəqəmlərinin kvadratları cəmini tapın.
n = input("Beşrəqəmli ədədi daxil edin: ")

cem = 0
for reqem in n:
    cem += int(reqem) ** 2

print("Rəqəmlərin kvadratları cəmi:", cem)

#beşrəqəmli tam ədəd verilib. Bu ədədin rəqəmlərini əks sıra ilə yazmaqla yeni ədəd alın. Məsələn, verilən ədəd 27346-dırsa, nəticədə 64372 ədədi alınmalıdır.
n = input("Beşrəqəmli ədədi daxil edin: ")

ters = n[::-1]

print("Əks sırada:", ters)

#beşrəqəmli müsbət tam ədəd verilib. Bu ədədin yazılışında eyni rəqəmlərin olub-olmadığını müəyyənləşdirmək lazımdır.
n = input("Beşrəqəmli ədədi daxil edin: ")

if len(set(n)) < 5:
    print("Ədəddə təkrar rəqəmlər var")
else:
    print("Bütün rəqəmlər fərqlidir")

#Dördrəqəmli tam ədəd verilib. Bu ədədin yazılışında 3 rəqəminin olub-olmadığını müəyyənləşdirin.
n = input("Dördrəqəmli ədədi daxil edin: ")

if "3" in n:
    print("Ədədin yazılışında 3 rəqəmi var")
else:
    print("Ədədin yazılışında 3 rəqəmi yoxdur")

#Dördrəqəmli tam ədəd verilib. Onun rəqəmlərinin cəminin 2-nin və 3-ün misli olub-olmadığıı müəyyənləşdirin.
n = input("Dördrəqəmli ədədi daxil edin: ")

cem = sum(int(reqem) for reqem in n)

if cem % 2 == 0:
    print("Rəqəmlərin cəmi 2-nin mislidir")
else:
    print("Rəqəmlərin cəmi 2-nin misli deyil")

if cem % 3 == 0:
    print("Rəqəmlərin cəmi 3-ün mislidir")
else:
    print("Rəqəmlərin cəmi 3-ün misli deyil")

#Verilmiş müsbət üçrəqəmli ədədin onluq və yüzlük mərtəbələrində duran rəqəmlərin yerini dəyişin. Məsələn, 123 ədədi verilibsə, 213 alaq.
n = input("Üçrəqəmli ədədi daxil edin: ")

yuzluk = n[0]
onluq  = n[1]
birlik = n[2]

yeni = onluq + yuzluk + birlik

print("Yeni ədəd:", yeni)

#Üçrəqəmli natural ədəd verilmişdir. Onun rəqəmlərinin cəmini və hasilini tapın.
n = input("Üçrəqəmli ədədi daxil edin: ")

cem = sum(int(reqem) for reqem in n)
hasil = 1
for reqem in n:
    hasil *= int(reqem)

print("Rəqəmlərin cəmi:", cem)
print("Rəqəmlərin hasili:", hasil)

#Üçrəqəmli natural ədəd verilmişdir. Onun sağdan sola oxunuşundan alınan ədədin kvadratını tapıb çıxışa verin.
n = input("Üçrəqəmli ədədi daxil edin: ")

ters = int(n[::-1])

kvadrat = ters ** 2

print("Əks sıradakı ədədin kvadratı:", kvadrat)

#Üç həqiqi ədəd verilib. Onlardan mənfi olmayanını kvadrata yüksəldin.
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))

if a >= 0:
    a = a ** 2
if b >= 0:
    b = b ** 2
if c >= 0:
    c = c ** 2

print("Nəticələr:", a, b, c)

#İki həqiqi ədəd verilib. Əgər birinci ədəd ikincidən kiçikdirsə, yaxud ona bərabərdirsə, birinci ədədi sıfırla əvəzləyin, əks halda heçnəyi dəyişməyin.

a = float(input("a = "))
b = float(input("b = "))

if a <= b:
    a = 0

print("Nəticə: a =", a, ", b =", b)

#X,Y,Z həqiqi ədədləri verilib. Əgər Z>=Y>=X olarsa, bu ədədləri ikiqat artırın, əks halda onları mütləq qiymətləri ilə əvəz edin.
X = float(input("X = "))
Y = float(input("Y = "))
Z = float(input("Z = "))

if Z >= Y >= X:
    X *= 2
    Y *= 2
    Z *= 2
else:
    X = abs(X)
    Y = abs(Y)
    Z = abs(Z)

print("Nəticələr: X =", X, ", Y =", Y, ", Z =", Z)
