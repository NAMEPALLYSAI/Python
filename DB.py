from fastapi import FastAPI

app = FastAPI()
@app.get("/uni/{uid}")

def db_connection(uid:int):

    import pymysql
    con = pymysql.connect(user = "root",
                        host = "localhost",
                        database = "fastapi",
                        password = "MyNewPassword123!")

    c = con.cursor()

    sql = "select * from univ"

    c.execute(sql)

    data = c.fetchall()
    for i in data:
        if i[0] == uid:
            return i
    return "Not Found"