"""
Unit Tests Toàn Diện cho Hàm add(a, b)
=====================================

Tác giả: Lập trình viên Python chuyên nghiệp
Mục đích: Kiểm tra toàn diện hàm add() với tất cả trường hợp có thể xảy ra
Thư viện: unittest (Python standard library)
Import: from my_module import add

TỔNG QUAN TEST CASES:
- 25+ test methods bao phủ mọi tình huống
- Kiểm tra số nguyên dương/âm, số thập phân
- Test các giá trị biên và trường hợp đặc biệt
- Xử lý lỗi và kiểm tra tính chất toán học
- Code có thể chạy độc lập với python comprehensive_add_tests.py
"""

import unittest
import sys
import math
from my_module import add


class ComprehensiveAddTests(unittest.TestCase):
    """
    Test Suite Toàn Diện cho Hàm add(a, b)
    
    Các nhóm test chính:
    1. Phép cộng cơ bản (số nguyên, thập phân)
    2. Các giá trị biên (0, số lớn, số nhỏ)
    3. Trường hợp đặc biệt (infinity, NaN)
    4. Xử lý lỗi (kiểu dữ liệu không hợp lệ)
    5. Tính chất toán học (giao hoán, kết hợp)
    """
    
    # ==================== NHÓM 1: PHÉP CỘNG CƠ BẢN ====================
    
    def test_positive_integers_basic(self):
        """Test cộng hai số nguyên dương cơ bản"""
        self.assertEqual(add(2, 3), 5, "2 + 3 = 5")
        self.assertEqual(add(10, 20), 30, "10 + 20 = 30")
        self.assertEqual(add(100, 200), 300, "100 + 200 = 300")
        self.assertEqual(add(1, 1), 2, "1 + 1 = 2")
    
    def test_negative_integers_basic(self):
        """Test cộng hai số nguyên âm cơ bản"""
        self.assertEqual(add(-2, -3), -5, "(-2) + (-3) = -5")
        self.assertEqual(add(-10, -20), -30, "(-10) + (-20) = -30")
        self.assertEqual(add(-100, -200), -300, "(-100) + (-200) = -300")
        self.assertEqual(add(-1, -1), -2, "(-1) + (-1) = -2")
    
    def test_mixed_integers(self):
        """Test cộng số nguyên dương và âm"""
        self.assertEqual(add(5, -3), 2, "5 + (-3) = 2")
        self.assertEqual(add(-5, 3), -2, "(-5) + 3 = -2")
        self.assertEqual(add(10, -15), -5, "10 + (-15) = -5")
        self.assertEqual(add(-10, 15), 5, "(-10) + 15 = 5")
        self.assertEqual(add(0, -5), -5, "0 + (-5) = -5")
        self.assertEqual(add(-5, 0), -5, "(-5) + 0 = -5")
    
    def test_positive_floats_basic(self):
        """Test cộng hai số thập phân dương"""
        self.assertAlmostEqual(add(2.5, 3.7), 6.2, places=10, msg="2.5 + 3.7 = 6.2")
        self.assertAlmostEqual(add(0.1, 0.2), 0.3, places=10, msg="0.1 + 0.2 = 0.3")
        self.assertAlmostEqual(add(1.1, 2.2), 3.3, places=10, msg="1.1 + 2.2 = 3.3")
        self.assertAlmostEqual(add(10.5, 15.25), 25.75, places=10, msg="10.5 + 15.25 = 25.75")
    
    def test_negative_floats_basic(self):
        """Test cộng hai số thập phân âm"""
        self.assertAlmostEqual(add(-2.5, -3.7), -6.2, places=10, msg="(-2.5) + (-3.7) = -6.2")
        self.assertAlmostEqual(add(-0.1, -0.2), -0.3, places=10, msg="(-0.1) + (-0.2) = -0.3")
        self.assertAlmostEqual(add(-1.1, -2.2), -3.3, places=10, msg="(-1.1) + (-2.2) = -3.3")
        self.assertAlmostEqual(add(-10.5, -15.25), -25.75, places=10, msg="(-10.5) + (-15.25) = -25.75")
    
    def test_mixed_floats(self):
        """Test cộng số thập phân dương và âm"""
        self.assertAlmostEqual(add(5.5, -3.2), 2.3, places=10, msg="5.5 + (-3.2) = 2.3")
        self.assertAlmostEqual(add(-5.5, 3.2), -2.3, places=10, msg="(-5.5) + 3.2 = -2.3")
        self.assertAlmostEqual(add(-10.1, 15.9), 5.8, places=10, msg="(-10.1) + 15.9 = 5.8")
        self.assertAlmostEqual(add(10.1, -15.9), -5.8, places=10, msg="10.1 + (-15.9) = -5.8")
    
    def test_mixed_int_float(self):
        """Test cộng số nguyên và số thập phân"""
        self.assertAlmostEqual(add(5, 3.5), 8.5, places=10, msg="5 + 3.5 = 8.5")
        self.assertAlmostEqual(add(2.7, 3), 5.7, places=10, msg="2.7 + 3 = 5.7")
        self.assertAlmostEqual(add(-5, -3.5), -8.5, places=10, msg="(-5) + (-3.5) = -8.5")
        self.assertAlmostEqual(add(-2.7, -3), -5.7, places=10, msg="(-2.7) + (-3) = -5.7")
        self.assertAlmostEqual(add(0, 3.14), 3.14, places=10, msg="0 + 3.14 = 3.14")
        self.assertAlmostEqual(add(3.14, 0), 3.14, places=10, msg="3.14 + 0 = 3.14")
    
    # ==================== NHÓM 2: CÁC GIÁ TRỊ BIÊN ====================
    
    def test_addition_with_zero(self):
        """Test cộng với số 0 - phần tử đơn vị"""
        test_values = [5, -3, 0, 3.14, -2.5, 1e6, 1e-10]
        
        for value in test_values:
            with self.subTest(value=value):
                self.assertEqual(add(value, 0), value, f"{value} + 0 = {value}")
                self.assertEqual(add(0, value), value, f"0 + {value} = {value}")
    
    def test_zero_with_zero(self):
        """Test cộng 0 với 0"""
        self.assertEqual(add(0, 0), 0, "0 + 0 = 0")
    
    def test_large_positive_numbers(self):
        """Test với các số dương lớn"""
        self.assertEqual(add(999999, 1), 1000000, "999999 + 1 = 1000000")
        self.assertEqual(add(1000000, -1), 999999, "1000000 + (-1) = 999999")
        self.assertAlmostEqual(add(1e6, 1e-6), 1000000.000001, places=10, msg="1e6 + 1e-6 = 1000000.000001")
        self.assertAlmostEqual(add(1e10, 1e10), 2e10, places=5, msg="1e10 + 1e10 = 2e10")
    
    def test_large_negative_numbers(self):
        """Test với các số âm lớn"""
        self.assertEqual(add(-999999, -1), -1000000, "(-999999) + (-1) = -1000000")
        self.assertEqual(add(-1000000, 1), -999999, "(-1000000) + 1 = -999999")
        self.assertAlmostEqual(add(-1e6, -1e-6), -1000000.000001, places=10, msg="(-1e6) + (-1e-6) = -1000000.000001")
    
    def test_very_small_numbers(self):
        """Test với các số rất nhỏ"""
        self.assertAlmostEqual(add(1e-10, 1e-10), 2e-10, places=15, msg="1e-10 + 1e-10 = 2e-10")
        self.assertAlmostEqual(add(0.0000001, 0.0000002), 0.0000003, places=10, msg="0.0000001 + 0.0000002 = 0.0000003")
        self.assertAlmostEqual(add(1e-15, 1e-15), 2e-15, places=20, msg="1e-15 + 1e-15 = 2e-15")
    
    def test_max_min_integer_values(self):
        """Test với giá trị lớn nhất và nhỏ nhất của int"""
        max_int = sys.maxsize
        min_int = -sys.maxsize - 1
        
        self.assertEqual(add(max_int, 0), max_int, f"max_int + 0 = max_int")
        self.assertEqual(add(min_int, 0), min_int, f"min_int + 0 = min_int")
        self.assertEqual(add(max_int, -1), max_int - 1, f"max_int + (-1) = max_int - 1")
        self.assertEqual(add(min_int, 1), min_int + 1, f"min_int + 1 = min_int + 1")
    
    def test_floating_point_precision(self):
        """Test độ chính xác của số thập phân"""
        # Test trường hợp nổi tiếng về độ chính xác floating point
        self.assertAlmostEqual(add(0.1, 0.2), 0.3, places=15, msg="0.1 + 0.2 = 0.3 (precision test)")
        self.assertAlmostEqual(add(1.1, 2.2), 3.3, places=15, msg="1.1 + 2.2 = 3.3 (precision test)")
        
        # Test với các số có nhiều chữ số thập phân
        self.assertAlmostEqual(add(0.123456789, 0.987654321), 1.111111110, places=10, msg="Precision test with many decimal places")
    
    # ==================== NHÓM 3: TRƯỜNG HỢP ĐẶC BIỆT ====================
    
    def test_infinity_positive(self):
        """Test với giá trị dương vô cực"""
        inf = float('inf')
        
        self.assertEqual(add(inf, 1), inf, "inf + 1 = inf")
        self.assertEqual(add(1, inf), inf, "1 + inf = inf")
        self.assertEqual(add(inf, inf), inf, "inf + inf = inf")
        self.assertEqual(add(inf, 0), inf, "inf + 0 = inf")
        self.assertEqual(add(0, inf), inf, "0 + inf = inf")
    
    def test_infinity_negative(self):
        """Test với giá trị âm vô cực"""
        neg_inf = float('-inf')
        
        self.assertEqual(add(neg_inf, -1), neg_inf, "(-inf) + (-1) = -inf")
        self.assertEqual(add(-1, neg_inf), neg_inf, "(-1) + (-inf) = -inf")
        self.assertEqual(add(neg_inf, neg_inf), neg_inf, "(-inf) + (-inf) = -inf")
        self.assertEqual(add(neg_inf, 0), neg_inf, "(-inf) + 0 = -inf")
        self.assertEqual(add(0, neg_inf), neg_inf, "0 + (-inf) = -inf")
    
    def test_infinity_mixed(self):
        """Test với giá trị vô cực hỗn hợp"""
        inf = float('inf')
        neg_inf = float('-inf')
        
        # inf + (-inf) = NaN
        result = add(inf, neg_inf)
        self.assertTrue(math.isnan(result), "inf + (-inf) = NaN")
        
        result = add(neg_inf, inf)
        self.assertTrue(math.isnan(result), "(-inf) + inf = NaN")
    
    def test_nan_values(self):
        """Test với giá trị NaN"""
        nan = float('nan')
        
        # NaN với bất kỳ số nào đều phải raise ValueError
        with self.assertRaises(ValueError, msg="add(nan, 1) should raise ValueError"):
            add(nan, 1)
        
        with self.assertRaises(ValueError, msg="add(1, nan) should raise ValueError"):
            add(1, nan)
        
        with self.assertRaises(ValueError, msg="add(nan, nan) should raise ValueError"):
            add(nan, nan)
        
        with self.assertRaises(ValueError, msg="add(nan, 0) should raise ValueError"):
            add(nan, 0)
    
    # ==================== NHÓM 4: XỬ LÝ LỖI ====================
    
    def test_string_input_errors(self):
        """Test với chuỗi không hợp lệ"""
        with self.assertRaises(TypeError, msg="add('5', 3) should raise TypeError"):
            add("5", 3)
        
        with self.assertRaises(TypeError, msg="add(5, '3') should raise TypeError"):
            add(5, "3")
        
        with self.assertRaises(TypeError, msg="add('hello', 'world') should raise TypeError"):
            add("hello", "world")
        
        with self.assertRaises(TypeError, msg="add('', 5) should raise TypeError"):
            add("", 5)
    
    def test_list_input_errors(self):
        """Test với list không hợp lệ"""
        with self.assertRaises(TypeError, msg="add([1, 2], 3) should raise TypeError"):
            add([1, 2], 3)
        
        with self.assertRaises(TypeError, msg="add(1, [2, 3]) should raise TypeError"):
            add(1, [2, 3])
        
        with self.assertRaises(TypeError, msg="add([1], [2]) should raise TypeError"):
            add([1], [2])
        
        with self.assertRaises(TypeError, msg="add([], 5) should raise TypeError"):
            add([], 5)
    
    def test_dict_input_errors(self):
        """Test với dictionary không hợp lệ"""
        with self.assertRaises(TypeError, msg="add({'a': 1}, 3) should raise TypeError"):
            add({"a": 1}, 3)
        
        with self.assertRaises(TypeError, msg="add(1, {'b': 2}) should raise TypeError"):
            add(1, {"b": 2})
        
        with self.assertRaises(TypeError, msg="add({}, 5) should raise TypeError"):
            add({}, 5)
    
    def test_none_input_errors(self):
        """Test với None không hợp lệ"""
        with self.assertRaises(TypeError, msg="add(None, 3) should raise TypeError"):
            add(None, 3)
        
        with self.assertRaises(TypeError, msg="add(3, None) should raise TypeError"):
            add(3, None)
        
        with self.assertRaises(TypeError, msg="add(None, None) should raise TypeError"):
            add(None, None)
    
    def test_boolean_input(self):
        """Test với boolean (True/False được coi là int trong Python)"""
        # Trong Python, True = 1, False = 0
        self.assertEqual(add(True, 2), 3, "True + 2 = 3")
        self.assertEqual(add(2, True), 3, "2 + True = 3")
        self.assertEqual(add(False, 5), 5, "False + 5 = 5")
        self.assertEqual(add(5, False), 5, "5 + False = 5")
        self.assertEqual(add(True, True), 2, "True + True = 2")
        self.assertEqual(add(False, False), 0, "False + False = 0")
        self.assertEqual(add(True, False), 1, "True + False = 1")
    
    # ==================== NHÓM 5: TÍNH CHẤT TOÁN HỌC ====================
    
    def test_commutative_property(self):
        """Test tính giao hoán của phép cộng (a + b = b + a)"""
        test_cases = [
            (2, 3), (-5, 7), (3.14, 2.86), (-1.5, -2.5),
            (0, 10), (100, 0), (1e6, 1e-6), (0.1, 0.2),
            (True, 5), (False, 3), (1e10, -1e10)
        ]
        
        for a, b in test_cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(add(a, b), add(b, a), f"Commutative: {a} + {b} = {b} + {a}")
    
    def test_associative_property(self):
        """Test tính kết hợp của phép cộng (a + b) + c = a + (b + c)"""
        # Test với số nguyên
        a, b, c = 2, 3, 4
        result1 = add(add(a, b), c)  # (a + b) + c
        result2 = add(a, add(b, c))  # a + (b + c)
        self.assertEqual(result1, result2, f"Associative integers: ({a} + {b}) + {c} = {a} + ({b} + {c})")
        
        # Test với số thập phân
        a, b, c = -1.5, 2.7, -0.2
        result1 = add(add(a, b), c)
        result2 = add(a, add(b, c))
        self.assertAlmostEqual(result1, result2, places=10, msg=f"Associative floats: ({a} + {b}) + {c} = {a} + ({b} + {c})")
        
        # Test với số lớn
        a, b, c = 1e6, 1e-6, 1e3
        result1 = add(add(a, b), c)
        result2 = add(a, add(b, c))
        self.assertAlmostEqual(result1, result2, places=10, msg=f"Associative large numbers")
    
    def test_identity_element_property(self):
        """Test phần tử đơn vị (a + 0 = 0 + a = a)"""
        test_values = [5, -3, 0, 3.14, -2.5, 1e6, 1e-10, True, False]
        
        for value in test_values:
            with self.subTest(value=value):
                self.assertEqual(add(value, 0), value, f"Identity: {value} + 0 = {value}")
                self.assertEqual(add(0, value), value, f"Identity: 0 + {value} = {value}")
    
    def test_inverse_element_property(self):
        """Test phần tử nghịch đảo (a + (-a) = 0)"""
        test_values = [5, -3, 3.14, -2.5, 1e6, 1e-10]
        
        for value in test_values:
            with self.subTest(value=value):
                result = add(value, -value)
                if isinstance(value, int):
                    self.assertEqual(result, 0, f"Inverse: {value} + (-{value}) = 0")
                else:
                    self.assertAlmostEqual(result, 0, places=10, msg=f"Inverse: {value} + (-{value}) = 0")


