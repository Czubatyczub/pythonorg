from student import student

def main():
    student1 = student(1, "Andrzej", "Duda", "1410")
    student1.add_grade(10)
    print(student1.to_string())
    student1.add_grade(3.0)
    student1.add_grade(4.5)
    print(student1.to_string())

if __name__ == "__main__":
    main()