# 복습 1-1 이름과 성별을 갖는 5명의 친구 데이터프레임 df1을 만들어라
import pandas as pd

human_data = [['Jim', 'man'],
              ['Jeniffer', 'woman'],
              ['Tom', 'man'],
              ['Alice', 'woman'],
              ['Andy', 'man']]
cols = ['이름', '성별']

df1 = pd.DataFrame(human_data, columns=cols)

# 1-2 위 데이터프레임에 나이, 키, 몸무게 열이름을 추가하고 임의로 데이터를 추가하세요
df1['나이'] = [23, 17, 19, 21, 23]
df1['키'] = [177, 159, 180, 162, 175]
df1['몸무게'] = [68, 47, 76, 55, 70]

# 1-3 몸무게를 나이를 기준으로 평균과 분산을 구하세요. 이를 합치세요
avg_df1 = df1.groupby(by=['나이'], as_index=False)['몸무게'].mean()
avg_df1.rename(columns={'몸무게':'평균 몸무게'}, inplace=True)

std_df1 = df1.groupby(by=['나이'], as_index=False)['몸무게'].std()
std_df1.rename(columns={'몸무게':'편차 몸무게'}, inplace=True)

new_df = pd.merge(avg_df1, std_df1)