def run_comprehensive_tests():
    """
    Chạy tất cả các tests với báo cáo chi tiết
    
    Returns:
        bool: True nếu tất cả tests thành công, False nếu có lỗi
    """
    print("=" * 60)
    print("CHẠY UNIT TESTS TOÀN DIỆN CHO HÀM add(a, b)")
    print("=" * 60)
    
    # Tạo test suite
    test_suite = unittest.TestLoader().loadTestsFromTestCase(ComprehensiveAddTests)
    
    # Chạy tests với độ chi tiết cao
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Hiển thị kết quả tổng quan
    print("\n" + "=" * 60)
    print("KẾT QUẢ TỔNG QUAN:")
    print("=" * 60)
    print(f"Tổng số tests: {result.testsRun}")
    print(f"Thành công: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Thất bại: {len(result.failures)}")
    print(f"Lỗi: {len(result.errors)}")
    
    if result.failures:
        print("\nTESTS THẤT BẠI:")
        for test, traceback in result.failures:
            print(f"- {test}: {traceback}")
    
    if result.errors:
        print("\nTESTS CÓ LỖI:")
        for test, traceback in result.errors:
            print(f"- {test}: {traceback}")
    
    print("=" * 60)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    """
    Điểm vào chính của chương trình test
    
    Cách chạy:
    python comprehensive_add_tests.py
    
    Kết quả:
    - Hiển thị chi tiết từng test case
    - Báo cáo tổng quan về kết quả
    - Trả về mã thoát 0 nếu thành công, 1 nếu thất bại
    """
    success = run_comprehensive_tests()
    sys.exit(0 if success else 1)
