#클래스: 함수를 여러가지 객체에 대해 사용하기 위해서



#게임 캐릭터 함수
class Unit: #Unit이라는 class를 만듬
    def __init__(self, name, hp, damage):#인스턴스를 만들 때 한상 실행된다. #self는 인스턴스 가르킴
        self.name= name #변수에 대입시킴
        self.hp=hp
        self.damage=damage
        print("{0} 유닛이 생성 되었습니다.".format(self.name))
        print("체력: {0}, 공격력: {1}".format(self.hp,self.damage))
        

#인스턴스 instance
marine = Unit("마린",40,5) # __init__함수 호출시 self인수는 의무적 생략
tank = Unit("탱크",150,35)










#bottom-up방식 클래스 설계: 메인코드를 먼저 구성해보고 class 만들기 <-> top-down
#사칙연산 클래스 만들기
class fourcal:
    def setdata(self,first,second): #클래스 안에 있는 함수를 method라고 하기도
        self.first=first #클래스 변수 = 멤버변수(다른 인스턴스들과 별도로 그 값을 유지함)
        self.second=second
    def sum(self):#덧셈 메쏘드  #인자 없음!
        result=self.first + self.second
        return result
    def mul(self):#곱하기 메쏘드  #인자 없음!
        result=self.first * self.second
        return result
    def sub(self):#빼기 메쏘드  #인자 없음!
        result=self.first - self.second
        return result
    def div(self):#나누기 메쏘드  #인자 없음!
        result=self.first / self.second
        return result
    
    
             
a=fourcal()#인스턴스 a만듬
b=fourcal()#인스턴스 b만듬
c=fourcal()#인스턴스 c만듬

a.setdata(4,2) #인스턴스.함수()
fourcal.setdata(b,3,7)#클래스이름.함수()     #주의:self에 인자 반드시 줘야함.
c.setdata(9,7)


print(fourcal.sum(b))
print(c.mul())

#a객체와 b객체는 완전히 독립적으로 동작함==캡슐화(encapsulation)







#박씨네 집 클래스
"""class HousePark:
    lastname= "박"
        
    def setname(self,name):
        self.fullname = self.lastname + name
   
    def travel(self,travelname):
        self.travelname= travelname
        print("{0}, {1}여행을 가다.".format(self.fullname,self.travelname))
        
pey= HousePark() #인스턴스 생성
print(pey.lastname) #박
pey.setname("응용")
print(pey.fullname) #박응용
pey.travel("부산") #박응용, 부산여행을 가다"""


#__init__함수
class HousePark:
    lastname= "박"
        
    def __init__(self,name): #파이썬 인터프리터가 알아서 호출.
        self.fullname = self.lastname + name
   
    def travel(self,travelname):
        self.travelname= travelname
        print("{0}, {1}여행을 가다.".format(self.fullname,self.travelname))

pey= HousePark("응용") #인스턴스 생성
pey.travel("부산")
print(pey.travel("부산")) #None print함수는 return값을 출력함.















