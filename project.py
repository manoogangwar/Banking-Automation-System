from tkinter import Tk,Label,Frame,Entry,Button,messagebox,simpledialog,filedialog
from tkinter.ttk import Combobox
import time
from PIL import Image,ImageTk
import autotable_creation
import random
import mysql.connector
import gmail
from tkintertable import TableCanvas,TableModel
import re

win=Tk()
win.title('my project')
win.state('zoomed')
win.resizable(width=False,height=False)
win.configure(bg='powder blue')

header_title=Label(win,text="Banking Automation",font=('arial',50,'bold','underline'),bg='powder blue')
header_title.pack()

current_date=time.strftime('%d-%b-%Y')

header_date=Label(win,text=f'Today{current_date}',font=('arial',20,'bold'),bg='powder blue',fg='blue')
header_date.pack(pady=10)

footer_title=Label(win,text="By:Munendra Gangwar\nEmail:Manugangwar.dev@gmail.com",font=('arial',20,'bold'),bg='powder blue')
footer_title.pack(side='bottom')

img = Image.open(r"projects/banking_project/Assets/logo.png").resize((200, 150))
bitmap_img=ImageTk.PhotoImage(img,master=win)


logo_label=Label(win,image=bitmap_img)
logo_label.place(relx=0,rely=0)

def main_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=2,) 
    frm.configure(bg='pink')
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)
    
    global cap
    cap=''
    def genrate_captcha():
        global cap
        d=str(random.randint(0,9 ))
        cap=cap+d
        ch=chr(random.randint(65,91))
        cap=cap+ch
        
        d=str(random.randint(0,9 ))
        cap=cap+d
        ch=chr(random.randint(65,91))
        cap=cap+ch
        
        d=str(random.randint(0,9 ))
        cap=cap+d
        ch=chr(random.randint(65,90))
        cap=cap+ch
        
        return cap
    
    def login_click():
        global uacn
        uacn=acn_entry.get()
        upass=pass_entry.get()
        urole=role_cb.get()
        
        if len(uacn)==0 or len(upass)==0:
            messagebox.showerror("login","ACN or pass can't be empty")
            return
    
        if captcha_entry.get()!=cap:
            messagebox.showerror("login","Invalid captcha")
            return
        uacn=int(uacn)
        if uacn==0 and upass=="admin" and urole=="Admin":
            frm.destroy()
            welcome_admin_screen()
        elif urole == 'user':
            mydb = mysql.connector.connect(
                host='localhost',
                user='root',
                password='manu1999',
                database='banking_db'
            )
            mycursor= mydb.cursor()
            mycursor.execute('select * from users where users_acno=%s and users_pass=%s',(uacn,upass))
            tup=mycursor.fetchone()
            mycursor.close()
            mydb.close()
            if tup == None:
                messagebox.showerror('login','Invalid ACN/pass')
            else:
                global uname
                uname = tup[2]
                frm.destroy()
                welcome_user_screen()
        else:
            messagebox.showerror('login','Invalid ACN/pass')
            
    def reset():
            acn_entry.delete(0,"end")
            pass_entry.delete(0,"end")
            acn_entry.focus()
    
    acn_label=Label(frm,font=('arial',20,'bold'),bg='pink',text='ACN')
    acn_label.place(relx=.3,rely=.1)
    
    acn_entry=Entry(frm,font=('arial',20,'bold'),bd=5)
    acn_entry.place(relx=.4,rely=.1)
    acn_entry.focus()
    
    pass_label=Label(frm,font=('arial',20,'bold'),bg='pink',text='Pass')
    pass_label.place(relx=.3,rely=.2)
    
    pass_entry=Entry(frm,font=('arial',20,'bold'),bd=5,show='*')
    pass_entry.place(relx=.4,rely=.2)
    
    role_label=Label(frm,font=('arial',20,'bold'),bg='pink',text='Role')
    role_label.place(relx=.3,rely=.3)
    
    role_cb=Combobox(frm,font=('arial',20,'bold'),values=['user','Admin'])
    role_cb.current(0)
    role_cb.place(relx=.4,rely=.3)
    
    gen_captcha_label=Label(frm,font=('arial',20,'bold'),bg='white',fg='green',text=genrate_captcha())
    gen_captcha_label.place(relx=.47,rely=.4)
    
    captcha_label=Label(frm,font=('arial',20,'bold'),bg='pink',text='captcha')
    captcha_label.place(relx=.3,rely=.5)
    
    captcha_entry=Entry(frm,font=('arial',20,'bold'),bd=5)
    captcha_entry.place(relx=.4,rely=.5)
    
    login_btn =Button(frm,text='login',font=('arial',20,'bold'),bg='powder blue',bd = 5,command=login_click)
    login_btn.place(relx=.43,rely=.65)
    
    reset_btn =Button(frm,command=reset,text='reset',font=('arial',20,'bold'),bg='powder blue',bd = 5)
    reset_btn.place(relx=.52,rely=.65)
    
    forget_btn =Button(frm,command=forget_password_screen,width=18,text='forget password',font=('arial',20,'bold'),bg='powder blue',bd = 5)
    forget_btn.place(relx=.4,rely=.8)
    
