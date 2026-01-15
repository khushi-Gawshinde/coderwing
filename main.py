import tkinter as tk
import mysql.connector
from tkinter import messagebox

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="company"
)
cur = db.cursor()
def Add():
    cur.execute("INSERT INTO EMPLOYEES VALUES(%s,%s,%s,%s)",
        (e1.get(),e2.get(),e3.get(),e4.get())
    )
    db.commit()
def promote():
    cur.execute("UPDATE EMPLOYEES SET Salary =salary+ 5000 where e_id=%s",(e1.get(),))
    db.commit()
def remove():
    cur.execute("DELETE FROM EMPLOYEES where e_id=%s",(e1.get(),))
    db.commit()
def show():
    cur.execute("select * from EMPLOYEES")
    t.delete("1.0",tk.END)
    for i in cur.fetchall():
        t.insert(tk.END,f"{i}\n")
root=tk.Tk()
root.title("EMS")
e1=tk.Entry(root);e1.pack()
e2=tk.Entry(root);e2.pack()
e3=tk.Entry(root);e3.pack()
e4=tk.Entry(root);e4.pack()
tk.Button(root,text='Add',command=Add).pack()
tk.Button(root,text='promote',command=promote).pack()
tk.Button(root,text='remove',command=remove).pack()
tk.Button(root,text='show',command=show).pack()
t=tk.Text(root,height=6)
t.pack()
root.mainloop()



