import numpy as np

a = np.array([1,2,3,4,5,6]).reshape(3,2)

# 一.三种方式创建ndarray
#1.列表 转 一维矩阵
a1 = np.array([1,2,3,4,5,6])

#2.arange取等差值，且指定数据类型
a2 = np.arange(0, 10, 2, dtype=int)

print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)
print(a.itemsize)

#随机数
a3 = np.random.rand(1, 2)
a4 = np.random.randint(0, 12, size=(3, 2))
a5 = np.random.uniform(0, 12, size=(3, 2))

# 二.类型转换
a6 = a1.astype(np.float32)


#  三. 创建等比以及等差数列
equalbi = np.logspace(1, 16, 10, base=2, dtype=np.int32)
equalcha = np.linspace(0, 20, 10, endpoint=False, dtype=np.int32)


# Numpy内置函数
# 数学函数 ceil floor rint isnan multiply divide abs where
# ceil floor rint 天花板、地板、四舍五入
e = np.array([[1.3, -2.1, 3.3, -1.5, 9.8, 1.3], [1.5, 2.4, -5.6, 9.8, 0, 1.4]])
ceil = np.ceil(e)
Floor = np.floor(e)
rint = np.rint(e)


# isnan 判断元素是否为NAN
isnan = np.isnan(e)


# multiply元素相乘，divide元素相除
multiply = np.multiply(e, e) #只能行列相同的进行相乘，这里是矩阵相乘
#相当于e * e,平时用这样写就行
# divide = np.divide(e, e)
# print(multiply, divide)

# abs元素绝对值
abs = np.abs(e)
# print(abs)

# 🌟where三元运算符
where = np.where(e > 0, 1, -1)


# 四、去重和排序函数
unique = np.unique(e)


# 五、统计函数

#1.平均,最大和最小
avg = np.mean(e)
max = np.max(e, axis=0) # 按行求最大值
print(max)
min = np.min(e)

#2.运算
sum = np.sum(e, axis=0)
print(sum)
std = np.std(e)
var = np.var(e)

#3.索引 最大值索引以及最小值索引
argmax = np.argmax(e)
print(type(argmax)) #int64

argmin = np.argmin(e)


#4.累加和数组(前缀和)以及累加积数组
cumsum = np.cumsum(e)
cumprod = np.cumprod(e)

print(cumsum)

# 矩阵运算
#基本运算
print(e.shape)
e2 = np.arange(12).reshape(2, 6)
e3 = np.arange(12).reshape(6, 2)
print(e - e2)

#乘法
# 等行列直接乘
print(e * e2)
# 不等
print(e.dot(e3))
print(np.dot(e, e3))
print(e @ e3) # 语法糖