def welcome_admin_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=2) 
    frm.configure(bg='red')
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)
    
    def logout_click():
        resp =messagebox.askyesno('logout','Do you want to logout,kindly confrim?' )
        if resp:
            frm.destroy()
            main_screen()
        
    def create_click():
        ifrm = Frame(frm,highlightbackground='black',highlightthickness=2) 
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.7)
        
        def open_acn():
            uname=name_entry.get()
            umob=mob_entry.get()
            uemail=email_entry.get()
            uadhar=Adhar_entry.get()
            ubal=0
            upass=str(random.randint(100000,999999))
            
            if len(uname)==0 or len(umob)==0 or len(uemail)==0 or len(uadhar)==0:
                messagebox.showerror('create','empty fields are not allowed')
                return
            
            if not re.fullmatch('[a-zA-Z ]+',uname):
                messagebox.showerror('create','Kindly enter valid name')
                return
            
            if not re.fullmatch('[6-9][0-9]{9}',umob):
                messagebox.showerror('create','Kindly enter valid mobile no')
                return
            
            if not re.fullmatch('[a-z0-9_.]+@[a-z]+[.][a-z]+',uemail):
                messagebox.showerror('create','Kindly enter valid email id')
                return
            
            if not re.fullmatch('[0-9]{12}',uadhar):
                messagebox.showerror('create','Kindly enter valid adhar no')
                return
            
            mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="manu1999",
                database="banking_db"
            )
            mycursor=mydb.cursor()
            mycursor.execute('insert into users(users_pass,users_name,users_mob,users_email,users_bal,users_adhar,users_opendate)values(%s,%s,%s,%s,%s,%s,%s)',(upass,uname,umob,uemail,ubal,uadhar,current_date))
            mydb.commit()
            
            mycursor=mydb.cursor()
            mycursor.execute('select max(users_acno) from users')
            tup=mycursor.fetchone()
            uacn=tup[0]
            mycursor.close()
            mydb.close()
            
            try:
                gmail_con=gmail.GMail('gangwarm900@gmail.com','giem hdfl zone zouc')
                umsg=f'''Hello,{uname}
                Welcome to sbi bank
                Your ACN is:{uacn}
                Your pass is:{upass}
                Kindly change your password when you login first time
                thanks
                '''
                msg=gmail.Message(to=uemail,subject='Account Opened',text=umsg)
                gmail_con.send(msg)
                messagebox.showinfo('open acn','account created sussesfully!')
            except:
                messagebox.showerror('open acn','something went worng')
                
             
        
        title_ifrm=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='This is create user screen',fg='purple')
        title_ifrm.pack()
        
        name_lebel=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='Name',fg='blue')
        name_lebel.place(relx=.1,rely=.2)
        
        name_entry=Entry(ifrm,font=('arial',15),bd=5,bg='pink')
        name_entry.place(relx=.1,rely=.27)
        name_entry.focus()
        
        mob_lebel=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='Mobile',fg='blue')
        mob_lebel.place(relx=.1,rely=.4)
        
        mob_entry=Entry(ifrm,font=('arial',15),bd=5,bg='pink')
        mob_entry.place(relx=.1,rely=.47)
        
        email_lebel=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='Email id',fg='blue')
        email_lebel.place(relx=.6,rely=.2)
        
        email_entry=Entry(ifrm,font=('arial',15),bd=5,bg='pink')
        email_entry.place(relx=.6,rely=.27)
        
        
        Adhar_lebel=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='Adhar No',fg='blue')
        Adhar_lebel.place(relx=.6,rely=.4)
        
        Adhar_entry=Entry(ifrm,font=('arial',15),bd=5,bg='pink')
        Adhar_entry.place(relx=.6,rely=.47)
        
        open_btn =Button(ifrm,command=open_acn,text='open account',font=('arial',20,'bold'),bg='powder blue',bd = 5)
        open_btn.place(relx=.3,rely=.7)
    
        reset_btn =Button(ifrm,text='reset',font=('arial',20,'bold'),bg='powder blue',bd = 5)
        reset_btn.place(relx=.6,rely=.7)
        
        
    def view_click():
        ifrm = Frame(frm,highlightbackground='black',highlightthickness=2) 
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.7)
        
        title_ifrm=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='This is view user screen',fg='purple')
        title_ifrm.pack()
        
        frame = Frame(ifrm)
        frame.pack(fill='both', expand=True)
        
        model = TableModel()

        data = {}
        i = 1
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="manu1999",
            database="banking_db"
        )
        mycursor = mydb.cursor()
        mycursor.execute("SELECT * FROM users ")

        for tup in mycursor:
            data[str(i)] = {
                "Acno": tup[0],
                "Balence": tup[5],
                "Adhar": tup[6],
                "opendate": tup[7],
                "Email": tup[4],
                "Mob":tup[3]
            }
            i += 1

        mycursor.close()
        mydb.close()

        # Data ko import karna
        model.importDict(data)

        table = TableCanvas(frame, model=model, editable=False)
        table.show()
        
        
    def delete_click():
        ifrm = Frame(frm,highlightbackground='black',highlightthickness=2) 
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.7)
        
        title_ifrm=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='This is delete user screen',fg='purple')
        title_ifrm.pack()
        
        def delete_db():
            uacn=acn_entry.get()
            mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="manu1999",
                database="banking_db" 
            )
            #create cursor 
            mycursor = mydb.cursor()
            mycursor.execute("delete from users where users_acno=%s",(uacn,))
            mydb.commit()
            mycursor.close()
            messagebox.showinfo("delete",f'user with ann{uacn} deleted')
        
        acn_lebel=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='ACN',fg='blue')
        acn_lebel.place(relx=.3,rely=.3)
        
        acn_entry=Entry(ifrm,font=('arial',15),bd=5,bg='pink')
        acn_entry.place(relx=.3,rely=.37)
        acn_entry.focus()
        
        delete_btn =Button(ifrm,command=delete_db,text='delete',font=('arial',20,'bold'),bg='powder blue',bd = 5)
        delete_btn.place(relx=.3,rely=.6)
    
        reset_btn =Button(ifrm,text='reset',font=('arial',20,'bold'),bg='powder blue',bd = 5)
        reset_btn.place(relx=.5,rely=.6)
        
    
    wel_label=Label(frm,font=('arial',20,'bold'),bg='red',text='Welcome,Admin',fg='blue')
    wel_label.place(relx=0,rely=0)
    
    logout_btn =Button(frm,command=logout_click,width=18,text='logout',font=('arial',20,'bold'),bg='powder blue',bd = 5)
    logout_btn.place(relx=.8,rely=.0)
    
    create_btn =Button(frm,command=create_click,width=12,text='Create user',font=('arial',20,'bold'),bg='yellow',bd = 5,fg='white')
    create_btn.place(relx=0,rely=.1)
    
    view_btn =Button(frm,command=view_click,width=12,text='View user',font=('arial',20,'bold'),bg='powder blue',bd = 5)
    view_btn.place(relx=0,rely=.3)
    
    delete_btn =Button(frm,command=delete_click,width=12,text='Delete user',font=('arial',20,'bold'),bg='blue',bd = 5)
    delete_btn.place(relx=0,rely=.5)
    
