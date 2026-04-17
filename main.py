from tkinter import *
import random
from tkinter import messagebox
import pyperclip

window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20)
window.geometry("450x350")

# ---------------------------- PASSWORD GENERATOR ------------------------------- #




def generate_password():
	
	letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
	           'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
	           'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
	numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
	symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
	
	
	# pass_let = [choice(letters) for _ in range(randint(8, 11))]
	# pass_num = [choice(numbers) for _ in range(randint(8, 11))]
	# pass_let = [choice(letters) for _ in range(randint(2, 4))]
	
	
	
	
	
	pool = letters + numbers + symbols
	
	password = "".join([random.choice(pool) for _ in range(12)])
	
	
	password_entry.insert(0, password)
	pyperclip.copy(password)
	
# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():
	
	
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if len(website) == 0 or len(password) == 0:
	    messagebox.showerror("Oops!", "Please make sure you haven't left any fields empty")
    else:
	    is_ok = messagebox.askokcancel(title=website,
                message=f"These are the details entered: \n {email}\n {password} \nIs it okay to save?")
	    
	    if is_ok:
		    with open("data.txt", "a") as data_file:
			    data_file.write(f"{website} | {email} | {password}\n")
			    website_entry.delete(0, END)
			    email_entry.delete(0, END)
			    password_entry.delete(0, END)
	    
    

# ---------------------------- UI SETUP ------------------------------- #

canvas = Canvas(height=200, width=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1, columnspan=3)





#Serial Number




#Labels
website_label = Label(window, text="Website:", justify="left")
website_label.grid(row=1, column=0,columnspan=1)

Email_Username_label = Label(window, text="Email Address:",justify="left")
Email_Username_label.grid(row=2, column=0,columnspan=1)


Password_label = Label(window, text="Password:",justify="center")
Password_label.grid(row=3, column=0, columnspan=1)

#Entries
website_entry = Entry(width=48)
website_entry.grid(row=1, column=2, columnspan=2)
website_entry.focus_set()
website_entry.get()






email_entry = Entry(width=48)
email_entry.grid(row=2, column=2, columnspan=2)
email_entry.insert(0, "markuslouisfaasen1@gmail.com")


password_entry = Entry(width=22)
password_entry.grid(row=3, column=1, columnspan=2)


#Buttons
generate_password_button = Button(text="Generate Password", width=22, command=generate_password)
generate_password_button.grid(row=3, column=3,columnspan=2)

add_button = Button(text="Add", width=44, command=save)
add_button.grid(row=4, column=2, columnspan=2)

















window.mainloop()