#외장함수
#라이브러리=외장모듈


import sys #system  #변수들과 함수들을 직접 접근하여 제어할 수 있게 해주는 모듈
print(sys.argv) #파일이름과 인자를 리스트형태로 전달
#run customize하면 cmd창과 유사한 창 가능 #command prompt 명령 프롬프트창


#피클
import pickle #저장
f=open("test.txt","wb")
data=
pickle.dump(data,f)
f.close()

import pickle #읽기
f=open("test.txt","rb")
data=picle.load(f)
print(data)


import os
print(os.environ) #environment
os.chdir("") #change
os.getcwd() #get current working directory
os.system()
os.popen() #p open
os.mkdir() #make directory
os.rmdir() #remove directory    #directory= file
os.unlink() #고리를풀다
os.rename(,)


import shutil #shell utilities 
shutil.copy("","")

import glob #global

import tempfile #temporaty file 임시파일
tempfile.mktemp() #make temporaryfile
tempfile.TemporaryFile() #
