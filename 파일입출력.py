#작성자:최지은
#파일입출력해보기
score_file=open("scorefile.txt","w") #쓰기모드로 염
print("수학:0",file=score_file)
score_file.close()

    
score_file=open("scorefile.txt","w") #쓰기모드로 염
print("프입문:b",file=score_file)
score_file.close()

score_file=open("scorefile.txt","a") #붙여쓰기모드로 염
print("인아기:b",file=score_file)
score_file.write("에헴")
#score_file.write("아자아자화이팅") #뉴라인문자가 없음!
score_file.close()



score_file=open("scorefile.txt","r") #읽기모드로 염.
print(score_file.readline()) #한줄만읽음
score_file.close()


score_file=open("scorefile.txt","r") #읽기모드로 염.
print(score_file.readlines()) #각 줄을 요소로 하는 리스트 리턴
score_file.close()

score_file=open("scorefile.txt","r") #읽기모드로 염.
print(score_file.read()) #모두다 읽음
score_file.close()
