from student_module import Student, GraduateStudent

# Create Student Object
s1 = Student("Syed Hassan Ali", 22, "F041", "OPEN SOURCE", 85)
print("----- Student Details -----")
s1.display_student()

print("\n")

# Create Graduate Student Object
g1 = GraduateStudent("MOHSIN", 23, "6171", "AI", 90, "Machine Learning")
print("----- Graduate Student Details -----")
g1.display_research()