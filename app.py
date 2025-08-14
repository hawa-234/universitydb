from flask import Flask,render_template,redirect,request
from supabase import create_client, Client
url='https://yatvitblfmigcmmbeirl.supabase.co'
key='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InlhdHZpdGJsZm1pZ2NtbWJlaXJsIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTQ5MjMwMjUsImV4cCI6MjA3MDQ5OTAyNX0.9wF_gOfyo2TZy7jSQOUZ6QTk3lsXy89c4p1jB-zL2fI'
supabase: Client = create_client(url, key)
app = Flask(__name__)
@app.route('/')
def index():
  data = supabase.table('department').select('*').execute()
  students = data.data
  return render_template("index.html", students=students)
@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form['name']
    supabase.table('department').insert({
    'name': name,
    }).execute()
    return redirect('/')
@app.route('/delete_student/<int:id>')
def delete_student(id):
    supabase.table('department').delete().eq('id', id).execute()
    return redirect('/')
@app.route('/edit_student/<int:id>',methods=['GET'])
def edit_student(id):
    student =supabase.table('department').select('*').eq('id',id).single().execute().data
    return render_template("edit.html", student=student)
@app.route('/update_student/<int:id>', methods=['POST'])
def update_student(id):
    name = request.form['name']
    faculty = request.form['faculty']
    supabase.table('department').update({
    'name': name,
    }).eq('id', id).execute()
    return redirect('/')
if __name__ == "__main__":
 app.run(debug=True)