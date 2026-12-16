# 복습 1-1 Americano 3500 Cafe latte 4000, Ice tea 4500 을 데이터프레임 menu1를 만들기
import pandas as pd
menu_data = [['Americano', 3500],
             ['Cafe latte', 4000],
             ['Ice tea', 4500]]
cols = ['메뉴', '가격']

menu1 = pd.DataFrame(menu_data, columns=cols)

# 1-2 Espresso 4200을 인덱스1에 추가하라
new_row = pd.DataFrame([['Espresso', 4200]], columns=menu1.columns, index=[1])
menu1 = pd.concat([menu1.iloc[:1], new_row, menu1.iloc[1:]], ignore_index=True)

# 1-3 Green tea 3800 인덱스 6에 추가하라
menu1.loc[6] = ['Green tea', 3800]

# 1-4 Orange juice 4000, Apple Juice 4500을 데이터프레임 juices로  만들기
juices_data = [['Orange juice', 4000],
               ['Apple Juice', 4500]]
juices = pd.DataFrame(juices_data, columns=cols)


# 1-5 데이터프레임 menu1의 3번째 인덱스에 데이터프레임 juices를  추가하라
menu1 = pd.concat([menu1.iloc[:3], juices, menu1.iloc[3:]], ignore_index=True)