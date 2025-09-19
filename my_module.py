"""
Module chứa hàm add() đơn giản để test

GIẢI THÍCH:
- Hàm add(a, b) thực hiện phép cộng hai số
- Hỗ trợ số nguyên và số thập phân
- Kiểm tra kiểu dữ liệu đầu vào
- Xử lý các trường hợp đặc biệt như NaN và infinity
"""

import math


def add(a, b):
    """
    Cộng hai số a và b
    
    Args:
        a (int, float): Số thứ nhất
        b (int, float): Số thứ hai
        
    Returns:
        int hoặc float: Tổng của a và b
        
    Raises:
        TypeError: Nếu a hoặc b không phải là số
        ValueError: Nếu a hoặc b là NaN
        
    Examples:
        >>> add(2, 3)
        5
        >>> add(2.5, 3.7)
        6.2
        >>> add(-5, 3)
        -2
    """
    # Kiểm tra kiểu dữ liệu đầu vào
    if not isinstance(a, (int, float)):
        raise TypeError(f"Tham số đầu tiên phải là số, nhận được: {type(a).__name__}")
    
    if not isinstance(b, (int, float)):
        raise TypeError(f"Tham số thứ hai phải là số, nhận được: {type(b).__name__}")
    
    # Kiểm tra NaN
    if math.isnan(a):
        raise ValueError("Tham số đầu tiên không thể là NaN")
    
    if math.isnan(b):
        raise ValueError("Tham số thứ hai không thể là NaN")
    
    # Thực hiện phép cộng
    return a + b


if __name__ == '__main__':
    # Test đơn giản khi chạy trực tiếp file
    print("Test hàm add():")
    print(f"add(2, 3) = {add(2, 3)}")
    print(f"add(2.5, 3.7) = {add(2.5, 3.7)}")
    print(f"add(-5, 3) = {add(-5, 3)}")
    print(f"add(0, 0) = {add(0, 0)}")
