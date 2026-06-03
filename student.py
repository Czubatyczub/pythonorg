class student:
    def __init__(self, id: int, firstname: str, last_name: str, birth_day:str):
        self.id = id
        self.firstname = firstname
        self.lastname = last_name
        self.birth_day = birth_day
        self.grades = []
    def add_grade(self, grade:float):
        if 2.0 <= grade <= 3.0:
            self.grades.append(grade)
    def get_avg_grade(self) -> float:
        if len(self.grades) == 0:
            return 0.0
        return sum(self.grades) / len(self.grades)
    def to_string(self) -> str:
        return f"{self.firstname} {self.lastname}, rok urodzenia:{self.birth_day}, średnia ocen:{self.get_avg_grade()}"



