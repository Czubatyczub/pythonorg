import unittest
from student import Student
class TestStudent(unittest.TestCase):
    def setUp(self):
        self.student = Student(1, "Imię", "Nazwisko", 2137)

    # Test 1: Dodanie wartości minimalnej jako oceny
    def test_add_grade_minimum(self):
        self.student.add_grade(2.0)
        self.assertIn(2.0, self.student.grades)

    # Test 2: Dodanie wartości maksymalnej jako oceny
    def test_add_grade_maximum(self):
        self.student.add_grade(5.0)
        self.assertIn(5.0, self.student.grades)

    # Test 3: Dodanie wartośći poniżej zakresu jako oceny
    def test_add_grade_below(self):
        self.student.add_grade(-5.0)
        self.assertNotIn(-5.0, self.student.grades)

    # Test 4: Dodanie wartości powyżej zakresu jako oceny
    def test_add_grade_above(self):
        self.student.add_grade(6.0)
        self.assertNotIn(6.0, self.student.grades)

    # Test 5: Średnia bez ocen
    def test_add_grade_avg(self):
        result = self.student.get_avg_grade()
        self.assertEqual(result, 'Brak danych')

    # Test 6: Średnia z jednej oceny
    def test_add_grade_average_one_grade(self):
        self.student.add_grade(5.0)
        result = self.student.get_avg_grade()
        self.assertEqual(result, 5.0)

    # Test 7: Średnia z wielu ocen
    def test_add_grade_average_two_grades(self):
        self.student.add_grade(3.0)
        self.student.add_grade(4.0)
        result = self.student.get_avg_grade()
        self.assertEqual(result, 3.5)

    if __name__ == '__main__':
        unittest.main()