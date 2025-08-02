word='3'
num=float(word)
print(num)
num = int(num)
print(num)

word='00004'
num=float(word)
print(num)
num = int(num)
print(num)

word='-1'
num=float(word)
print(num)
num = int(num)
print(num)

word='0.0'
num=float(word)
print(num)
num = int(num)
print(num)



total = {key: 0 for key in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'float', 'negative', 'positive', 'english', 'korean', 'etc']}
print(total)
total[0]+=1
print(total)

num=-1.0 -1
print(num)

line= '5.0'
result=line.isdigit()
print(result)


line= 'abde'
result=line.isalpha()
print(result)



line= 'ab야de'
result=line.isalpha()
print(result)


line= '안녕하세요'
result=line.isalpha()
print(result)



line= 'abcd1234'
result=line.isalpha()
print(result)

dic=[]
grade='1학년'
name= '지은'
dic=[grade,name]
print(dic)


a= 'abxd\n'
b=a.strip()
print(b)

print(a)


z={1:0,}

for i in range(21):
    print(i)

print(76+62)
print(63*39)
print(107-66)
print(62*86)
print(74%42)
print(42*(4/88))
print(20%(107-66))
print(29*14)
print(5)
print(10)


print(4.7+66)
print(6.3+62)
print((0.7+1.7+2.7+3.7+4.7+5.7+6.7+7.7+8.7+9.7+10.7)/11)
print((76+62+63+39+66+107+62+86+74+42+88)/11)
print((11.3+13.3+16.3)/3)
print((76+62+63+39+66+107+62+86+74+42+88+4+20+29+14+5+10)/17)


print(76*62)
print(63-39)
print(66+107)
print(62%86)
print(74/42)
print(42+(3*88))
print(21%(74/42))
print(29**10)
print(0)
print(14)


