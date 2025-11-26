import pandas as pd ##数据处理与统计分析 Dataframe 与 Series
import numpy as np

# 解决中文乱码
import matplotlib as plt
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

## 结构化数据工具集,底层基于Numpy构建
## 有缺失值的处理 丢/填
## 分组\聚合\转换
##

"""
适用于 数据量达到Excel严重卡顿且都是单机数据的时候
数据级别tb/pb的话一般.eb的话就太大了.
"""

## ETL extrace transform load 数仓

df = pd.read_csv("../Datasets/1960-2019全球GDP数据.csv", encoding = "gbk")

china_df = df[df.country == '中国']
china_df.set_index('year', inplace=True)
china_df.plot()

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
china_gdp = df[df.country=='中国'].set_index('year')
china_gdp.GDP.plot(legend=True) # 加图例

## pandas数据结构与数据类型
# 整个表叫一个Dataframe对象，对象中的某一行叫Series
# 左边的01234有两列叫索引以及行号（看不见）
# 列名和sql是一样的，除了索引、行号、列名叫数据Data
# pandas里没有行的概念，行也是按列展示的

# Series对象 是列对象（pandas中没有行的概念），本身有索引
# 相当于一维数组

#1.创建
# 使用默认自增索引
s1 = pd.Series([1, 2, 3])
print(s1)

#使用自定义的索引
s2 = pd.Series([4, 5, 6], index=['A', 'B', 'C'])
print(s2)

#使用字典或者元组创建
tu = (1, 2, 3, 4, 5, 6)
s3 = pd.Series(tu, index=['A', 'B', 'C', 'D', 'E', 'F'])
print(s3)

#使用字典的话需要同时定义索引以及数值
du = {'A':1, 'B':2, 'C':3}
s4 = pd.Series(du)
print(s4)

#使用numpy创建Series对象
ar = pd.Series(np.arange(0, 13, 2), index=['A', 'B', 'C', 'D', 'E', 'F', 'G'])
print(ar)

#使用列表推导式来生成Series的内容及索引
s5 = pd.Series([i for i in range(7)], index=[i for i in 'ABCDEFG'])
print(s5)
# i for i in range(6) i for i in 'ABCDEF'

# ar2 = pd.Series(np.arange(0, 12).reshape(2, 6))
# print(ar2)
# 报错：数据必须是一维的

# #2.Series对象属性
# # index 索引
# print(s5.index)
# # values 值
# print(s5.values)
# print(type(s5.values)) # 是一个ndarray类型
#
# #3.Series支持根据索引获取数据
# print(s5['D'])
# s5['D'] = 99 # 而且可以修改值

## 创建一个DataFrame对象

# 方式1 使用现成的CSV文件
csv_df = pd.read_csv('../Datasets/movie.csv')

## 1.准备数据集

# 方式1 使用字典 + 列表
data = {
    "name":['孙悟空', '唐僧', '猪八戒', '沙悟净'],
    "occupation":['打妖精', '取经', '助攻', '拿东西']
}# 每一个键值对等于一列数据

# 方式2 使用列表+元组/列表都可以
data2 = [
    ('孙悟空', '打妖精'),
    ('唐僧', '取经'),
    ('猪八戒', '助攻')
]# 每一个元组/列表等于一列数据

## 2.把数据集封装成DataFrame
JTW_df = pd.DataFrame(data, index=[i for i in "ABCD"])

JTW_df2 = pd.DataFrame(data2, columns=['name', 'occupation'])

# 方式3 使用numpy的二维数组进行实现
matrix = pd.DataFrame(np.random.randn(5, 3))
print(matrix)

## 3.2 学生信息处理，DataFrame案例

# 1.生成10名同学五门工科的成绩
Grade = pd.DataFrame(np.random.randint(40, 101, (10, 5))) # 包左不包右
# print(Grade)

# 2.Grade列怎么改呢？

Grade.columns = ['Chinese', 'Math', 'English', 'Physics', 'Chemistry']
Grade.index = ['同学' + str(i) for i in range(Grade.shape[0])]

# Grade.rename(columns={1: 同学1}, index={chinese: 语文}， inplace=True)
# 第二
# print(Grade)

## DataFrame的基本属性

## 首先是之前就已经知道的属性即columns&index&shape
# print(Grade.columns)
# print(Grade.index)
# print(Grade.shape)

## 然后是一些其他相关属性
# print(Grade.values) # 也就是data
# print(Grade.T) # 转置
# print(Grade.T.values[0]) # 有的时候对于列进行处理比较方便，进行转置。

## DataFrame对象的一些方法

## head 显示前n行内容
print(Grade.head(5))

## tail显示后n行内容，不填默认显示后5行
print(Grade.tail())

