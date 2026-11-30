# 1. 导入 requests
import requests

# 2. 发 post 请求, data 放提交的数据
r = requests.post("https://httpbin.org/post", data={"程心立": "admin", "pwd": "123456"})

# 3. 打印状态码, 200 就是提交成功
print(r.status_code)

# 4. 打印服务器收到的数据
print(r.json()["form"])