def forget_password_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=2,) 
    frm.configure(bg='red')
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)
    
    def back_click():
        frm.destroy()
        main_screen()
        
    def get_password():
        uacn=acn_entry.get()
        umob=mob_entry.get()
        uemail=email_entry.get()
        
        mydb =mysql.connector.connect(
            host="localhost",
            user="root",
            password="manu1999",
            database="banking_db"
        )
        mycursor = mydb.cursor()
        mycursor.execute('select users_name,users_pass from users where users_acno=%s and users_email=%s and users_mob=%s',(uacn,uemail,umob))
        tup = mycursor.fetchone()
        mycursor.close()
        mydb.close()
        
        if tup == None:
            messagebox.showerror('forget  pass','invalid Details')
        else:
            try:
                gmail_con=gmail.GMail('gangwarm900@gmail.com','giem hdfl zone zouc')
                umsg=f'''Hello,{tup[0]}
                Welcome to sbi bank
                Your pass is:{tup[1]}
                '''
                msg=gmail.Message(to=uemail,subject='password recover',text=umsg)
                gmail_con.send(msg)
                messagebox.showinfo('open acn','kindly check your mail')
            except:
                messagebox.showerror('forget password','something went worng')
                
            
    back_btn =Button(frm,command=back_click,width=18,text='back',font=('arial',20,'bold'),bg='powder blue',bd = 5)
    back_btn.place(relx=0,rely=0)
    
    
    acn_label=Label(frm,font=('arial',20,'bold'),bg='pink',text='ACN')
    acn_label.place(relx=.3,rely=.1)
    
    acn_entry=Entry(frm,font=('arial',20,'bold'),bd=5)
    acn_entry.place(relx=.4,rely=.1)
    acn_entry.focus()
    
    email_label=Label(frm,font=('arial',20,'bold'),bg='pink',text='email')
    email_label.place(relx=.3,rely=.2) 
    
    email_entry=Entry(frm,font=('arial',20,'bold'),bd=5)
    email_entry.place(relx=.4,rely=.2)
    
    mob_label=Label(frm,font=('arial',20,'bold'),bg='pink',text='mob')
    mob_label.place(relx=.3,rely=.3)
    
    mob_entry=Entry(frm,font=('arial',20,'bold'),bd=5)
    mob_entry.place(relx=.4,rely=.3)
    
    submit_btn =Button(frm,command=get_password,text='submit',font=('arial',20,'bold'),bg='powder blue',bd = 5)
    submit_btn.place(relx=.5,rely=.4)
    
