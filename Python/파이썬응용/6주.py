# 1-1. 빈 리스트 List1, 빈 딕셔너리 Dict1을 만들고 데이터형을 출력하라
List1 = []
Dict1 = {}
print(type(List1), type(Dict1))

# 1-2. 다음의 메뉴( 커피, 유자차, 카푸치노, 오렌지주스, 녹차)를 리스트로 만들라
# 리스트에 아이스크림을 추가하라. 리스트에 3번째 원소에 라떼를 추가하라. 카푸치노를 삭제하라
menu = ['커피', '유자차', '카푸치노', '오렌지주스', '녹차']
print(menu)
menu.append('아이스크림')
print(menu)
menu.insert(2, '라떼')
print(menu)
menu.remove('카푸치노')
print(menu)

# 1-3. 오렌지주스가 메뉴에 있다면 이를 삭제하고 ‘해당 상품을 삭제했습니다’를 출력하라
# 메뉴에 없으면 ‘해당상품이 없습니다’ 출력하라

if '오렌지주스' in menu:
    menu.remove('오렌지주스')
    print('해당 상품을 삭제했습니다.')
else:
    print('해당 상품이 없습니다.')