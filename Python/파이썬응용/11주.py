# 복습1-1. 다음의 데이터프레임을 작성하여 table1.csv파일로 저장하라

# 과목번호 과목명 강의실 학점 시수
# 2017 파이썬응용 201호 3 4
# 2010 자료구조 205호 3 3
# 3008 인공지능 702호 3 3
# 1012 c프로그래밍 205호 3 4

import pandas as pd

dict_Data = {'과목번호':{0:'2017', 1:'2010', 2:'3008', 3:'1012'},
             '과목명':{0:'파이썬응용', 1:'자료구조', 2:'인공지능', 3:'C프로그래밍'},
             '강의실':{0:'201호', 1:'205호', 2:'702호', 3:'205호'},
             '학점':{0:3, 1:3, 2:3, 3:3},
             '시수':{0:4, 1:3, 2:3, 3:4}}

dict_result = pd.DataFrame(dict_Data)
dict_result.to_csv('./table1.csv', header=True, index=False, encoding='utf-8')
result = pd.read_csv('./table1.csv', sep=',')
print(result)

# 1-2. 이를 불러와서 열이름을 조회하라
result = pd.read_csv('./table1.csv', sep=',')
result.columns

# 1-3. 과목번호로 오름차순 정렬하라
result.sort_values(by='과목번호', ascending=True) # true : 오름차순, false : 내림차순

# 1-4. 과목명이 인공지능인 것을 조회하라
result[result['과목명'] == '인공지능']

# 1-5. 강의실이 205호이고 시수가 4인 과목을 조회하라
result[(result['강의실'] == '205호') & (result['시수'] == 4)]

# 추가문제
# 1. 행 인덱스를 "교과목명"으로 변경
result = result.set_index(['과목명'])
result

# 2. 교과목 번호를 삭제
del result['과목번호']
result

# 3. "참고사항" 열이름을 추가하고 값으로는 pass/fail 교과목일 경우
# 'p/f'를 기록 그 외 None 기록
result['참고사항'] = [None, 'p/f', 'p/f', None]
result