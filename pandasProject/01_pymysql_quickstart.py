#这个代码目的是，原生pymysql很复杂，看看就好
# 导包
import pymysql

# 1.获取连接对象(python ——> mysql)
conn = pymysql.connect(
    host='127.0.0.1',
    port=3306,
    user='root',
    password='123456',
    database='test',
    charset='utf8'
    )

# 2.根据连接对象，获取游标对象       我 ——> 夯哥
cursor = conn.cursor()

# 3.定义SQL语句
sql = 'SELECT NAME, AKA FROM my_table'

# 4.并执行SQL语句，获取结果值
cursor.execute(sql)

# 5.获取结果集
results = cursor.fetchall()

# 6.遍历结果集
for row in results:
    print(row)

# 7.释放资源
cursor.close()
conn.close()
