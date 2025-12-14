from abc import ABC, abstractmethod

# sebelum melakukan refactoring
# ValidatorManager memiliki lebih dari satu tanggung jawab.
class ValidatorManager:
    def validate(self, student, course):
        # Validasi SKS
        if student.total_sks >= 144:
            return "DITOLAK: SKS melebihi batas"


        # Validasi prasyarat
        if course.prerequisite is not None:
            if course.prerequisite not in student.completed_courses:
                return "DITOLAK: Prasyarat belum terpenuhi"


        # Validasi IPK
        if student.gpa < 2.5:
            return "DITOLAK: IPK tidak mencukupi"


        return "DITERIMA"

# Implementasi DIP dan OCP
class Validator(ABC):
    @abstractmethod
    def validate(self, student, course):
        pass

# Validasi SKS
class SKSvalidator(Validator):
    def validate(self, student, course):
        if student.total_sks >= 144 :
            return "Ditolak: SKS melebihi batas"
        return None
    
# Validasi persyaratan matkul
class PrerequisiteValidator(Validator):
    def validate(self, student, course):
        if course.prerequisite and course.prerequisite not in student.completed_courses:
            return "Ditolak: Prasyarat belum dipenuhi"
        return None

# Validasi IPK
class IPKValidator(Validator):
    def validate(self,student, course):
        if student.IPK < 2.8:
            return "Ditolak: IPK tidak mencukupi"
        return None
# Sekarang setiap kelas hanya memiliki satu tanggung jawab 
# tanpa memengaruhi class lain sesuai dengan SRP

# Penerapan DIP karena RegistrationValidator bergantung pada abstraksi Validator
# OCP diterapkan karena kita bisa menambah validator baru tanpa mengubah kode RegistrationValidator
class RegistrationValidator:
    def __init__(self, validators):
        self.validators = validators

    def validate(self,student,course):
        for validator in self.validators:
            result = validator.validate(student,course)
            if result:
                return result
        return "Registrasi Diterima"
        

# Pembuktian OCP(Menambahkan aturan baru tanpa merubah kode lama)
class PaymentValidator(Validator):
    def validate(self,student,course):
        if not student.is_paid:
            return "Ditolak: Pembayaran belum lunas"
        return None

# Membuat Objek
class Student:
    def __init__(self, total_sks, completed_courses, IPK, is_paid):
        self.total_sks = total_sks
        self.completed_courses = completed_courses
        self.IPK = IPK
        self.is_paid = is_paid


class Course:
    def __init__(self, name, prerequisite=None):
        self.name = name
        self.prerequisite = prerequisite

# Program utama
student = Student(
    total_sks=120,
    completed_courses=["Algoritma", "Struktur Data"],
    IPK=2.5,
    is_paid=True
)

course = Course(
    name="Pemrograman Lanjut",
    prerequisite="Struktur Data"
)

validators = [
    SKSvalidator(),
    PrerequisiteValidator(),
    IPKValidator(),
    PaymentValidator()
]

Validator = RegistrationValidator(validators)
result = Validator.validate(student, course)

print(result)