#importing the customtkinter module
import customtkinter as ctk


#initializing the main window
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
win = ctk.CTk()
win.geometry("500x500")
win.title("PASSWORD MANAGER")
win.resizable(False,False)



#swiches for presenting the password
letters=ctk.BooleanVar()
letters_switch=ctk.CTkSwitch(win,variable=letters, text="LETTERS",text_color="#ac2020",font=("Consolas",15,"bold"),fg_color="#731616",progress_color="#ac2020",button_color="#ac2020",button_hover_color="red")
letters_switch.place(x=30,y=10)
    
numbers=ctk.BooleanVar()
numbers_switch=ctk.CTkSwitch(win,variable=numbers, text="NUMBERS",text_color="#ac2020",font=("Consolas",15,"bold"),fg_color="#731616",progress_color="#ac2020",button_color="#ac2020",button_hover_color="red")
numbers_switch.place(x=30,y=40)

special=ctk.BooleanVar()
special_switch=ctk.CTkSwitch(win,variable=special, text="SPECIAL",text_color="#ac2020",font=("Consolas",15,"bold"),fg_color="#731616",progress_color="#ac2020",button_color="#ac2020",button_hover_color="red")
special_switch.place(x=30,y=70)

capital=ctk.BooleanVar()
capital_switch=ctk.CTkSwitch(win,variable=capital, text="CAPITAL",text_color="#ac2020",font=("Consolas",15,"bold"),fg_color="#731616",progress_color="#ac2020",button_color="#ac2020",button_hover_color="red")
capital_switch.place(x=30,y=100)


#entry for the length of the password
length_entry=ctk.CTkEntry(win,placeholder_text="  LENGTH",text_color="#ac2020",font=("Consolas",15,"bold"),width=110,height=30)
length_entry.place(x=30,y=140)


#button for generating the password and button for navigate to the settings page
generate_button=ctk.CTkButton(win,text="GENERATE PASSWORD",text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=130,height=30).place(x=230,y=50)
copy_button=ctk.CTkButton(win,text="COPY PASSWORD",text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=157,height=30).place(x=60,y=250)
save_button=ctk.CTkButton(win,text="SAVE PASSWORD",text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=157,height=30).place(x=285,y=250)
email_button=ctk.CTkButton(win,text="SEND TO EMAIL",text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=157,height=30).place(x=60,y=300)
open_button=ctk.CTkButton(win,text="OPEN LIST",text_color="#ac2020",font=("Consolas",18,"bold"),fg_color="#731616",hover_color="red",width=157,height=30).place(x=285,y=300)
settings_button=ctk.CTkButton(win,text="SETTINGS",text_color="#ac2020",font=("Consolas",10,"bold"),fg_color="#731616",hover_color="red",width=80,height=25).place(x=10,y=470)


#displaying the generated password
password_display=ctk. CTkTextbox(win,wrap="none",width=440,height=40,corner_radius=6,text_color="#ac2020",font=("Consolas",15,"bold"))
password_display.place(x=30,y=200)









win.mainloop()

