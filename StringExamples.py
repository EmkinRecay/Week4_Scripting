url="https://www.milligazete.com.tr/arsiv/2021-07-"
arr=[]

def write_Date(arr):
  for i in range(1,31,1):
    if(i<10):
      arr.append(url+'0'+str(i))
    else:
      arr.append(url+str(i))

write_Date(arr)

print(arr)
print(len(arr))
print("----------------------------------------")

A=["13:50 Irak, Suriye, Libya, Filistin… Yetmedi mi? Ey ümmet şu mübarek Ramazan günü uyan artık!",
"13:15 Terörist İsrail saldırdı, İran misilleme yapıyor! Şikarçi: ABD ve İsrail'e yardım eden herhangi bir üs, İran tarafından hedef alınacaktır",
"13:02 Orduya takviye yapıyorlar! Soykırımcı İsrail 20 bin yedek askeri göreve çağırdı",
"12:52 İsrail ve İran operasyon isimlerini açıkladı! Aslan ve Hayber'in Savaşı",
"12:16 ABD ve İsrail İran'a saldırdı! Netanyahu'dan ilk açıklama",
"11:42 İsrail ve ABD İran'ı vurdu! Hamaney nereye götürüldü?",
"11:12 Hem saldırganlar, hem korkaklar! Terörist İsrail, Lübnan sınırına askeri birlik konuşlandırdı",
"11:05 THY'den kritik İran kararı: Uçuşlar hakkında açıklama",
"10:49 Engelli ve eski hükümlüler için hibe desteği başvuruları başladı",
"10:30 Terörist İsrail İran'a saldırdı! Azizi: 'İsrail saldırılarına misilleme yapacağız'",
"10:18 Yol geçen hanı olduk! Edirne ve Kırklareli'nde 11 düzensiz göçmen yakalandı",
"10:00 MGM haritayı güncelledi: Kar ve sağanak yağış geri dönüyor!"]

def takeTimeOut1(arr):
  for i in arr:
    k1=(i.split(" "))
    w1=""
    for word in range(len(k1)):
      if word == 0:
        pass
      else:
        #print(k1[word])
        if(k1[word] == "THY'den"):
          w1+="Saudi Arabia Airlines"+" "
        else:
          w1+=k1[word]+" "
    print(w1)
    # Hoca bu yöntemi kullanmamızı istemedi, farklı bir yol ile yapmamızı istedi.
    #print(k1[1:])
    #print(k1)
    #print(len(k1))

takeTimeOut1(A)
print("----------------------------------------")

def takeTimeOut2(arr):
  for i in arr:
    k2=(i.split(" "))
    w2=""
    for wo in range(len(k2)):
      if wo == 0:
        pass
      else:
        w2+= k2[wo]+" "
        w2 = w2.replace("THY'den","Katar'dan")
    print(w2)

takeTimeOut2(A)
print("----------------------------------------")