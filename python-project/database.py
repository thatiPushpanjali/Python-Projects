import mysql.connector
from datetime import datetime

class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Mahadev@123",  # <-- mee password
            database="student_system",
            auth_plugin="mysql_native_password"
        )
        self.cur = self.conn.cursor()

    # ---------- ADD ----------
    def insert_student(self, roll_no, name, degree, gpa):
        sql = """
        INSERT INTO students (roll_no, name, degree, gpa)
        VALUES (%s, %s, %s, %s)
        """
        self.cur.execute(sql, (roll_no, name, degree, gpa))
        self.conn.commit()

    # ---------- SELECT ----------
    def select_student(self, roll_no):
        sql = "SELECT roll_no, name, degree, gpa FROM students WHERE roll_no=%s"
        self.cur.execute(sql, (roll_no,))
        return self.cur.fetchone()

    # ---------- UPDATE + AUDIT ----------
    def update_student(self, roll_no, name, degree, new_gpa, updated_by):
        self.cur.execute(
            "SELECT gpa FROM students WHERE roll_no=%s",
            (roll_no,)
        )
        row = self.cur.fetchone()

        if row is None:
            return False

        old_gpa = row[0]

        self.cur.execute("""
        UPDATE students
        SET name=%s, degree=%s, gpa=%s
        WHERE roll_no=%s
        """, (name, degree, new_gpa, roll_no))

        self.cur.execute("""
        INSERT INTO update_log
        (roll_no, updated_by, updated_on, old_gpa, new_gpa)
        VALUES (%s, %s, %s, %s, %s)
        """, (
            roll_no,
            updated_by,
            datetime.now(),
            old_gpa,
            new_gpa
        ))

        self.conn.commit()
        return True

    # ---------- DELETE ----------
    def delete_student(self, roll_no):
        self.cur.execute("DELETE FROM students WHERE roll_no=%s", (roll_no,))
        self.conn.commit()
