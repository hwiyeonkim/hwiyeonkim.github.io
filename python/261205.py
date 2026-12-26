# print("Hello World")
# print("이샘", "코딩", "전문", "학원")
# print("코딩세계에", "오신걸", "환영합니다")
# print("이샘", "학원",sep="코딩전문")
# print("이샘코딩학원",end="!!")
# print('안녕하세요',end="")
# print("안녕하세요",end='')
# print("\", \'는 따옴표의 대체 기호입니다.")
# print("\\n은 줄바꿈의 대체 기호입니다.")
# print("따옴표는 "역할"이 같아요")
# print('따옴표는 "역할'이 같아요")
# apple = "사과"
# print(apple,1,"상자",sep="++")
# print("이샘",end="")
# print("코딩",end="")
# print("학원",end="!")
# month = 10
# my_score = 'A'
# myScore = 'B'
# 1st = "이샘"
# print(type(month))
# num1 = 10
# print(num1, type(num1))
# num2 = 3.14
# print(num2, type(num2))
# m_str = "안녕하세요"
# print(m_str, type(m_str))
# print(1+1, type(1+1))
# print(0.3+2.04, type(0.3+2.04))
# print(1+2.3, type(1+2.3))
# print('"이샘코딩학원"')
# print(1,2,3,sep="+",end="=6")
# print(f">{'abc':5s}<")
# print(f">{3.141592:6.2f}<")
# print("48 > %d %o" % (48,48),end="")
# print("48 > %x %c" % (48,48))
# print("%c %c" % (65,0x41))
# print("%c %c" % (66,0x03D5))
# print("%f %e" % (0.132, 0.132))
# print("48 > {0} {1:o}".format(48,48))
# print("48 > {0:c} {1:c}".format(48,48))
# print("{0:c} {1:c}".format(65,0x41))
# print("{0:c} {1:c}".format(66,0x03D5))
# print("{0:f} {1:e}".format(0.132,0.132))
# number = 48
# hexA=0x41
# coding="코딩"
# print(f"48 > {number} {number:o}")
# print(f"48 > {number:x} {number:c}")
# print(f"{hexA} {hexA:c}")
# print(f"{hexA} {hexA:c}")
# print(f"{0.132} {0.132:e}")
# print(f"이샘{coding}학원")
# r = 5
# pi = 3.14
# print('넓이는 %d * %d * %.2f = %.1f'%(r,r,pi,r*r*pi))
# print('넓이는 {0} * {0} * {1} = {2}'.format(r,pi,r*r*pi))
# print(f'넓이는 {r} * {r} * {pi} = {r*r*pi}')
# golden_ratio = 1.61804
# print(f'소수 첫째자리까지 출력 : {golden_ratio:.1f}')
# print(f'소수 둘째자리까지 출력 : {golden_ratio:.2f}')
# print(f'소수 셋째자리까지 출력 : {golden_ratio:.3f}')
# print(f'소수 넷째자리까지 출력 : {golden_ratio:.4f}')
# passwd = input("비밀번호 : ")
# print(input("id : "),"입력")
# print(type(passwd))
# print(int("30000"),int(50.0),int(True))
# print(float("3.14"),float(5),float(False))
# print(str(5),str(1.23),str(True))
# nickname = input("닉네임을 입력하세요 : ")
# print(f"환영합니다 {nickname}님!")
# num = float(input("실수를 입력하세요 : "))
# print(f"{num*10:.4f}")
# num1 = int(input("첫번째 숫자를 입력하세요 : "))
# num2 = int(input("두번째 숫자를 입력하세요 : "))
# num3 = int(input("세번째 숫자를 입력하세요 : "))
# print(f"총합은 {num1+num2+num3}")
# r = int(input("반지름을 입력하세요 : "))
# pi = 3.14
# print(f"원의 넓이는 {r*r*pi}")
# print(f"원의 둘레길이는 {2*r*pi:.2f}")
# top = int(input("윗변을 입력하세요 : "))
# bottom = int(input("밑변을 입력하세요 : "))
# height = int(input("높이를 입력하세요 : "))
# area = float((top+bottom)*height)/2
# print(f"사다리꼴의 넓이는 {area}")
# id = input("아이디 : ")
# passwd = input("비밀번호 : ")
# output = '당신의 아이디는 "' + id + '"이며, 비밀번호는 "' + passwd + '"입니다.'
# print(output)
# word = "문자열과 인덱스"
# print(word[0])
# print(word[3])
# print(word[5])
# # print(word[-1])
# str = input("문자열을 입력하세요 : ")
# output = str[1::2]
# print(output)
# id = input("주민번호를 입력하세요(-포함):")
# b_date = id[2:6]
# print(b_date)
# code = "타파에벅서이썬스나짱만스"
# decode = code[11]+code[0]+code[3]+code[7]+code[2]+code[4]+code[10]+code[8]
# print(decode)
# song = """동해불과 백두산이 마르고 닳도록
# 하느님이 보우하사 우리나라 만세.
# 무궁화 삼천리 화려 강산
# 대한 사람, 대한으로 길이 보전하세."""
# print(song[33:35])
# print(song[68:70],"\n")
# print(song[:49],song[34],song[50:],sep="")
# poison = '이 파이썬 문장에는 독이 있어!'
# print("독" in poison)
# print("약" not in poison)
# print("연산자" in "연" + "산자")
# beans = """강낭콩 옆 빈 콩깍지는 완두콩 깐 빈 콩깍지고 완두콩 옆
# 빈 콩깍지는 강낭콩 깐 빈 콩깍지다."""
# print(f"첫번째 완두콩은 {beans.find("완두콩")}번째에 있습니다.")
# print(f"두번째 완두콩은 {beans.rfind("완두콩")}번째에 있습니다.")
# print(beans[beans.find("완두콩"):beans.find("고")])
# print(beans[beans.rfind("강낭콩"):beans.rfind("다")])
# email = input("이메일을 입력해주세요 : ")
# print(f"이 이메일의 아이디는 {email[:email.find("@")]}입니다.")
# phone = input("전화번호 입력 : ")
# p1, p2, p3 = phone.split("-")
# print(p1)
# print(p2)
# print(p3)
# file = input("파일명을 입력해주세요 : ")
# print(f"{file} 파일을 {file.replace("jpg", "png")} 파일로 변경했습니다.")
# hello = "Hello, Python! Hello, String!"
# print(hello.upper())
# print(hello.lower())
# name = input("영화 제목을 입력하세요 : ")
# year = input("개봉 년도를 입력하세요 : ")
# actor = input("주연 배우를 입력하세요 : ")
# str = "{}은(는) {}년에 개봉한 {} 주연의 영화입니다.".format(name, year, actor)
# print(str)
# id = input("아이디를 입력해주세요(6글자 이상) : ")
# encode_id = id[:3] + "*" * (len(id) - 3)
# print(f"암호화된 아이디 : {encode_id}")
# num = int(input("숫자를 입력해주세요 : "))
# print(num + 50)
# print(num - 50)
# print(num * 50)
# print(f"{num / 50:.3f}")
# w1 = 3
# w2 = 4
# h = 5
# print(f"사다리꼴의 넓이는 ({w1} + {w2}) * {h} / 2 = {(w1 + w2) * h / 2}")
# num = int(input("숫자를 입력해주세요 : "))
# print(num // 4)
# print(num % 4)
# print(num ** 4)
# weight = int(input("몸무게(kg)을 입력하세요 : "))
# height = float(input("키(m)를 입력하세요 : "))
# bmi = weight / (height ** 2)
# print(f"BMI 지수는 {bmi:.2f}")
# wallet = 1000
# price = int(input("물건의 가격을 입력해주세요 : "))
# wallet -= price
# obak = wallet // 500
# wallet %= 500
# bak = wallet // 100
# wallet %= 100
# osip = wallet // 50
# wallet %= 50
# sip = wallet // 10
# print(f"500원 {obak}개")
# print(f"100원 {bak}개")
# print(f"50원 {osip}개")
# print(f"10원 {sip}개")
# num = int(input("다섯 자리 숫자를 입력합니다 : "))
# num1 = num % 10
# num10 = (num % 100) // 10
# num100 = (num % 1000) // 100
# num1000 = (num % 10000) // 1000
# num10000 = num // 10000
# print(f"만의 자리 : {num10000}")
# print(f"천의 자리 : {num1000}")
# print(f"백의 자리 : {num100}")
# print(f"십의 자리 : {num10}")
# print(f"일의 자리 : {num1}")
# nums = input("숫자 3개를 입력해주세요 : ")
# num1, num2, num3 = nums.split(" ")
# num = 100
# num -= int(num1)
# num -= int(num2)
# num -= int(num3)
# print(num)
# bbiyak = "삐약"
# count = int(input("숫자를 입력해주세요 : "))
# bbiyak *= count
# print(bbiyak)
# num = 1357
# rest = num
# rest %= 10
# num //= 10
# print(rest)
# rest = num
# rest %= 10
# num //= 10
# print(rest)
# rest = num
# rest %= 10
# num //= 10
# print(rest)
# print(num)
# nums = input("숫자 5개를 입력해주세요 : ")
# num1, num2, num3, num4, num5 = nums.split(" ")
# total = num1 + num2 + num3 + num4 + num5
# total /= 5
# print(f"{total:.3f}")
# strings = input("문자열을 입력해주세요 : ").split(" ")
# string = strings[0]
# result = string[0].upper()
# result += string[1:].lower()
# result += " "
# string = strings[1]
# result += string[0].upper()
# result += string[1:].lower()
# print(result)
# num1 = int(input("숫자를 입력해주세요 : "))
# print(f"{num1 < 100}")
# num2 = int(input("숫자를 입력해주세요 : "))
# result = 30 < num2 < 60
# print(result)
# num = int(input("숫자를 입력해주세요 : "))
# check = num == 0 or num == 10 or num == 100
# print(check)
# num = int(input("숫자를 입력해주세요 : "))
# check = num != 0 and (num % 2 == 1 or num % 8 == 0)
# print(check)
# num = int(input("숫자를 입력해주세요 : "))
# if num % 2 == 0:
#     print(f'{num}은(는) 짝수입니다.')
# temp = int(input("현재 온도를 입력해주세요 : "))
# print("날씨 상태 : ",end="")
# if temp < 25:
#     print("시원한 날씨")
# if 25 <= temp < 30:
#     print("따뜻한 날씨")
# if temp > 30:
#     print("더운 날씨")
# string = input("문자열을 입력하세요 : ")
# if " " in string:
#     print("공백이 포함되어 있습니다.")
# if " " not in string:
#     print("공백이 포함되어 있지 않습니다.")
# age = int(input("나이를 입력해주세요 : "))
# if age >= 15:
#     print("15세 관람가")
# if age >= 12:
#     print("12세 관람가")
# print("전체 관람가")
# key = input("방향키를 입력해주세요 (w/a/s/d) : ")
# if key == 'w':
#     print("위 방향키를 입력하셨습니다.")
# elif key == 'a':
#     print("좌 방향키를 입력하셨습니다.")
# elif key == 's':
#     print("아래 방향키를 입력하셨습니다.")
# elif key == 'd':
#     print("우 방향키를 입력하셨습니다.")
# else:
#     print("잘못 입력하셨습니다.")
# num = int(input("숫자를 입력해주세요 : "))
# if num == 0:
#     print("number은 0입니다.")
# elif num > 0:
#     print("number은 양수입니다.")
# else:
#     print("number은 음수입니다.")
# if num % 2 == 0:
#     print("number은 짝수입니다.")
# else:
#     print("number은 홀수입니다.")
# number = int (input("숫자를 입력해주세요.\n"))
# if 10 <= number < 100:
#     print("두자리 숫자입니다.")
# else:
#     print("두자리 숫자가 아닙니다.")
# num = int(input("숫자를 입력해주세요 : "))
# if num % 3 == 0:
#     print("이 숫자는 3의 배수입니다.")
#     if num % 2 == 0:
#         print("이 숫자는 6의 배수입니다.")
#     if num % 9 == 0:
#         print("이 숫자는 9의 배수입니다.")
# alpha = input("알파벳을 입력해주세요 : ")
# if 'a' <= alpha <= 'z':
#     print("소문자입니다.")
# elif 'A' <= alpha <= 'Z':
#     print("대문자입니다.")
# num = int(input("숫자를 입력해주세요.(0~100) : "))
# if 45 <= num <= 55:
#     print("Perfect!!")
# elif 35 <= num <= 65:
#     print("Excellent!!")
# else:
#     print("Good!!")
# year = int(input("연도를 입력해주세요\n"))
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print("윤년입니다.")
# else:
#     print("윤년이 아닙니다.")
# num1 = int(input("첫번째 숫자를 입력해주세요 : "))
# num2 = int(input("두번째 숫자를 입력해주세요 : "))
# num3 = int(input("세번째 숫자를 입력해주세요 : "))
# if num1 > num2:
#     temp = num1
#     num1 = num2
#     num2 = temp # num1 <= num2
# if num2 > num3:
#     temp = num2
#     num2 = num3
#     num3 = temp # num2 <= num3
# if num1 > num2:
#     temp = num1
#     num1 = num2
#     num2 = temp # num1 <= num2    num1 <= num2 <= num3
# print(f"{num1} {num2} {num3}")
# if num1 + 1 == num2 and num2 +1 == num3:
#     print("스트레이트!")
# else:
#     print("X")
# i = 0
# while i < 5:
#     print("파이썬")
#     i += 1
# i = 0
# sum = 0
# while i < 10:
#     i += 1
#     sum += i
# print(sum)
# i = 5
# while i <= 200:
#     print(i, end=' ')
#     i += 5
# print(' ')
# i = 5
# while i <= 200:
#     print(i, end=' ')
#     if i % 25 == 0:
#         print(' ')
#     i += 5
# number = 1
# multi = 1
# while True:
#     multi *= number
#     if multi >= 5000:
#         break
#     number += 1
# print(f"number : {number}")
# print(f"multi : {multi}")
# i = 0
# while i < 49:
#     i += 1
#     if i % 3 == 0 or i % 5 == 0:
#         continue
#     print(i, end=' ')
# num1 = int(input("숫자1 : "))
# num2 = int(input("숫자2 : "))
# if num1 > num2:
#     temp = num1
#     num1 = num2
#     num2 = num1
# while True:
#     num1 += 1
#     if num1 == num2:
#         break
#     print(f"{num1**2}",end=' ')
string = input("문장을 입력해주세요 : ")
print("바뀐 문장 : ",end='')
i = 0
while i < len(string):
    if i % 2 == 0:
        print(string[i],end='')
    else:
        print("■",end='')
    i += 1
print('')