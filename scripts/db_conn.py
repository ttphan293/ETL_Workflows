import oracledb

    # Replace with your actual credentials and connection string
    # Connection string can be a TNS alias, Easy Connect string, or connect descriptor
    try:
        connection = oracledb.connect(user="your_username", password="your_password", dsn="your_dsn")
        print("Successfully connected to Oracle Database!")
    except oracledb.Error as e:
        error, = e.args
        print(f"Error connecting to database: {error.message}")
        exit()

    # Create Cursor object      
    cursor = connection.cursor()

    # SELECT SQL Statements
    query = "SELECT employee_id, first_name, last_name FROM employees WHERE department_id = :dept_id"
    cursor.execute(query, dept_id=50) # Using bind variables for security and performance
        
    # Fetching results
    for row in cursor:
        print(f"Employee ID: {row[0]}, Name: {row[1]} {row[2]}")    


    #Insert/Update/DELETE SQL Statements
    insert_query = "INSERT INTO departments (department_id, department_name) VALUES (:dept_id, :dept_name)"
    cursor.execute(insert_query, dept_id=280, dept_name="Marketing")
    connection.commit() # Commit changes to the database
    print("Record inserted successfully.")


    #Close cursor and connection
    cursor.close()
    connection.close()
    print("Database connection closed.")