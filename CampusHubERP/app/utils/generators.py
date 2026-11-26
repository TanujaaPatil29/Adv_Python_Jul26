def id_generator(prefix):
    count = 0

    def generate():
        nonlocal count
        count += 1
        return f"{prefix}{count:03d}"

    return generate


student_id = id_generator("ST")
faculty_id = id_generator("FC")
course_id = id_generator("CS")