from tkinter import *

page = Tk()

page.geometry('400x200')

page.title('Login me')

page.geometry('450x300')
page.config (background= 'light blue')

letter= Label(page, text= "Subscribe to our newsletter! ").place(x=80, y=20)

letter_username = Label(page, text= "Email").place(x=50, y=80)

letter_username_input_area = Entry(page, width= 30).place(x=100, y=80)

submit_button = Button(page, text= "Subscribe").place(x=150, y=130)

page.mainloop()
