from tkinter import *
from functions import *

'''
login window-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
'''
createdb()
def open_login():
	global images, createuser, ck

	login = Tk()
	login.title('PasswordManager')
	login.geometry('800x600')
	login.configure(bg = 'black')
	#calculate coordination of screen and window form
	x_Left = int(login.winfo_screenwidth()/2 - 400)
	y_Top = int(login.winfo_screenheight()/2 - 300)
	# Write following format for center screen
	login.geometry("+{}+{}".format(x_Left, y_Top))
	login.lift()
	login.attributes("-topmost", True)

	def rgb_to_hex(rgb):
		return '#%02x%02x%02x' % rgb
	# colors
	colors = cycle(((0, 255, 0), (10, 255, 0), (20, 255, 0), (30, 255, 0), (40, 255, 0), (50, 255, 0), (60, 255, 0), (70, 255, 0), (80, 255, 0), (90, 255, 0), (100, 255, 0), (110, 255, 0), (120, 255, 0), (130, 255, 0), (140, 255, 0), (150, 255, 0), (160, 255, 0), (170, 255, 0), (180, 255, 0), (190, 255, 0), (200, 255, 0), (210, 255, 
	0), (220, 255, 0), (230, 255, 0), (240, 255, 0), (250, 255, 0), (255, 255, 0), (255, 245, 0), (255, 235, 0), (255, 225, 0), (255, 215, 0), (255, 205, 0), (255, 195, 0), (255, 185, 0), (255, 175, 0), (255, 165, 0), (255, 155, 0), (255, 145, 0), (255, 135, 0), (255, 125, 0), (255, 115, 0), (255, 105, 0), (255, 95, 0), (255, 85, 0), (255, 75, 0), (255, 65, 0), (255, 55, 0), (255, 45, 0), (255, 35, 0), (255, 25, 0), (255, 15, 0), (255, 5, 0), (255, 0, 0), (255, 0, 10), (255, 0, 20), (255, 0, 30), (255, 0, 40), (255, 0, 50), (255, 0, 60), (255, 0, 70), (255, 0, 80), (255, 0, 90), (255, 0, 100), (255, 0, 110), (255, 0, 120), (255, 0, 130), (255, 0, 140), (255, 0, 150), (255, 0, 160), (255, 0, 170), (255, 0, 180), (255, 0, 190), (255, 0, 200), (255, 0, 210), (255, 0, 220), (255, 0, 230), (255, 0, 240), (255, 0, 250), (255, 0, 255), (245, 0, 255), (235, 0, 255), (225, 0, 255), (215, 0, 255), (205, 0, 255), (195, 0, 255), (185, 0, 255), (175, 
	0, 255), (165, 0, 255), (155, 0, 255), (145, 0, 255), (135, 0, 255), (125, 0, 255), (115, 0, 255), (105, 0, 255), (95, 0, 255), (85, 0, 255), (75, 0, 255), (65, 0, 255), (55, 0, 255), (45, 0, 255), (35, 0, 255), (25, 0, 255), (15, 0, 255), (5, 0, 255), (0, 0, 255), (0, 10, 255), (0, 20, 255), (0, 30, 255), (0, 40, 
	255), (0, 50, 255), (0, 60, 255), (0, 70, 255), (0, 80, 255), (0, 90, 255), (0, 100, 255), (0, 110, 255), (0, 120, 255), (0, 130, 255), (0, 140, 255), (0, 150, 255), (0, 160, 255), (0, 170, 255), (0, 180, 255), (0, 190, 255), (0, 200, 255), (0, 210, 255), (0, 220, 255), (0, 230, 255), (0, 240, 255), (0, 250, 255)))

	ck = True
	def updatetitle():
		welcome.configure(fg = rgb_to_hex(next(colors)))
		login.after(500, lambda : updatetitle())

	# go to sign-in window
	def sign_up():
		login.destroy()
		open_signup()

	# go to login window
	def login_in(user):
		activeuser(user)
		login.destroy()
		open_userlogin()

	# tkinter UI:
	# Welcome to~
	labelframe = LabelFrame(login, text = 'Welcome to', font=('helevetica', 10), fg='#1ed760', bg= '#2a2a2a')
	labelframe.pack(fill='both', expand = YES)
	# PasswordManager
	welcome = Label(labelframe, text = 'PasswordManager', font = ('ariel', 65), fg = '#00FF7F', bg = '#161616', relief = RAISED, bd = 8)
	welcome.pack(ipady = 5, ipadx = 1000, pady = (70, 0))


	frame2 = Frame(login, bg = 'white')
	frame2.place(anchor = 'c', relx = .5, rely = .7)

	usernames = show_users()
	for i in usernames:
		if len(usernames) < 5:
			usernames.append(' ')
	if usernames == []:
		usernames = [' ', ' ', ' ', ' ', ' ']

	images = ['assets//user1.PNG', 'assets//user2.PNG', 'assets//user3.PNG', 'assets//user4.PNG', 'assets//user5.PNG']
	images = [PhotoImage(file = i) for i in images]
	createuser = PhotoImage(file = 'assets//createuser.PNG')

	use1 = StringVar()
	use1.set(f'Welcome back {usernames[0]}')
	user1 = Button(frame2, textvariable = use1, command = lambda : login_in(usernames[0]), font = ('Helvetica', 10), width = 20, fg = '#1ed760', bg = 'black', bd = 3, relief = GROOVE)
	user1.grid(row = 1, column = 0, ipady = 6)
	user1.grid_remove()
	icon1 = Canvas(frame2, width=170, height=170)
	icon1.create_image(0, 0, image=images[0], anchor=NW)
	icon1.grid(row=0, column=0)
	icon1.grid_remove()

	use2 = StringVar()
	use2.set(f'Welcome back {usernames[1]}')
	user2 = Button(frame2, textvariable = use2, command = lambda : login_in(usernames[1]), font = ('Helvetica', 10), width = 20, fg = '#1ed760', bg = 'black', bd = 3, relief = GROOVE)
	user2.grid(row = 1, column = 1, ipady = 6)
	user2.grid_remove()
	icon2 = Canvas(frame2, width=170, height=170)
	icon2.create_image(0, 0, image=images[1], anchor=NW)
	icon2.grid(row=0, column=1)
	icon2.grid_remove()

	use3 = StringVar()
	use3.set(f'Welcome back {usernames[2]}')
	user3 = Button(frame2, textvariable = use3, command = lambda : login_in(usernames[2]), font = ('Helvetica', 10), width = 20, fg = '#1ed760', bg = 'black', bd = 3, relief = GROOVE)
	user3.grid(row = 1, column = 2, ipady = 6)
	user3.grid_remove()
	icon3 = Canvas(frame2, width=170, height=170)
	icon3.create_image(0, 0, image=images[2], anchor=NW)
	icon3.grid(row=0, column=2)
	icon3.grid_remove()

	use4 = StringVar()
	use4.set(f'Welcome back {usernames[3]}')
	user4 = Button(frame2, textvariable = use4, command = lambda : login_in(usernames[3]), font = ('Helvetica', 10), width = 20, fg = '#1ed760', bg = 'black', bd = 3, relief = GROOVE)
	user4.grid(row = 1, column = 3, ipady = 6)
	user4.grid_remove()
	icon4 = Canvas(frame2, width=170, height=170)
	icon4.create_image(0, 0, image=images[3], anchor=NW)
	icon4.grid(row=0, column=3)
	icon4.grid_remove()

	use5 = StringVar()
	use5.set(f'Welcome back {usernames[4]}')
	user5 = Button(frame2, textvariable = use5, command = lambda : login_in(usernames[4]), font = ('Helvetica', 10), width = 20, fg = '#1ed760', bg = 'black', bd = 3, relief = GROOVE)
	user5.grid(row = 1, column = 4, ipady = 6)
	user5.grid_remove()
	icon5 = Canvas(frame2, width=170, height=170)
	icon5.create_image(0, 0, image=images[4], anchor=NW)
	icon5.grid(row=0, column=4)
	icon5.grid_remove()

	users = [(user1, icon1), (user2, icon2), (user3, icon3), (user4, icon4), (user5, icon5)]

	count = len(show_users())
	if count == None or count == 0:
		# load the image file
		icon = Canvas(frame2, width = 170, height = 170)
		icon.create_image(0, 0, image= createuser , anchor= NW )
		icon.grid(row = 0, column = 0)

		sign_in = Button(frame2, text = 'Create account' , font = ('Helvetica', 10), command = sign_up, width = 20, fg = '#1ed760', bg = 'black',bd = 3, relief = GROOVE)
		sign_in.grid(row = 1, column = 0, ipady = 6)

	else:
		for i in range(len(show_users())):
			users[i][1].grid()
			users[i][0].grid()

		if len(show_users()) != 5:
			icon = Canvas(frame2, width = 170, height = 170)
			icon.create_image(0, 0, image= createuser , anchor= NW )
			icon.grid(row = 0, column = len(show_users()))
			sign_in = Button(frame2, text = 'Create account' , font = ('Helvetica', 10), command = sign_up, width = 20, fg = '#1ed760', bg = 'black',bd = 3, relief = GROOVE)
			sign_in.grid(row = 1, column = len(show_users()), ipady = 6)
		if len(show_users()) >= 4:
			login.geometry('900x600')
			#calculate coordination of screen and window form
			x_Left = int(login.winfo_screenwidth()/2 - 450)
			y_Top = int(login.winfo_screenheight()/2 - 300)
			# Write following format for center screen
			login.geometry("+{}+{}".format(x_Left, y_Top))
	
	updatetitle()




