import tkinter as tk
from tkinter import messagebox, filedialog

image_path=""
ADMIN_PASSWORD="admin123"

# Priority system
def get_priority(issue):

    issue=issue.lower()

    if "pothole" in issue or "water" in issue:
        return "HIGH"
    elif "garbage" in issue:
        return "MEDIUM"
    else:
        return "LOW"


# Progress calculation
def get_progress(status):

    status=status.lower()

    if status=="reported":
        return 20
    elif status=="verified":
        return 40
    elif status=="work started":
        return 60
    elif status=="in progress":
        return 80
    elif status=="resolved":
        return 100
    else:
        return 0


# Upload image
def upload_image():

    global image_path

    image_path=filedialog.askopenfilename(
        title="Select Image",
        filetypes=[("Image Files","*.png *.jpg *.jpeg")]
    )

    messagebox.showinfo("Image Selected",image_path)


# Report issue
def report_issue():

    f=open("issue.txt","a+")
    f.seek(0)
    lines=f.readlines()

    state=state_box.get()
    city=city_box.get()
    address=address_box.get()
    issue=issue_box.get()

    priority=get_priority(issue)

    issueid=len(lines)+1

    issue_details={
        "ISSUE_ID":issueid,
        "ISSUE":issue,
        "STATE":state,
        "CITY":city,
        "ADDRESS":address,
        "PRIORITY":priority,
        "STATUS":"Reported",
        "EXPECTED_DATE":"Not Assigned",
        "TIMELINE":["Reported"]
    }

    f=open("issue.txt","a")
    f.write(str(issue_details)+"\n")
    f.close()

    messagebox.showinfo("Success",f"Issue submitted.\nYour Issue ID is {issueid}")


# Track issue
def track_issue():

    issueid=track_box.get()

    f=open("issue.txt","r")
    lines=f.readlines()
    f.close()

    for line in lines:

        issue=eval(line.strip())

        if str(issue["ISSUE_ID"])==issueid:

            if issue["EXPECTED_DATE"]=="Not Assigned":

                messagebox.showinfo(
                    "Issue Status",
                    "Issue has been reported.\nWaiting for authority verification."
                )
                return

            progress=get_progress(issue["STATUS"])

            tracker=tk.Toplevel(win)
            tracker.title("Issue Tracker")
            tracker.geometry("420x320")

            tk.Label(tracker,text=f"Issue : {issue['ISSUE']}",font=("Arial",12,"bold")).pack()

            tk.Label(tracker,text=f"Priority : {issue['PRIORITY']}",fg="red").pack()

            tk.Label(tracker,text=f"Status : {issue['STATUS']}").pack()

            tk.Label(tracker,text=f"Completion Date : {issue['EXPECTED_DATE']}").pack(pady=5)

            tk.Label(tracker,text="Progress",font=("Arial",12,"bold")).pack(pady=5)

            canvas=tk.Canvas(tracker,width=300,height=30)
            canvas.pack()

            canvas.create_rectangle(0,0,300,30,outline="black")

            fill_width=3*progress
            canvas.create_rectangle(0,0,fill_width,30,fill="green")

            tk.Label(tracker,text=f"{progress}% completed").pack()

            timeline="\n".join(issue["TIMELINE"])

            tk.Label(tracker,text="Timeline:",font=("Arial",11,"bold")).pack(pady=5)
            tk.Label(tracker,text=timeline).pack()

            return

    messagebox.showerror("Error","Issue ID not found")


# Authority login
def authority_login():

    login=tk.Toplevel(win)
    login.title("Authority Login")
    login.geometry("300x200")

    tk.Label(login,text="Authority Login",font=("Arial",14,"bold")).pack(pady=10)

    tk.Label(login,text="Enter Password").pack()

    password=tk.Entry(login,show="*")
    password.pack()

    def check():

        if password.get()==ADMIN_PASSWORD:
            login.destroy()
            authority_dashboard()
        else:
            messagebox.showerror("Error","Incorrect password")

    tk.Button(login,text="Login",command=check).pack(pady=10)


