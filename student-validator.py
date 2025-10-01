# student_validator.py

def get_student_name():
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name
        print("❌ Name cannot be empty!")

def get_student_age():
    while True:
        try:
            age = int(input("Enter student age: "))
            if age > 0:
                return age
            else:
                print("❌ Age must be positive.")
        except ValueError:
            print("❌ Invalid input. Enter a number.")

students = []
for i in range(3):
    name = get_student_name()
    age = get_student_age()
    students.append({"name": name, "age": age})

print("\n✅ Student Records:")
for s in students:
    print(f"Name: {s['name']}, Age: {s['age']}")
