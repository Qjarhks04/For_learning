# 1-1. 시리즈생성 7월~12월 평균온도가 25, 30, 20, 15, 8, -10 인 경우
# (월 정보를 인덱스로 사용하세요)

import pandas as pd

temp = pd.Series([25, 30, 20, 15, 8, -10],
                 index=['7월', '8월', '9월', '10월', '11월', '12월'])
print(temp)

# 1-2 데이터 프레임 생성 방법 (리스트 , 딕셔너리 사용하여 2가지방법)으로 데이터프레임을 만드세요
# 과목번호, 과목명, 수강시간, 담당교수 (본인 시간표 이용)

data_list = [['EX101', '파이썬응용', 3, '정은화'],
             ['EX102', '운영체제론', 2, '한군희'],
             ['EX103', '웹프로그래밍', 3, '강경우']]
cols = ['과목번호', '과목명', '수강시간', '담당교수']
df_list = pd.DataFrame(data_list, columns=cols)

data_dict = {'과목번호':{0:'0966201', 1:'0910801', 2:'0218901'},
             '과목명':{0:'파이썬응용', 1:'웹프로그래밍', 2:'운용체제론'},
             '수강시간':{0:'2시간', 1:'3시간', 2:'3시간'},
             '담당교수':{0:'정은화', 1:'강경우', 2:'한군희'}}
df_dict = pd.DataFrame(data_dict)

# 1-3 위 3개의 데이터 프레임을 time1.csv, time2.csv,만들고
# 이를 불러와서 화면에 나타내라

temp_df = temp.reset_index()
temp_df.columns = ['월', '평균온도']

temp_df.to_csv('./temp.csv', header=True, index=False, encoding='utf-8')
df_list.to_csv('./time1.csv', header=True, index=False, encoding='utf-8')
df_dict.to_csv('./time2.csv', header=True, index=False, encoding='utf-8')

result_temp = pd.read_csv('./temp.csv', sep=',')
read_time1 = pd.read_csv('./time1.csv', sep=',')
read_time2 = pd.read_csv('./time2.csv', sep=',')

print(result_temp)
print(read_time1)
print(read_time2)