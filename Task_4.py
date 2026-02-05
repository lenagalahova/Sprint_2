class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours=None, rest_days=None, email=None):
        if hours is not None:
            return cls(name, hours, rest_days, email)
        else:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours=None, rest_days=None, email=None):
        if email is not None:
            return cls(name, hours, rest_days, email)
        else:
            email = f"{name}@email.com"
            return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, hourly_payment):
        cls.hourly_payment = hourly_payment

    def salary(self):
        return self.hours * self.hourly_payment


emp1 = EmployeeSalary.get_hours(name="Elena", rest_days=5)
print(f"Зарплата в неделю: {emp1.salary()}")
print(f"Email: {emp1.email}")
print(f"Рабочие часы: {emp1.hours}")
emp2 = EmployeeSalary.get_email(name="ElenaGalahova", hours=20, rest_days=3)
print(f"Зарплата в неделю: {emp2.salary()}")
print(f"Email: {emp2.email}")
print(f"Рабочие часы: {emp2.hours}")
