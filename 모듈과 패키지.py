#모듈과 패키지

import theater_module #모듈명
theater_module.price(3)


import theater_module as mv #모듈명을 mv로 정함
mv.price(3)


from theater_module import * #모듈명.할 필요없이 사용가능
price(3)


from theater_module import price,price_morning #특정함수만 불러오기
price(3)
price_morning(6)



from theater_module import price_morning as pm #모듈명을 pm으로 정함
pm(6)

#패키지: 모듈을 모아놓은 것..