## 重设索引
# Grade.reset_index(drop=True, inplace=True)
# 如果重设索引，原来的索引列会成为一个新的数据列
# 然后再增添一个新的
# 如果不想要 参数drop=True

## 设置已当前已有的列作为索引
# Grade.set_index('Chinese')
# Grade.set_index(['Chinese', 'Math'])
## 可以指定多个列作为索引

## 查看对象的详细信息info
# print(Grade.info())
# 显示 数据类型（DF），行索引、列名、具体的列名以及列的数据类型还有内存使用数

## 查看描述性统计信息describe
# print(Grade.describe())
## 在最后，有四列的四分法信息，将0-25 25-50 50-75 75-100

## pandas数据类型

## Object 字符串类型 对应string
## int 整数类型
## float 浮点数类型
## datetime 日期时间类型
## timedelta 时间差类型
## category 分类类型
## bool 布尔类型
## nan 空值类型 none

## 创建对应类型的Series
## 其他数据类型可以根据你创建Series/DateFrame填写数据的时候自动生成


## datetime
date = pd.to_datetime(['2018-03-09'])
dts = pd.Series(date)
# print(dts)
## 能不能把多个Series组合成一个DF
## concat

## timedelta
start_date = pd.to_datetime('2018-03-09')
end_date = pd.to_datetime('2019-09-05')
timedelta = end_date - start_date
# print(timedelta)
dtt = pd.Series(timedelta)

## category 表示分类数据, 占用内存少，用于分类数据的操作更快。
categories = pd.Series(['apple', 'banana', 'orange', 'mango'], dtype='category')
# print(categories)

## 如果想让某一个值为nan，在填写这个类型的时候就写上np.nan
## 空值

# 多个Series组成一个DF
# df1 = pd.concat([dts, dtt], axis = 1)
# print(df1)
# print(df1.info())
# print(df1.dtypes)

## Pandas基本数据操作
## 案例 股票数据
Stock_data = pd.read_csv('../Datasets/stock_day.csv')

##在载入表之后，会发现有些内容是不会用到的，可以删除一些列（在Python对象里面删）
Stock_data = Stock_data.drop(['ma5', 'ma10', 'ma20', 'v_ma5', 'v_ma10', 'v_ma20'], axis=1)
# 1是列，0是行，axis还可以填入rows以及columns
# Stock_data.drop(columns=['ma5', 'ma10', 'ma20', 'v_ma5', 'v_ma10', 'v_ma20'], inplace=True)
# inplace=True的意义就是代替赋值操作。
# Stock_data.info()
# Stock_data.describe()
# print(Stock_data)

## 这边删除对了和axis没有关系，因为你标注了删的是columns而不是index，所以axis在这边就没有意义了。


## 索引操作
## 1.直接使用行列索引（先列后行）
print(Stock_data['high']['2018-02-27'])
print(Stock_data['open']) # 这边返回的是一个Series对象。
# print(Stock_data['2018-02-27']) # KEYERROR 没有行的概念
## 这边的stock_data是一个df
## 两个坐标可以确认一个值

## 2. 结合loc以及iloc使用索引
## loc是行索引和列索引获取元素 iloc根据列行号获取元素。
print(Stock_data.loc['2018-02-27':'2018-02-14', 'open':'high'])
print(Stock_data.iloc[0 : 5, 0 : 2]) ## 包左不包右
## 这两句话是一样的

## 排序操作
## sort_values(by=, ascending=)
# 根据什么进行排序，升序还是降序 可以排序DF以及Series

## 按照多个键进行排序，多个键的顺序不同
## 第一个一样，按照第二个排序、

## 还使用sort_index对索引进行排序

# Stock_data.reset_index(drop=False, inplace=True)
# Stock_data.rename(columns={'index':'date'}, inplace=True)
#
# print(Stock_data.sort_values(by='date', ascending=False))

# print(Stock_data.sort_values(by='open', ascending=True))
print(Stock_data.sort_values(by=['open', 'high'], ascending=[False, True]))
# 可以根据两个不同的标准进行排序，升序降序也可以改变

## 按照索引排序
print(Stock_data.sort_index()) # 默认升序，按照值排序也是默认升序

## 将Series按照值/索引排序
print(Stock_data['close'].sort_index(ascending=True))
print(Stock_data['close'].sort_values(ascending=False))

## 3.赋值操作。
Stock_data.close = 1 ## 更简单，但是在字段有空格等特殊情况时不行 max value
Stock_data['close'] = 1 # 将这一列赋值成1


## DataFrame运算
## add 加减法
## isin 在内
## query 查询 等同于条件
## describe 综合统计
## max min mean std
## idxmin idxmax numpy中argmax\argmin
## cumsum
## apply 自定义处理

## add运算









