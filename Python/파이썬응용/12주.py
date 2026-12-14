# 1-1 데이터프레임을 생성하세요

import pandas as pd

Menu_data = [['Cafe latte', 'Americano', 'Espresso', 'Cappuccino'],
             [4000, 3500, 4500, 5000],
             ['S/M/L', 'S/M/L', 'S', 'M/L']]

cols = ['상품명', '가격', '크기']
df_menu = pd.DataFrame(Menu_data, columns=cols)

# 1-2 menu.csv파일로 저장하라
df_menu.to_csv('./menu.csv', header=True, index=False, encoding='utf-8')

# 1-3 이를 불러와서 열이름을 조회하라
read_menu = pd.read_csv('./menu.csv', sep=',')
read_menu.columns

# 1-4 6,7번 인덱스 : Orange juice 4000 M/L과 ice tea 4500 S/M을 추가하라
read_menu[6] = ['Orange juice', 4000, 'M/L']
read_menu[7] = ['ice tea', 4500, 'S/M']
read_menu

# 1-5 '샷추가' 열을 추가하고 데이터 모두 '1/2'로 넣어라
read_menu['샷추가'] = '1/2'
read_menu

# 1-6 Espresso 상품을 삭제후 결과를 보여라
read_menu = read_menu[read_menu['상품명'] != 'Espresso']
read_menu