#importing the customtkinter module
import customtkinter as ctk



#initializing the main window
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
win = ctk.CTk()
win.geometry("500x500")
win.title("PASSWORD MANAGER")
win.resizable(False,False)

#FRAME1
frame1 = ctk.CTkFrame(win)
frame1.pack(fill = "both", expand=True)

#FRAME2
frame2 = ctk.CTkFrame(win)

#FRAME3
frame3 = ctk.CTkFrame(win)

#FRAME4
frame4 = ctk.CTkFrame(win)


#FRAME1 WIDGETSA AND BUTTONS:
#swiches for presenting the password
letters=ctk.BooleanVar()
letters_switch=ctk.CTkSwitch(frame1,variable=letters, text="LETTERS",text_color="#ac2020",font=("Consolas",15,"bold"),fg_color="#731616",progress_color="#ac2020",button_color="#ac2020",button_hover_color="red")
letters_switch.place(x=30,y=10)
    
numbers=ctk.BooleanVar()
numbers_switch=ctk.CTkSwitch(frame1,variable=numbers, text="NUMBERS",text_color="#ac2020",font=("Consolas",15,"bold"),fg_color="#731616",progress_color="#ac2020",button_color="#ac2020",button_hover_color="red")
numbers_switch.place(x=30,y=40)

special=ctk.BooleanVar()
special_switch=ctk.CTkSwitch(frame1,variable=special, text="SPECIAL",text_color="#ac2020",font=("Consolas",15,"bold"),fg_color="#731616",progress_color="#ac2020",button_color="#ac2020",button_hover_color="red")
special_switch.place(x=30,y=70)

capital=ctk.BooleanVar()
capital_switch=ctk.CTkSwitch(frame1,variable=capital, text="CAPITAL",text_color="#ac2020",font=("Consolas",15,"bold"),fg_color="#731616",progress_color="#ac2020",button_color="#ac2020",button_hover_color="red")
capital_switch.place(x=30,y=100)


#entry for the length of the password
length_entry=ctk.CTkEntry(frame1,placeholder_text="  LENGTH",text_color="#ac2020",font=("Consolas",15,"bold"),width=110,height=30)
length_entry.place(x=30,y=140)


#button for generating the password and button for navigate to the settings page
generate_button=ctk.CTkButton(frame1,text="GENERATE PASSWORD",text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=130,height=30).place(x=230,y=50)
copy_button=ctk.CTkButton(frame1,text="COPY PASSWORD",text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=157,height=30).place(x=60,y=250)
save_button=ctk.CTkButton(frame1,text="SAVE PASSWORD",text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=157,height=30).place(x=285,y=250)
email_button=ctk.CTkButton(frame1,text="SEND TO EMAIL",command=lambda: show(frame2),text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=157,height=30).place(x=60,y=300)
open_button=ctk.CTkButton(frame1,text="OPEN LIST",command=lambda: show(frame3),text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=157,height=30).place(x=285,y=300)
settings_button=ctk.CTkButton(frame1,text="SETTINGS",command=lambda: show(frame4),text_color="#ac2020",font=("Consolas",10,"bold"),fg_color="#731616",hover_color="red",width=80,height=25).place(x=10,y=470)


#displaying the generated password
password_display=ctk. CTkTextbox(frame1,wrap="none",width=440,height=40,corner_radius=6,text_color="#ac2020",font=("Consolas",15,"bold"))
password_display.place(x=30,y=200)

#FRAME2 WIDGETSA AND BUTTONS:
email_entry=ctk.CTkEntry(frame2,placeholder_text="EMAIL ADDRESS",text_color="#ac2020",font=("Consolas",15,"bold"),width=440,height=40)
email_entry.place(x=30,y=140)

send_email_button=ctk.CTkButton(frame2,text="SEND EMAIL",text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=130,height=30).place(x=190,y=200)










def show(frame):
    for i in (frame1,frame2,frame3):
        i.pack_forget()
        frame.pack(fill="both", expand=True)


win.mainloop()

