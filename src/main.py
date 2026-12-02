# 1. 导入 logging, 记录日志
import logging
# 2. 导入 datetime, 取当前时间
from datetime import datetime

# 3. 配置日志等级和格式
logging.basicConfig(
# 4. 等级设为 INFO
    level=logging.INFO,
# 5. 格式是 时间 等级 内容
    format="%(asctime)s %(levelname)s %(message)s"
)

# 6. 记一条普通信息
logging.info("测试开始")
# 7. 记一条警告
logging.warning("电量偏低")
# 8. 记一条错误
logging.error("安装失败")
# 9. 打印当前时间
print(datetime.now().isoformat())
print(datetime.now().isoformat())
print("自动化太爽了")
print("自动化太爽了")
print("自动化太爽了")

