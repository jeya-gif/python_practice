from database import get_db_connection


# CREATE
def create_student(student):
    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO Students (Name, Age, Department)
    VALUES (?, ?, ?)
    """

    cursor.execute(query,
                   (student.name,
                    student.age,
                    student.department))

    conn.commit()
    cursor.close()
    conn.close()


# READ
def get_all_students():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Students")
    rows = cursor.fetchall()

    students = []
    for row in rows:
        students.append({
            "id": row[0],
            "name": row[1],
            "age": row[2],
            "department": row[3]
        })

    cursor.close()
    conn.close()

    return students


# UPDATE
def update_student(student_id, student):
    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    UPDATE Students
    SET Name=?, Age=?, Department=?
    WHERE ID=?
    """

    cursor.execute(query,
                   (student.name,
                    student.age,
                    student.department,
                    student_id))

    conn.commit()
    cursor.close()
    conn.close()


# DELETE
def delete_student(student_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    query = "DELETE FROM Students WHERE ID=?"

    cursor.execute(query, (student_id,))
    conn.commit()

    cursor.close()
    conn.close()