def welcome_user_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=2) 
    frm.configure(bg='red')
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)
    
    def logout_click():
        resp =messagebox.askyesno('logout','Do you want to logout,kindly confrim?' )
        if resp:
            frm.destroy()
            main_screen()
        
        
    def check_click():
        ifrm = Frame(frm,highlightbackground='black',highlightthickness=2) 
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.8)
        
        title_ifrm=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='This is check balence screen',fg='purple')
        title_ifrm.pack()
        
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="manu1999",
            database="banking_db"
            )
        mycursor = mydb.cursor()
        mycursor.execute('select users_bal, users_opendate,users_adhar from users where users_acno=%s',(uacn,))
        tup = mycursor.fetchone()
        mycursor.close()
        mydb.close()
        
        lbl_bal=Label(ifrm,text=f'Available Balence:\t\t{tup[0]}',fg='blue',font=('arial',15,'bold'),bg='white')
        lbl_bal.place(relx=.2,rely=.2)
        
        lbl_opendate=Label(ifrm,text=f'Account opendate:\t{tup[1]}',fg='blue',font=('arial',15,'bold'),bg='white')
        lbl_opendate.place(relx=.2,rely=.4)
        
        lbl_adhar=Label(ifrm,text=f'User Adhar:\t\t{tup[2]}',fg='blue',font=('arial',15,'bold'),bg='white')
        lbl_adhar.place(relx=.2,rely=.6)
        
        
    def update_click():
        ifrm = Frame(frm,highlightbackground='black',highlightthickness=2) 
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.8)
        
        title_ifrm=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='This is update details screen',fg='purple')
        title_ifrm.pack()
        
        def update_details():
            uname=name_entry.get()
            umob=mob_entry.get()
            uemail=email_entry.get()
            upass=pass_entry.get()
            
            mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="manu1999",
            database="banking_db"
            )
            mycursor = mydb.cursor()
            mycursor.execute('update users set users_name=%s,users_pass=%s,users_email=%s,users_mob=%s where users_acno=%s',(uname,upass,uemail,umob,uacn))
            mydb.commit()
            mycursor.close()
            mydb.close()
            messagebox.showinfo('update','details_updated')
            
                   
        
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="manu1999",
            database="banking_db"
        )
        mycursor = mydb.cursor()
        mycursor.execute('select * from users where users_acno=%s',(uacn,))
        tup = mycursor.fetchone()
        mycursor.close()
        mydb.close()
        
        
        name_lebel=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='Name',fg='blue')
        name_lebel.place(relx=.1,rely=.2)
        
        name_entry=Entry(ifrm,font=('arial',15),bd=5,bg='pink')
        name_entry.place(relx=.1,rely=.27)
        name_entry.insert(0,tup[2])
        name_entry.focus()
        
        mob_lebel=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='Mobile',fg='blue')
        mob_lebel.place(relx=.1,rely=.4)
        
        mob_entry=Entry(ifrm,font=('arial',15),bd=5,bg='pink')
        mob_entry.place(relx=.1,rely=.47)
        mob_entry.insert(0,tup[3])
        
        email_lebel=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='Email id',fg='blue')
        email_lebel.place(relx=.6,rely=.2)
        
        email_entry=Entry(ifrm,font=('arial',15),bd=5,bg='pink')
        email_entry.place(relx=.6,rely=.27)
        email_entry.insert(0,tup[4])
        
        
        pass_lebel=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='pass',fg='blue')
        pass_lebel.place(relx=.6,rely=.4)
        
        pass_entry=Entry(ifrm,font=('arial',15),bd=5,bg='pink')
        pass_entry.place(relx=.6,rely=.47)
        pass_entry.insert(0,tup[1])
        
        update_btn =Button(ifrm,command=update_details,text='update',font=('arial',20,'bold'),bg='powder blue',bd = 5)
        update_btn.place(relx=.45,rely=.7)
        
    def deposite_click():
        ifrm = Frame(frm,highlightbackground='black',highlightthickness=2) 
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.8)
        
        title_ifrm=Label(ifrm,font=('arial',18 ,'bold'),bg='white',text='This is deposite ammount screen',fg='purple')
        title_ifrm.pack()
        
        
        def deposite_db():
            try:
                uamt = float(amt_entry.get())

                mydb = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="manu1999",
                    database="banking_db"
                )
                mycursor = mydb.cursor()

                # 1. Get old balance
                mycursor.execute("SELECT users_bal FROM users WHERE users_acno=%s", (uacn,))
                ubal = mycursor.fetchone()[0]

                # 2. Update balance
                mycursor.execute(
                    "UPDATE users SET users_bal = users_bal + %s WHERE users_acno = %s",
                    (uamt, uacn)
                )

                # 3. Insert into transaction table
                mycursor.execute(
                    "INSERT INTO txn (txn_acno, txn_type, txn_date, txn_amt, txn_updatebal) "
                    "VALUES (%s, %s, %s, %s, %s)",
                    (uacn, 'cr(+)', time.strftime('%d-%b-%y %r'), uamt, ubal + uamt)
                )

                # Commit once after all queries
                mydb.commit()

                messagebox.showinfo("Deposit", f"Amount {uamt} deposited.\nUpdated Balance: {ubal + uamt}")

            except Exception as e:
                messagebox.showerror("Error", f"Something went wrong: {e}")

            finally:
                if mycursor:
                    mycursor.close()
                if mydb:
                    mydb.close()

            
            messagebox.showinfo('deposite',f"Amount {uamt} deposite and updated balence {ubal+uamt}")
        
        amt_lebel=Label(ifrm,font=('arial',20,'bold'),bg='white',text='Ammout',fg='blue')
        amt_lebel.place(relx=.25,rely=.3)
        
        amt_entry=Entry(ifrm,font=('arial',20),bd=5,bg='pink')
        amt_entry.place(relx=.4,rely=.3)
        
        deposite_btn =Button(ifrm,command=deposite_db,text='deposite',font=('arial',20,'bold'),bg='powder blue',bd = 5)
        deposite_btn.place(relx=.5,rely=.5)
        
    def withdraw_click():
        ifrm = Frame(frm,highlightbackground='black',highlightthickness=2) 
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.8)
        
        
        def withdraw_db():
            try:
                uamt = float(amt_entry.get())

                mydb = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="manu1999",
                    database="banking_db"
                )
                mycursor = mydb.cursor()

                # 1. Get old balance
                mycursor.execute("SELECT users_bal FROM users WHERE users_acno=%s", (uacn,))
                ubal = mycursor.fetchone()[0]

                if ubal>=uamt:
                    mycursor.execute(
                        "UPDATE users SET users_bal = users_bal - %s WHERE users_acno = %s",
                        (uamt, uacn)
                    )

                    # 3. Insert into transaction table
                    mycursor.execute(
                        "INSERT INTO txn (txn_acno, txn_type, txn_date, txn_amt, txn_updatebal) "
                        "VALUES (%s, %s, %s, %s, %s)",
                        (uacn, 'Db(-)', time.strftime('%d-%b-%y %r'), uamt, ubal - uamt)
                    )

                    # Commit once after all queries
                    mydb.commit()

                    messagebox.showinfo("withdraw", f"Amount {uamt} withdraw.\nUpdated Balance: {ubal - uamt}")
                else:
                    messagebox.showerror("withdraw",f"Insufficient Bal {ubal}")
            except Exception as e:
                messagebox.showerror("Error", f"Something went wrong: {e}")

            finally:
                if mycursor:
                    mycursor.close()
                if mydb:
                    mydb.close()

        
        title_ifrm=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='This is withdraw ammout screen',fg='purple')
        title_ifrm.pack()
        
        amt_lebel=Label(ifrm,font=('arial',20,'bold'),bg='white',text='Ammout',fg='blue')
        amt_lebel.place(relx=.25,rely=.3)
        
        amt_entry=Entry(ifrm,font=('arial',20),bd=5,bg='pink')
        amt_entry.place(relx=.4,rely=.3)
        
        withdraw_btn =Button(ifrm,command=withdraw_db,text='withdraw',font=('arial',20,'bold'),bg='powder blue',bd = 5)
        withdraw_btn.place(relx=.5,rely=.5)
        
    def transfer_click():
        ifrm = Frame(frm,highlightbackground='black',highlightthickness=2) 
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.8)
        
        title_ifrm=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='This is transfer ammount screen',fg='purple')
        title_ifrm.pack()
        
        def transfer_db():
            try:
                uamt = float(amt_entry.get())
                toacn = int(To_entry.get())

                mydb = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="manu1999",
                    database="banking_db"
                )
                mycursor = mydb.cursor()

                # 1. Get sender balance & email
                mycursor.execute("SELECT users_bal, users_email FROM users WHERE users_acno=%s", (uacn,))
                sender = mycursor.fetchone()
                if not sender:
                    messagebox.showerror("transfer", "Sender account not found")
                    return

                ubal, uemail = sender

                if ubal < uamt:
                    messagebox.showerror("transfer", f"Insufficient Balance: {ubal}")
                    return

                # 2. Get receiver details
                mycursor.execute("SELECT users_bal, users_name, users_email FROM users WHERE users_acno=%s", (toacn,))
                receiver = mycursor.fetchone()
                if not receiver:
                    messagebox.showerror("transfer", "Receiver account does not exist")
                    return

                tobal_old, toname, toemail = receiver

                # 3. Generate OTP
                otp = random.randint(1000, 9999)
                try:
                    gmail_con = gmail.GMail('gangwarm900@gmail.com', 'giem hdfl zone zouc')  
                    umsg = f'''Hello, {toname}
                    Welcome to SBI Bank
                    Your OTP is: {otp}

                    Kindly verify this OTP to complete your payment.'''
                    msg = gmail.Message(to=uemail, subject='Transaction OTP', text=umsg)
                    gmail_con.send(msg)

                    messagebox.showinfo('txn', 'We have sent an OTP to your registered email')
                    uotp = simpledialog.askinteger("OTP", "Enter OTP")

                    if otp != uotp:
                        messagebox.showerror("otp", "Invalid OTP")
                        return

                except Exception as e:
                    messagebox.showerror("Email Error", f"Could not send OTP: {e}")
                    return

                # 4. Perform transfer after OTP verification
                new_sender_bal = ubal - uamt
                new_receiver_bal = tobal_old + uamt

                mycursor.execute("UPDATE users SET users_bal=%s WHERE users_acno=%s", (new_sender_bal, uacn))
                mycursor.execute("UPDATE users SET users_bal=%s WHERE users_acno=%s", (new_receiver_bal, toacn))

                # 5. Insert into transaction table
                now = time.strftime('%d-%b-%y %r')
                mycursor.execute(
                    "INSERT INTO txn (txn_acno, txn_type, txn_date, txn_amt, txn_updatebal) VALUES (%s,%s,%s,%s,%s)",
                    (uacn, 'Db(-)', now, uamt, new_sender_bal)
                )
                mycursor.execute(
                    "INSERT INTO txn (txn_acno, txn_type, txn_date, txn_amt, txn_updatebal) VALUES (%s,%s,%s,%s,%s)",
                    (toacn, 'Cr(+)', now, uamt, new_receiver_bal)
                )

                # Commit once after all
                mydb.commit()

                messagebox.showinfo("transfer", f"Amount {uamt} transferred.\nUpdated Balance: {new_sender_bal}")

            except Exception as e:
                messagebox.showerror("Error", f"Something went wrong: {e}")

            finally:
                if mycursor:
                    mycursor.close()
                if mydb:
                    mydb.close()
                    
        To_lebel=Label(ifrm,font=('arial',20,'bold'),bg='white',text='To Amt',fg='blue')
        To_lebel.place(relx=.25,rely=.3)
        
        To_entry=Entry(ifrm,font=('arial',20),bd=5,bg='pink') 
        To_entry.place(relx=.4,rely=.3)
        
        amt_lebel=Label(ifrm,font=('arial',20,'bold'),bg='white',text='Ammout',fg='blue')
        amt_lebel.place(relx=.25,rely=.4)
        
        amt_entry=Entry(ifrm,font=('arial',20),bd=5,bg='pink')
        amt_entry.place(relx=.4,rely=.4) 
        
        transfer_btn =Button(ifrm,command=transfer_db,text='transfer',font=('arial',20,'bold'),bg='powder blue',bd = 5)
        transfer_btn.place(relx=.5,rely=.6)
        
    def history_click():
        ifrm = Frame(frm,highlightbackground='black',highlightthickness=2) 
        ifrm.configure(bg='white')
        ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.8)
        
        title_ifrm=Label(ifrm,font=('arial',15 ,'bold'),bg='white',text='This is txn history screen',fg='purple')
        title_ifrm.pack()
        
        frame = Frame(ifrm)
        frame.pack(fill='both', expand=True)
        
        model = TableModel()

        data = {}
        i = 1
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="manu1999",
            database="banking_db"
        )
        mycursor = mydb.cursor()
        mycursor.execute("SELECT * FROM txn WHERE txn_acno=%s", (uacn,))

        for tup in mycursor:
            data[str(i)] = {
                "Txn Id": tup[0],
                "Txn Amt": tup[4],
                "Txn Date": tup[3],
                "Txn Type": tup[2],
                "Updated Bal": tup[5]
            }
            i += 1

        mycursor.close()
        mydb.close()

        # Data ko import karna
        model.importDict(data)

        table = TableCanvas(frame, model=model, editable=False)
        table.show()

        
    wel_label=Label(frm,font=('arial',20,'bold'),bg='red',text=f'Welcome,{uname}',fg='blue')
    wel_label.place(relx=0,rely=0)
    
    logout_btn =Button(frm,command=logout_click,width=18,text='logout',font=('arial',20,'bold'),bg='powder blue',bd = 5)
    logout_btn.place(relx=.8,rely=.0)
    
    check_btn =Button(frm,command=check_click,width=15,text='Check balance',font=('arial',20,'bold'),bg='pink',bd = 5,fg='white')
    check_btn.place(relx=0,rely=.1)
    
    update_btn =Button(frm,command=update_click,width=15,text='update details',font=('arial',20,'bold'),bg='powder blue',bd = 5)
    update_btn.place(relx=0,rely=.25)
    
    deposite_btn =Button(frm,command=deposite_click,width=15,text='Deposite amt',font=('arial',20,'bold'),bg='blue',bd = 5)
    deposite_btn.place(relx=0,rely=.4)
    
    withdraw_btn =Button(frm,command=withdraw_click,width=15,text='withdraw amt',font=('arial',20,'bold'),bg='green',bd = 5)
    withdraw_btn.place(relx=0,rely=.55)
    
    transfer_btn =Button(frm,command=transfer_click,width=15,text='trancefer amt',font=('arial',20,'bold'),bg='powder blue',bd = 5)
    transfer_btn.place(relx=0,rely=.7)
    
    history_btn =Button(frm,command=history_click,width=15,text='txn history',font=('arial',20,'bold'),bg='red',bd = 5)
    history_btn.place(relx=0,rely=.85)
    
    
main_screen()
win.mainloop()
