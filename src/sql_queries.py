INSERT_ROOMS_QUERY = """
    INSERT INTO rooms (id, name) 
    VALUES %s 
    ON CONFLICT (id) DO NOTHING
"""

INSERT_STUDENTS_QUERY = """
    INSERT INTO students (birthday, id, name, room_id, sex) 
    VALUES %s 
    ON CONFLICT (id) DO NOTHING
"""