import sqlite3

# STEP 1: CONNECT TO DATABASE
conn = sqlite3.connect("clinic_appointments.db")
cursor = conn.cursor()

print("Connected to database successfully")

# STEP 2: CREATE TABLES
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doctor_id INTEGER,
    patient_id INTEGER,
    date TEXT,
    treatment TEXT,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id),
    FOREIGN KEY (patient_id) REFERENCES patients(id)
)
""")

print("Tables created successfully")

# STEP 3: INSERT DATA
cursor.execute("INSERT INTO patients (name) VALUES ('John Doe')")
cursor.execute("INSERT INTO patients (name) VALUES ('Alice')")

cursor.execute("INSERT INTO doctors (name) VALUES ('Dr. Smith')")
cursor.execute("INSERT INTO doctors (name) VALUES ('Dr. Brown')")

cursor.execute("""
INSERT INTO appointments (doctor_id, patient_id, date, treatment)
VALUES (1, 1, '2026-03-23', 'Checkup')
""")

print("Data inserted successfully")

# STEP 4: QUERY DATA
cursor.execute("""
SELECT patients.name, doctors.name, appointments.date, appointments.treatment
FROM appointments
JOIN patients ON appointments.patient_id = patients.id
JOIN doctors ON appointments.doctor_id = doctors.id
""")

rows = cursor.fetchall()

print("\nAppointments:")
for row in rows:
    print(f"Patient: {row[0]}, Doctor: {row[1]}, Date: {row[2]}, Treatment: {row[3]}")

# STEP 5: SAVE & CLOSE
conn.commit()
conn.close()

print("\nConnection closed")
