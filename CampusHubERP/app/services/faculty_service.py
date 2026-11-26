from app.utils.decorators import log_decorator, time_decorator

faculty_members = []


@log_decorator
@time_decorator
def add_faculty(faculty):
    faculty_members.append(faculty)
    print("Faculty added successfully")


@log_decorator
@time_decorator
def remove_faculty(faculty_id):
    global faculty_members
    faculty_members = [
        f for f in faculty_members if f.faculty_id != faculty_id
    ]
    print("Faculty removed")


@log_decorator
@time_decorator
def update_faculty(faculty_id, **updates):
    for f in faculty_members:
        if f.faculty_id == faculty_id:
            for key, value in updates.items():
                setattr(f, key, value)
            print("Faculty updated")
            return
    print("Faculty not found")


@log_decorator
@time_decorator
def list_faculty(department=None):
    records = faculty_members

    if department:
        records = list(filter(
            lambda f: f.department == department, records
        ))

    records = sorted(records, key=lambda f: f.name)

    for name in map(lambda f: f.name.upper(), records):
        print(name)

    return records