# Authority dashboard
def authority_dashboard():

    dash=tk.Toplevel(win)
    dash.title("Authority Dashboard")
    dash.geometry("800x500")

    tk.Label(dash,text="Authority Issue Dashboard",font=("Arial",16,"bold")).pack(pady=10)

    table=tk.Frame(dash)
    table.pack()

    headers=["ID","Issue","City","Priority","Status","Completion"]

    for col,h in enumerate(headers):

        tk.Label(
            table,
            text=h,
            bg="blue",
            fg="black",
            width=15,
            font=("Arial",11,"bold")
        ).grid(row=0,column=col)


    f=open("issue.txt","r")
    lines=f.readlines()
    f.close()

    row=1

    for line in lines:

        issue=eval(line.strip())

        tk.Label(table,text=issue["ISSUE_ID"]).grid(row=row,column=0)
        tk.Label(table,text=issue["ISSUE"]).grid(row=row,column=1)
        tk.Label(table,text=issue["CITY"]).grid(row=row,column=2)
        tk.Label(table,text=issue["PRIORITY"]).grid(row=row,column=3)
        tk.Label(table,text=issue["STATUS"]).grid(row=row,column=4)
        tk.Label(table,text=issue["EXPECTED_DATE"]).grid(row=row,column=5)

        row+=1


    tk.Label(dash,text="Update Issue",font=("Arial",14,"bold")).pack(pady=10)

    tk.Label(dash,text="Issue ID").pack()
    issue_id=tk.Entry(dash)
    issue_id.pack()

    tk.Label(dash,text="New Status").pack()
    status=tk.Entry(dash)
    status.pack()

    tk.Label(dash,text="Completion Date").pack()
    date=tk.Entry(dash)
    date.pack()


    def update():

        f=open("issue.txt","r")
        lines=f.readlines()
        f.close()

        updated=[]

        for line in lines:

            issue=eval(line.strip())

            if str(issue["ISSUE_ID"])==issue_id.get():

                issue["STATUS"]=status.get()
                issue["EXPECTED_DATE"]=date.get()
                issue["TIMELINE"].append(status.get())

            updated.append(issue)

        f=open("issue.txt","w")

        for i in updated:
            f.write(str(i)+"\n")

        f.close()

        messagebox.showinfo("Updated","Issue updated successfully")


    tk.Button(dash,text="Update Issue",bg="orange",fg="black",command=update).pack(pady=10)


# Main window
win=tk.Tk()

win.title("SMART CITY ISSUE TRANSPARENCY SYSTEM")

win.geometry("650x650")

tk.Label(
win,
text="SMART CITY ISSUE TRANSPARENCY SYSTEM",
font=("Arial",20,"bold")
).pack(pady=20)


tk.Label(
win,
text="Priority Rules: HIGH → pothole / water | MEDIUM → garbage | LOW → others",
font=("Arial",12)
).pack(pady=5)


frame=tk.Frame(win)
frame.pack(pady=10)

tk.Label(frame,text="State").grid(row=0,column=0,pady=5)
state_box=tk.Entry(frame,width=35)
state_box.grid(row=0,column=1)

tk.Label(frame,text="City").grid(row=1,column=0,pady=5)
city_box=tk.Entry(frame,width=35)
city_box.grid(row=1,column=1)

tk.Label(frame,text="Address").grid(row=2,column=0,pady=5)
address_box=tk.Entry(frame,width=35)
address_box.grid(row=2,column=1)

tk.Label(frame,text="Issue").grid(row=3,column=0,pady=5)
issue_box=tk.Entry(frame,width=35)
issue_box.grid(row=3,column=1)


tk.Button(win,text="Upload Image",bg="purple",fg="black",width=22,command=upload_image).pack(pady=6)

tk.Button(win,text="Submit Issue",bg="green",fg="black",width=22,command=report_issue).pack(pady=6)


tk.Label(win,text="Track Your Issue",font=("Arial",14,"bold")).pack(pady=15)

track_box=tk.Entry(win,width=25)
track_box.pack()

tk.Button(win,text="Track Issue",bg="blue",fg="black",width=20,command=track_issue).pack(pady=6)


tk.Button(win,text="Authority Dashboard",bg="blue",fg="black",width=25,command=authority_login).pack(pady=20)

win.mainloop()