# 1. 定义 add 函数, 接收两个数 （add：相加）
def add(a, b):
# 2. 返回 相加结果
    return a + b

def check_score(score, pass_line=60):
    if score >= pass_line:
        return "通过"
    return "未通过"