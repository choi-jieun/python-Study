print(7/2)
print(7//2 )#3 #몫
print(7%2) #1 나머지
print(3**4) #81











###############딕셔너리(사전): 대응관계 표현을 위한 자료형.##################
dictionary={'name': 'jieun', 'university':'sookmyung'}
 #key에 해당하는 value값 얻기
print(dictionary['name'])
print(dictionary['university'])
 
print(dictionary.get('name'))
print(dictionary.get('home')) #None
print(dictionary.get('home', "키값없음")) #none대신 "키값없음"출력

 # key값 존재 유무 확인
print('name' in dictionary) #True
print('5' in dictionary)

 #딕셔너리 수정
dictionary={'name': 'jieun', 'university':'sookmyung'}
dictionary['name']= 'jaemin'
dictionary['university'] = 'seoul university'
dictionary['gender']= 'man' #추가
print(dictionary)

 #딕셔너리 삭제
del dictionary['gender']
print(dictionary)

 #key값들만 출력 (리스트형태)
print(dictionary.keys())
 #value값들만 출력 (리스트형태)
print(dictionary.values())
 #key,value쌍으로출력(리스트형태)
print(dictionary.items())

 #다 지우기
dictionary.clear()
print(dictionary)

#######################튜플#####################333
t1= (1,2,3)
print(t1[0])







##################내장함수#################

print(abs(-8)) #절댓값함수

dictionary= [1,2,3]
print(all(dictionary)) #모두 참이면 True를 리턴.

dictionary= [0,False,3]
print(any(dictionary)) #하나라도 참이면 True를 리턴.
dictionary= [0,False,0]
print(any(dictionary)) # 다 거짓이면 False를 리턴.

print(chr(98)) #숫자에 해당하는 유니코드 문자 리턴

print(ord('b')) #문자에 해당하는 유니코드 숫자 리턴

print(dir([1,2,3])) #해당 자료형에 쓸 수 있는 함수들 리턴.(리스트형태)

print(divmod(7,3)) #몫과 나머지를 리턴(튜플형태) #division

a=3
print(id(a))
print(id(3)) #객체의 고유값 반환.같은 객체인지 확인할 때 사용

print(len([1,2,3]))
print(len((1,2,3)))
print(len('abcdef')) #6  #요소의 개수..!
print(len({'name': 'jieun', 'university':'sookmyung'})) #2


print(list('abcdef')) #각 요소를 리스트로 만들어줌
print(tuple('abcdef'))  #각 요소를 튜플로 만들어줌

dictionary= [1,2,3]
print(max(dictionary))
print(min(dictionary)) #최대,최소 돌려줌

print(eval("'a'+'b'")) #문자열로 실행할 문장 입력

a='hi!'
b=a.upper()
print(b) #HI!
print(repr(b)) #따움표까지 포함한 문자열형태로 리턴.

a= [1,5,2,6]
print(sorted(a)) #순서대로 재정리


print(type(a)) #객체의 타입을 알려줌 #리스트


print(list(zip([1,2,3],(1,2,3)))) #같은순서끼리 묶는 역할(리스트형태)


def positive(x):
        return x>0
    
print(list(filter(positive,[-1,1,2,3,0]))) #요소를 하나씩 함수에 넣고 참을 반환하는 요소만을 따로 모음.
print(list(map(positive,[-1,1,2,3,0]))) #요소를 하나씩 함수에 넣고 참을 반환하는 요소들을 넣은 함수값을 따로 모음



sum= lambda a,b: a+b  #간결하게 함수를 만들 수 있다. #sum= 함수 이름
print(sum(3,4))



