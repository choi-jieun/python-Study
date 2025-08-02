#클래스: 함수를 여러가지 객체에 대해 사용하기 위해서



#게임 캐릭터 함수 #youtube
#일반유닛
class Unit: #Unit이라는 class를 만듬
    def __init__(self, name, hp,speed):#인스턴스를 만들 때 한상 실행된다. #self는 인스턴스 가르킴
        self.name= name #멤버변수
        self.hp= hp
        self.speed = speed
        print("{0} 유닛이 생성 되었습니다.".format(self.name))
        print("체력: {0}, 스피드:{1}".format(self.hp,self.speed))

    def move(self,location):
        print("[지상 유닛 이동]")
        print("{0}:{1}방향으로 이동합니다. [속도 {2}]".format(self.name,location,self.speed))
        
        
marine = Unit("마린",40,5) # __init__함수 호출시 self인수는 의무적 생략
tank = Unit("탱크",150,6)
wraith1 = Unit("레이스",80,4)

print('유닛이름: {0}'.format(wraith1.name)) #멤버변수를 외부에서 쓰기





#공격유닛
class AttackUnit(Unit):#상속: Unit class의 멤버변수와 메쏘드를 가져와서 쓸 수 있다. 
     def __init__(self,name,hp,speed,damage):
         Unit.__init__(self,name,hp,speed) #초기
         self.damage=damage

     def attack(self,location):
         print("{0}:{1}방향으로 적군을 공격 합니다.[공격력:{2}]".format(self.name,location,self.damage))
    
     def damaged(self,damage):
         print("{0}: {1} 데미지를 입었습니다.".format(self.name,damage))
         self.hp-=damage
         print("{0}: 현재 체력은 {1} 입니다".format(self.name,self.hp))


firebat1= AttackUnit("파이어뱃",50,16,4)
firebat1.attack("5시")
firebat1.damaged(25)



#공중 유닛
class Flyable:
    def __init__(self, flying_speed):
        self.flying_speed= flying_speed

    def fly(self,name,location):
        print("{0}: {1} 방향으로 날아갑니다.[속도: {2}]".format(name,location,self.flying_speed))
        


#공격하는 공중 유닛
class FlyableAttackUnit(AttackUnit,Flyable): #다중상속
    def __init__(self,name,hp,damage,flying_speed): #초기화
        AttackUnit.__init__(self,name,hp,0,damage) #멤버변수 초기화  #지상speed는 0
        Flyable.__init__(self, flying_speed) #멤버변수 초기화

    def move(self,location):
        print("[공중 유닛 이동]")
        self.fly(self.name,location) #move함수 새롭게 재정의 #메소드 오버라이딩

        
valkyrie = FlyableAttackUnit("발키리",200,6,5)
valkyrie.fly("발키리","3시") #함수호출

vulture=AttackUnit("벌쳐",80,10,20)
vulture.move("11시")

battlecruiser=FlyableAttackUnit("배틀크루저",600,25,3)
battlecruiser.move("3시") #새롭게 재정의한 move함수 호출!





















#bottom-up방식 클래스 설계: 메인코드를 먼저 구성해보고 class 만들기 <-> top-down
#사칙연산 클래스 만들기 #jongwu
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

a.setdata(4,2) #인스턴스.함수()    #self에 인자 안줘야함
fourcal.setdata(b,3,7)#클래스이름.함수()     #주의:self에 인자 반드시 줘야함.
c.setdata(9,7)


print(fourcal.sum(b)) # 함수 불러오기
print(c.mul())

#a객체와 b객체는 완전히 독립적으로 동작함==캡슐화(encapsulation)










#박씨네 집 클래스 #jongwu
class HousePark:
    lastname= "박"
        
    def setname(self,name):
        self.fullname = self.lastname + name #박응용
   
    def travel(self,travelname):
        self.travelname= travelname
        print("{0}, {1}여행을 가다.".format(self.fullname,self.travelname))
        
pey= HousePark() #인스턴스 생성
print(pey.lastname) #박
pey.setname("응용")
print(pey.fullname) #박응용
pey.travel("부산") #박응용, 부산여행을 가다


#박씨네 집 클래스 #__init__함수사용 #jongwu
class HousePark:
    lastname= "박"
        
    def __init__(self,name): #파이썬 인터프리터가 알아서 호출.
        self.fullname = self.lastname + name #박응용
   
    def travel(self,travelname):
        self.travelname= travelname
        print("{0}, {1}여행을 가다.".format(self.fullname,self.travelname))

pey= HousePark("응용") #인스턴스 생성
pey.travel("부산")
print(pey.travel("부산")) #None: print함수는 return값을 출력함.















