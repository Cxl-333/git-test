# 3. 从 calculator 导入函数
from src.calculator import check_score

# 4. 定义通过用例
def test_pass():
# 5. 断言 80 分为真
    assert check_score(80) is True

# 6. 定义不通过用例
def test_fail():
# 7. 断言 50 分为假
    assert check_score(50) is False
