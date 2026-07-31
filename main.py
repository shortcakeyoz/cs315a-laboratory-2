from fastapi import FastAPI

app = FastAPI()

student_list = ["Bickoy", "Tamon", "Brandon"]

@app.get("/student/{student_id}")
async def get_student(student_id: int):
   return {"student_name": student_list[student_id]}



@app.post("/student/{student_id}")
async def add_student(student_name: str):
  student_list.append(student_name)
  return {f"message: Student {student_name} added successfully"}