'''
sign up window---------------------------------------------------------------------------------------------------------------------------------------------
'''
def open_signup():
	global x, y

	signup = Tk()
	signup.geometry('800x600')
	signup.configure(bg = '#161616')
	signup.title('PasswordManager')
	#calculate coordination of screen and window form
	x_Left = int(signup.winfo_screenwidth()/2 - 400)
	y_Top = int(signup.winfo_screenheight()/2 - 300)
	# Write following format for center screen
	signup.geometry("+{}+{}".format(x_Left, y_Top))
	signup.lift()
	signup.attributes("-topmost", True)
	signup.configure(bg = '#161616')

	frame1 = Frame(signup, bg = '#161616')
	frame1.place( anchor = 'c', relx = .5, rely = .45)


	def quaility_assurance():
		global y
		if y == True:
			# checks user input
			if emailcheck(email.get(), var2) and username2.get() != '' and check_users(username2.get()) and check_emails(email.get()):
				# adding user data to database
				add_user(entry1.get(), username2.get(), email.get())
				activeuser(username2.get())
				create_user_pass_table()
				print(check_active)
				
				# next window
				signup.destroy()
				open_userlogin()
			
			if not emailcheck(email.get(), var2):
				email_label.configure(fg = 'red')

			elif not check_emails(email.get()):
				email_label.configure(fg = 'red')
				var2.set('Email already registered')

			else:
				email_label.configure(fg = 'white')
				var2.set('Email')
				
			if username2.get() == '':
				userlabel1.configure(fg = 'red')
				var3.set('Enter a Username')

			elif not check_users(username2.get()):
				userlabel1.configure(fg = 'red') 
				var3.set('User already exists')
			
			else:
				userlabel1.configure(fg = 'white')
				var3.set('Username')

	# recursive function to check password 
	y = False
	def check_pass():
		global x, y
		try:
			passwd = entry1.get()
			other_passwd = entry2.get()

			if passwd == '' and other_passwd == '':
				var1.set('Password')
				label1.config( fg = 'white')
				y = False
				signup.after(2000, check_pass)

			# checking password strength
			elif passwd != '' and not passcheck(passwd, var1):
				label1.config(fg = 'white')
				y = False
				signup.after(2000, check_pass)

			elif passwd == '' or other_passwd == '':
				var1.set('Type password on both entries')
				label1.config( fg = 'white')
				y = False
				signup.after(2000, check_pass)

			elif passwd == other_passwd:
				var1.set('Passwords match!')
				label1.config( fg = 'light green')
				y = True
				# signup.after(2000, check_pass)

			else:
				var1.set('Passwords do not match')
				label1.config( fg = 'red')
				y = False
				signup.after(2000, check_pass)
		except:
			return

	def change_frame():
		signup.destroy()
		open_login()

	# hide and show pass
	x = 0
	def show_pass(): 
		global x
		if x == 0:
			entry1.config(show = '')
			x = 1
		else:
			entry1.config(show = '*')
			x = 0

	# user registry
	var2 = StringVar()
	var2.set('Email')
	email_label = Label(frame1, textvariable = var2, width = 32, anchor = W, bg = '#161616', fg = 'white')
	email_label.grid( row = 0, column = 0, columnspan = 2, pady = (5, 0))

	email = Entry(frame1, highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
	email.grid( row = 1, column = 0, columnspan = 3, ipady = 3)

	var3 = StringVar()
	var3.set('Username')
	userlabel1 = Label(frame1, textvariable = var3, pady = 2, width = 32, anchor = 'w', bg = '#161616', fg = 'white')
	userlabel1.grid( row = 2, column = 0, columnspan = 2, pady = (5, 0))

	username2 = Entry(frame1, highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
	username2.grid( row = 3, column = 0, columnspan = 3, ipady = 3, pady = (0, 10))

	var1 = StringVar()
	label1 = Label( frame1, textvariable = var1, width = 32, anchor = W, bg = '#161616', fg = 'white')
	label1.grid(row = 4, column = 0, columnspan =2)

	entry1 = Entry(frame1 ,show = '*', highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
	entry1.grid(row = 5, column = 0, ipady = 3, columnspan = 3)

	hidepass = Checkbutton(frame1, command = show_pass, bg = '#161616', fg = '#161616', activebackground = '#161616', activeforeground = 'light green')
	hidepass.grid(row = 5, column = 4)

	entry2 = Entry( frame1 ,show = '*', highlightthickness = 1, highlightbackground = '#1ed760', width = 34)
	entry2.grid( row = 7, column = 0, ipady = 3, columnspan = 3,  pady = (0, 10))

	button3 = Button(frame1, text = '← Go back', relief = FLAT, anchor = 'w', bg = '#161616', fg = '#1ed760', command = change_frame)
	button3.grid( row = 8, column = 0, ipady = 8, ipadx = 25)

	button1 = Button(frame1, text = 'Next', bg = '#1ed760', fg = '#161616', command = quaility_assurance)
	button1.grid( row = 8, column = 1, ipady = 8, ipadx = 25)

	check_pass()




'''
userlogin window--------------------------------------------------------------------------------------------------------------------------------------------
'''
def open_userlogin():
	global x
	userlogin = Tk()
	userlogin.title(f'PasswordManager\\User\\{check_active()}')
	userlogin.geometry('800x600')
	userlogin.configure( bg = '#161616')
	#calculate coordination of screen and window form
	x_Left = int(userlogin.winfo_screenwidth()/2 - 400)
	y_Top = int(userlogin.winfo_screenheight()/2 - 300)
	# Write following format for center screen
	userlogin.geometry("+{}+{}".format(x_Left, y_Top))
	userlogin.lift()
	userlogin.attributes("-topmost", True)

	def checkemail():
		userlogin.destroy()
		open_email()

	def goback():
		userlogin.destroy()
		open_login()

	def confirm():
		if checkpass(password.get()):
			userlogin.destroy()
			open_main_app()
		else:
			var1.set('Wrong password, try again')
	x = 0
	def show_pass():
		global x
		if x:
			password.configure(show = '*')
			x = 0
		else:
			password.configure(show = '')
			x = 1

	def deletescr():
		userlogin.destroy()
		open_duser()


	var1 = StringVar()
	var1.set('Password')

	# userlogin menu
	frame1 = Frame(userlogin, bg = '#161616')
	frame1.place(anchor = 'c', relx = .5, rely = .45)

	goback = Button(userlogin, command = goback, text = '← Go back', bg = '#161616', fg = '#1ed760', relief = FLAT)
	goback.place(anchor = SW, relx = .03, rely = .97)

	deleteu = Button(userlogin, command = deletescr, text = 'Delete User', bg = '#161616', fg = 'red', relief = FLAT)
	deleteu.place(anchor = SW, relx = .88, rely = .97)

	pass_label = Label(frame1, textvariable = var1, anchor = W, width =37, bg = '#161616', fg = 'white')
	pass_label.grid(row = 0, column = 0, columnspan = 2)

	password = Entry( frame1, width = 40, show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
	password.grid(row = 1, column = 0, columnspan = 3,pady = (0, 10), ipady = 3)

	hidepass = Checkbutton(frame1, command = show_pass, bg = '#161616', fg = '#161616', activebackground = '#161616', activeforeground = 'light green')
	hidepass.grid(row = 1, column = 4)

	bforget = Button(frame1, text = 'login with Gmail', relief = FLAT, anchor = W, bg = '#161616', fg = '#1ed760', command = checkemail)
	bforget.grid(row = 4, column = 0,rowspan = 4, ipady = 6, sticky = E+N+S, ipadx = 30)

	bnext = Button(frame1, text = 'Next', bg = '#1ed760', fg = '#161616', command = lambda : confirm())
	bnext.grid( row = 4, column = 1,rowspan = 4, sticky = W+N+S, ipadx = 25)




'''
email window---------------------------------------------------------------------------------------------------------------------------------------------------------
'''
def open_email():
	global x, code
	p_email = Tk()
	p_email.title(f'PasswordManager\\User\\{check_active()}')
	p_email.geometry('800x600')
	p_email.configure( bg = '#161616')
	#calculate coordination of screen and window form
	x_Left = int(p_email.winfo_screenwidth()/2 - 400)
	y_Top = int(p_email.winfo_screenheight()/2 - 300)
	# Write following format for center screen
	p_email.geometry("+{}+{}".format(x_Left, y_Top))
	p_email.attributes("-topmost", True)

	code = passcode_generation()
	email_authenticate(code, get_email())

	def goback():
		p_email.destroy()
		open_userlogin()

	def confirm():
		global code
		# fetch pass from db, check pass
		# and check if pass equal to code
		if password.get() == code:
			p_email.destroy()
			open_main_app()
		else:
			var1.set('Wrong password, try again')

	x = 0
	def show_pass():
		global x
		if x:
			password.configure(show = '*')
			x = 0
		else:
			password.configure(show = '')
			x = 1

	def cut_email(email):
		if len(email) >= 15:
			return email[:15:]+'...'
		return email

	var1 = StringVar()
	var1.set('Passcode')

	# p_email menu
	frame1 = Frame(p_email, bg = '#161616')
	frame1.place(anchor = 'c', relx = .5, rely = .45)

	goback = Button(p_email, command = goback, text = '← Go back', bg = '#161616', fg = '#1ed760', relief = FLAT)
	goback.place(anchor = SW, relx = .03, rely = .97)

	pass_label = Label(frame1, text = f'A passcode has been sent to: {cut_email(get_email())}', anchor = W, width =37, bg = '#161616', fg = 'white')
	pass_label.grid(row = 0, column = 0, columnspan = 2)

	pass_label = Label(frame1, text = 'Check your emails spam for the code', anchor = W, width =37, bg = '#161616', fg = 'white')
	pass_label.grid(row = 1, column = 0, columnspan = 2, pady = (0, 10))

	pass_label = Label(frame1, textvariable = var1, anchor = W, width =37, bg = '#161616', fg = 'white')
	pass_label.grid(row = 2, column = 0, columnspan = 2)


	password = Entry(frame1, width = 40, show = '*', highlightthickness = 1, highlightbackground = '#1ed760')
	password.grid(row = 3, column = 0, columnspan = 3,pady = (0, 10), ipady = 3)

	hidepass = Checkbutton(frame1, command = show_pass, bg = '#161616', fg = '#161616', activebackground = '#161616', activeforeground = 'light green')
	hidepass.grid(row = 3, column = 4)

	bnext = Button(frame1, text = 'Confirm', bg = '#1ed760', fg = '#161616', command = lambda : confirm(), width = 34)
	bnext.grid( row = 4, column = 0,columnspan = 3, ipady = 3)




# '''
# delete user window---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# '''
def open_duser():
	global x
	d_userlogin = Tk()
	d_userlogin.title(f'PasswordManager\\DeleteUser\\{check_active()}')
	d_userlogin.geometry('800x600')
	d_userlogin.configure( bg = '#161616')
	#calculate coordination of screen and window form
	x_Left = int(d_userlogin.winfo_screenwidth()/2 - 400)
	y_Top = int(d_userlogin.winfo_screenheight()/2 - 300)
	# Write following format for center screen
	d_userlogin.geometry("+{}+{}".format(x_Left, y_Top))
	d_userlogin.lift()
	d_userlogin.attributes("-topmost", True)

	def checkemail():
		d_userlogin.destroy()
		open_demail()

	def goback():
		d_userlogin.destroy()
		open_userlogin()

	def confirm():
		# fetch pass from db, check pass
		if checkpass(password.get()):
			delete_user()
			d_userlogin.destroy()
			open_login()
		else:
			var1.set('Wrong password, try again')

	x = 0
	def show_pass():
		global x
		if x:
			password.configure(show = '*')
			x = 0
		else:
			password.configure(show = '')
			x = 1


	var1 = StringVar()
	var1.set('Password')

	# d_userlogin menu
	frame1 = Frame(d_userlogin, bg = '#161616')
	frame1.place(anchor = 'c', relx = .5, rely = .45)

	goback = Button(d_userlogin, command = goback, text = '← Go back', bg = '#161616', fg = 'red', relief = FLAT)
	goback.place(anchor = SW, relx = .03, rely = .97)

	pass_label = Label(frame1, textvariable = var1, anchor = W, width =37, bg = '#161616', fg = 'white')
	pass_label.grid(row = 0, column = 0, columnspan = 2)

	password = Entry( frame1, width = 40, show = '*', highlightthickness = 1, highlightbackground = 'red')
	password.grid(row = 1, column = 0, columnspan = 3,pady = (0, 10), ipady = 3)

	hidepass = Checkbutton(frame1, command = show_pass, bg = '#161616', fg = '#161616', activebackground = '#161616', activeforeground = 'light green')
	hidepass.grid(row = 1, column = 4)

	bforget = Button(frame1, text = 'Delete with Gmail', relief = FLAT, anchor = W, bg = '#161616', fg = 'red', command = checkemail)
	bforget.grid(row = 4, column = 0,rowspan = 4, ipady = 6, sticky = E+N+S, ipadx = 30)

	bnext = Button(frame1, text = 'Delete', bg = 'red', fg = '#161616', command = confirm)
	bnext.grid( row = 4, column = 1,rowspan = 4, sticky = W+N+S, ipadx = 20)




# '''
# delete email window-----------------------------------------------------------------------------------------------------------------------------------------------------
# '''
def open_demail():
	global x, code
	d_pemail = Tk()
	d_pemail.title(f'PasswordManager\\User\\{check_active()}')
	d_pemail.geometry('800x600')
	d_pemail.configure( bg = '#161616')
	#calculate coordination of screen and window form
	x_Left = int(d_pemail.winfo_screenwidth()/2 - 400)
	y_Top = int(d_pemail.winfo_screenheight()/2 - 300)
	# Write following format for center screen
	d_pemail.geometry("+{}+{}".format(x_Left, y_Top))
	d_pemail.attributes("-topmost", True)

	code = passcode_generation()
	email_authenticate(code, get_email())

	def goback():
		d_pemail.destroy()
		open_duser()

	def confirm():
		global code
		# fetch pass from db, check pass
		# and check if pass equal to code
		if password.get() == code:
			delete_user()
			d_pemail.destroy()
			open_login()
		else:
			var1.set('Wrong password, try again')

	x = 0
	def show_pass():
		global x
		if x:
			password.configure(show = '*')
			x = 0
		else:
			password.configure(show = '')
			x = 1

	def cut_email(email):
		if len(email) >= 15:
			return email[:15:]+'...'
		return email

	var1 = StringVar()
	var1.set('Passcode')

	# d_pemail menu
	frame1 = Frame(d_pemail, bg = '#161616')
	frame1.place(anchor = 'c', relx = .5, rely = .45)

	goback = Button(d_pemail, command = goback, text = '← Go back', bg = '#161616', fg = 'red', relief = FLAT)
	goback.place(anchor = SW, relx = .03, rely = .97)

	pass_label = Label(frame1, text = f'A passcode has been sent to: {cut_email(get_email())}', anchor = W, width =37, bg = '#161616', fg = 'white')
	pass_label.grid(row = 0, column = 0, columnspan = 2)

	pass_label = Label(frame1, text = 'Check your emails spam for the code', anchor = W, width =37, bg = '#161616', fg = 'white')
	pass_label.grid(row = 1, column = 0, columnspan = 2, pady = (0, 10))

	pass_label = Label(frame1, textvariable = var1, anchor = W, width =37, bg = '#161616', fg = 'white')
	pass_label.grid(row = 2, column = 0, columnspan = 2)


	password = Entry(frame1, width = 40, show = '*', highlightthickness = 1, highlightbackground = 'red')
	password.grid(row = 3, column = 0, columnspan = 3,pady = (0, 10), ipady = 3)

	hidepass = Checkbutton(frame1, command = show_pass, bg = '#161616', fg = '#161616', activebackground = '#161616', activeforeground = 'light green')
	hidepass.grid(row = 3, column = 4)

	bnext = Button(frame1, text = 'Delete', bg = 'red', fg = '#161616', command = lambda : confirm(), width = 34)
	bnext.grid( row = 4, column = 0,columnspan = 3, ipady = 3)




'''
main app window-----------------------------------------------------------------------------------------------------------------------------------------------------
'''
def open_main_app():
	global heading, edit, var1, slpass, slpasswd, URL, hdtext, btext, bback, lbtext, lbbackkum

	hdtext = 'white'
	btext, bback = 'black', '#1ed760'

	# btext, bback = '#add8e6', '#001B2E'
	lbtext, lbback = 'light green', '#161616'

	colors = ['black', 'red', '#1ed760','#332d2d' ,'#b266b2' ,'#00375d' ,'#0087db' ,'#20b2aa' ,'#008080' ,'#1fa782' ,'#ffb6b6' ,'#142f3a' ,'#000000' ,'#ffffff' ,'#d7e1a0' ,'#46a8e4' ,'#0087db' ,'#34478b' ,'#d9b469' ,'#73edff' ,'#28adff' ,'#74caff' ,'#85ffdd' ,'#b8ffeb' ,'#bff7ff' ,'#ffc0cb' ,'#a070a0' ,'#8c198c' ,'#fff8e7' ,'#15fb00' ,'#d9b469' ,'#ecebdf' ,'#8b4516' ,'#fdf56d' ,'#f8a193' ,'#8b8991' ,'#849b96' ,'#ecebdf' ,'#d9b469' ,'#2554c7' ,'#43301d' ,'#403737' ,'#00375d' ,'#6e2c35' ,'#d8bfcc', 'white']

	headlabelsc = lambda : choice(colors)
	buttonc = (lambda : choice(colors), lambda : choice(colors))
	lbc = (lambda : choice(colors), lambda : choice(colors))


	main_app = Tk()
	main_app.geometry('1000x670')
	main_app.title(f'PasswordManager\\User\\{check_active()}')
	main_app.configure(bg = '#161616')
	#calculate coordination of screen and window form
	x_Left = int(main_app.winfo_screenwidth()/2 - 500)
	y_Top = int(main_app.winfo_screenheight()/2 - 325)
	# Write following format for center screen
	main_app.geometry("+{}+{}".format(x_Left, y_Top))
	main_app.lift()
	# main_app.attributes("-topmost", True)

	key = createkey(check_active()[-1::-1] + 'N').decode()

	def genrate():
		password.delete(0, END)
		password.insert(END, pass_generator())

	URL = None
	slpass = None
	slpasswd = None
	def selectt(event):
		global var1
		global slpass
		global slpasswd
		global URL

		try:
			user = mylist.get(mylist.curselection()).replace(' ', '').split('│')
		except:
			return
		if user[0] != '':
			return
		user.pop()
		user.pop(0)

		if len(user) == 1:
			return
		slpass = user[0]
		slpasswd = user[-4]
		URL = user[-1]
		var1.set(f'Current selection :  {slpass}')

		if edit:
			record = get_record(key, slpass)
			username.delete(0, END)
			username.insert(END, record[0])
			password.delete(0, END)
			password.insert(END, record[1])
			website.delete(0, END)
			website.insert(END, record[2])
			email.delete(0, END)
			email.insert(END, record[3])
			url.delete(0, END)
			url.insert(END, record[4])

	def remove_record():
		global slpass, var1
		var1.set('Current selection :')
		remove_password(slpass, key)
		reload()

	def find(event):
		if username1.get() == '':
			mylist.selection_clear(0, END)
			return
		mylist.selection_clear(0, END)
		# changing to lower to make search case insensitive
		search = username1.get().lower()
		for i in range(mylist.size()):
			if i%2:
				# checking whether the website name starts with the value in username1 (case insensitive) and highlighting
				if mylist.get(i).replace(' ', '').split('│')[-4].lower().startswith(search):
					mylist.select_set(i, i)
				# unhighlighting those that do not belong
				else:
					mylist.selection_clear(i, i+1)


	def clipboard(chk):
		global slpasswd
		global URL
		if chk:
			main_app.clipboard_clear()
			main_app.clipboard_append(slpasswd)
		else:
			main_app.clipboard_clear()
			# main_app.clipboard_append(URL)
			open_URL(URL)

	def insert_record():
		webcheck(website.get(), webch)
		passcheck(password.get(), passch)
		if (webcheck(website.get(), webch) and passcheck(password.get(), passch)):
			insert_password(password.get(), email.get(), website.get(), username.get(), url.get(), key)
			mylist.see(END)
			reload()

	def edit_record():
		webcheck(website.get(), webch)
		passcheck(password.get(), passch)
		if (webcheck(website.get(), webch) and passcheck(password.get(), passch)):
			update_record(key, slpass, password.get(), email.get(), website.get(), username.get(), url.get())
			mylist.see(slpass)
			reload()

	edit = False
	def edit_mode():
		global edit
		edit = not edit
		if edit:
			labelframe.configure(text = 'Edit-Password')
			confirm4.configure(fg = 'red')
			edivar.set('Edit mode :  (ON)')
			emavar.set('Registered Email (edit)')
			usavar.set('Username (edit)')
			passch.set('Password (edit)')
			webch.set('Website (edit)')
			URLvar.set('URL (edit)')
			bnext.configure(command = edit_record)
			bvar.set('EditPass')
		else:
			labelframe.configure(text = 'Add-Password')
			confirm4.configure(fg = btext)
			edivar.set('Edit mode :  (OFF)')
			emavar.set('Registered Email')
			usavar.set('Username')
			passch.set('Password')
			webch.set('Website')
			URLvar.set('URL')
			bnext.configure(command = insert_record)
			bvar.set('Confirm')


	def reload():
		global  heading
		mylist.delete(0, END)
		loop = tabulate(show_all(key), headers = ['SI.No', 'Username', 'Password', 'Website', 'Email', 'URL'], tablefmt='fancy_grid')
		loop = loop.split('\n')
		heading.set(loop[0] + '\n' + loop[1])
		loop[2] = loop[2].replace('╞', '├').replace('╡', '┤').replace('═', '—').replace('╪', '┼')
		for row in loop[2:]:
			mylist.insert(END, row)
			# mylist.insert(END, '____________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________')

	def changecolor():
		global hdtext, lbtext, lbback, btext, bback
		hdtext = headlabelsc()
		lbtext, lbback = lbc[0](), lbc[1]()
		btext, bback = buttonc[0](), buttonc[1]()

		mylist.configure(fg = hdtext, bg = lbtext, selectbackground = choice(colors))

		labelframe.configure(bg = lbback, fg = lbtext )
		removlabel.configure(bg = lbback, fg = lbtext )
		searchlabel.configure(bg = lbback, fg = lbtext )
		optlabel.configure(bg = lbback, fg = lbtext )

		columns.configure(bg = bback, fg = btext)
		clear.configure(bg = bback, fg = btext)
		bnext.configure(bg = bback, fg = btext)
		confirmdel.configure(bg = bback, fg = btext)
		confirm1.configure(bg = bback, fg = btext)
		confirm2.configure(bg = bback, fg = btext)
		confirm3.configure(bg = bback, fg = btext)
		confirm4.configure(bg = bback, fg = btext)
		confirm5.configure(bg = bback, fg = btext)

		emaillabel.configure(bg = lbback, fg = hdtext)
		weblabel.configure(bg = lbback, fg = hdtext)
		userlabel.configure(bg = lbback, fg = hdtext)
		urllabel.configure(bg = lbback, fg = hdtext)
		passlabel.configure(bg = lbback, fg = hdtext)
		instruct1.configure(bg = lbback, fg = hdtext)
		instruct2.configure(bg = lbback, fg = hdtext)
		userlabel1.configure(bg = lbback, fg = hdtext)

	def menu():
		main_app.destroy()
		open_login()



	labelframe = LabelFrame(main_app, text = 'Add-Password', font = ('helevetica', 10), bg = lbback, fg = lbtext)
	labelframe.pack(side = LEFT, fill = BOTH)

	heading = StringVar()
	columns = Label(main_app, textvariable = heading, font = ('Courier New', 10), anchor = W, bg = '#1ed760', fg = 'white')
	columns.pack(fill = BOTH)

	scrollbar1 = Scrollbar(main_app, orient='horizontal', bg = '#161616', troughcolor = 'red')
	scrollbar1.pack(fill = BOTH, side = BOTTOM)
	scrollbar1.configure(bg = '#161616', troughcolor = 'red')

	scrollbar = Scrollbar(main_app, bg = '#161616')
	scrollbar.pack(side = RIGHT, fill = Y)


	mylist = Listbox(main_app, yscrollcommand=scrollbar.set, xscrollcommand=scrollbar1.set, font=('Courier New', 10), bg='#2a2a2a', fg='white', selectbackground='red', selectforeground='white')
	reload()
	mylist.pack(side = RIGHT, fill = BOTH, ipadx = 200, expand = YES, anchor = W)
	mylist.bind("<<ListboxSelect>>", selectt)

	scrollbar.config(command = mylist.yview)
	scrollbar1.config(command = mylist.xview)





	var1 = StringVar()
	var1.set('Current selection :  ')


	emavar = StringVar()
	emavar.set('Registered Email')
	emaillabel = Label(labelframe, textvariable = emavar, width = 32, anchor = W, bg = lbback, fg = hdtext)
	emaillabel.grid(row = 0, column = 0, columnspan =2)

	email = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
	email.grid(row = 1, column = 0, ipady = 2, columnspan = 3)

	webch = StringVar()
	webch.set('Website')
	weblabel = Label(labelframe, textvariable = webch, width = 32, anchor = W, bg = lbback, fg = hdtext)
	weblabel.grid(row = 2, column = 0, columnspan =2)

	website = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
	website.grid(row = 3, column = 0, ipady = 2, columnspan = 3)

	usavar = StringVar()
	usavar.set('Username')
	userlabel = Label(labelframe, textvariable = usavar, width = 32, anchor = W, bg = lbback, fg = hdtext)
	userlabel.grid(row = 4, column = 0, columnspan = 2)

	username = Entry(labelframe, highlightthickness= 1, highlightbackground = '#1ed760', width = 36)
	username.grid(row = 5, column = 0, ipady = 2, columnspan = 3)

	URLvar = StringVar()
	URLvar.set('URL')
	urllabel = Label(labelframe, textvariable = URLvar, width = 32, anchor = W, bg = lbback, fg = hdtext)
	urllabel.grid(row = 6, column = 0, columnspan = 2)

	url = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
	url.grid( row = 7, column = 0, ipady = 2, columnspan = 3)

	passch = StringVar()
	passch.set('Password')
	passlabel = Label(labelframe, textvariable = passch, width = 32, anchor = W, bg = lbback, fg = hdtext)
	passlabel.grid(row = 8, column = 0, columnspan = 2)

	password = Entry(labelframe, highlightthickness = 1, highlightbackground = '#1ed760', width = 36)
	password.grid( row = 9, column = 0, ipady = 2, columnspan = 3)

	clear = Button(labelframe, text = 'Generate', bg = bback, fg = btext, command = genrate)
	clear.grid( row = 10, column = 0, ipady = 3, pady = (5,0), ipadx = 25, sticky = E)
	# clear.grid( row = 10, column = 0, ipady = 5, pady = (5,0), ipadx = 37)

	bvar = StringVar()
	bvar.set('Confirm')
	bnext = Button(labelframe, textvariable = bvar, command = insert_record, bg = bback, fg = btext)
	bnext.grid(row = 10, column = 1, ipady = 3,pady = (5,0), ipadx = 30, sticky = W+E)
	# bnext.grid(row = 10, column = 1, ipady = 5,pady = (5,0), ipadx = 30)




	removlabel = Label(labelframe, text = '-Remove-Record-----------------------------------------', font = ('helevetica', 10), anchor = W, width = 32, bg = lbback, fg = lbtext)
	removlabel.grid(row = 11, column = 0, columnspan = 3, pady = (5,2)) 

	instruct1 = Label(labelframe, text = 'Highlight Record to be Removed', width = 32, anchor = W, bg = lbback, fg = hdtext)
	instruct1.grid(row = 12, column = 0, columnspan =2)

	instruct2 = Label(labelframe, textvariable = var1, width = 32, anchor = W, bg = lbback, fg = hdtext)
	instruct2.grid(row = 13, column = 0, columnspan =2)

	confirmdel = Button(labelframe, text = 'Remove', width = 32, bg = bback, fg = btext, command = remove_record)
	confirmdel.grid(row = 14, column = 0, columnspan = 3, ipady = 3)




	searchlabel = Label(labelframe, text = '-Search-Record------------------------------------------', font = ('helevetica', 10), anchor = W, width = 32, bg = lbback, fg = lbtext)
	searchlabel.grid(row = 15, column = 0, columnspan = 3, pady = (5,2)) 

	userlabel1 = Label(labelframe, text = 'Website', width = 32, anchor = W, bg = lbback, fg = hdtext)
	userlabel1.grid(row = 16, column = 0, columnspan =2)

	username1 = Entry(labelframe, highlightthickness= 1, highlightbackground = '#1ed760', width = 36, name = 'username1')
	username1.bindtags(('.!labelframe.username1', 'Entry', '.', 'all'))
	username1.grid(row = 17, column = 0, ipady = 2, columnspan = 3)
	username1.bind("<KeyRelease>", find)




	optlabel = Label(labelframe, text = '-More-Options--------------------------------------------', font = ('helevetica', 10), anchor = W, width = 32, bg = lbback, fg = lbtext)
	optlabel.grid(row=18, column=0, columnspan=3, pady=(5, 2))

	edivar = StringVar()
	edivar.set('Edit mode : (OFF)')
	confirm4 = Button(labelframe, textvariable = edivar, width = 32, bg = bback, fg = btext, command = edit_mode)
	confirm4.grid(row = 19, column = 0, columnspan = 3, ipady = 3)

	confirm1 = Button(labelframe, text = 'Copy password', width = 32, bg = bback, fg = btext, command = lambda : clipboard(1))
	confirm1.grid(row = 20, column = 0, columnspan = 3, ipady = 3)

	confirm5 = Button(labelframe, text = 'Open URL', width = 32, bg = bback, fg = btext, command = lambda : clipboard(0))
	confirm5.grid(row = 21, column = 0, columnspan = 3, ipady = 3)

	confirm2 = Button(labelframe, text = 'Change Color Theme', width = 32, bg = bback, fg = btext, command = changecolor)
	confirm2.grid(row = 22, column = 0, columnspan = 3, ipady = 3)

	confirm3 = Button(labelframe, text = 'Log Out', width = 32, bg = bback, fg = btext, command = menu)
	confirm3.grid(row = 23, column = 0, columnspan = 3, ipady = 3)



open_login()

mainloop()
