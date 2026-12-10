import cv2 as cv
import face_recognition as fr
from smartcard.System import readers
from smartcard.Exceptions import NoCardException
import time
import numpy as np
import os
from screeninfo import get_monitors
import tkinter as tk
import threading
from PIL import Image, ImageTk

def main():
    os.system("cls")

    global recursion
    recursion = False

    def welcome():
        global start, y1
        y1=0.25
        start = tk.Label(base, text="Click anywhere to begin", font=("Comic Sans MS", 30), bg="skyblue", fg="black")
        start.place(relx=0.5, rely=y1 , anchor="center")
    base.after(1, welcome)

    def on_click():
        monitor_height= get_monitors()[0].height
        monitor_width = get_monitors()[0].width
        global button
        button = tk.Button(base, bg="skyblue", fg="skyblue", anchor="center", activebackground="skyblue", command=lambda:option.set("start"))
        button.place(x=0, y=0, width=monitor_width, height=monitor_height,)
        button.lower()
    option = tk.StringVar()
    base.after(1,on_click)
    base.wait_variable(option)

    global y1
    while y1 < -1.2:
        start.place(relx=0.5, rely=y1, anchor="center")
        y1 -= 0.05
        time.sleep(0.01)

    def enrollment():
        global start, button, y1, intro, yes, no, x1, x2

        y1=0.25
        while y1 < 1.2:
            start.place(relx=0.5, rely=y1, anchor="center")
            y1 += 0.05
            time.sleep(0.01)
        start.destroy()
        button.destroy()

        y1= -0.2
        intro = tk.Label(base, text="Have you registered for the verification program?", font=("Comic Sans MS", 24), bg="Sky Blue", fg="blue2")
        intro.place(relx=0.5, rely=y1, anchor="center")
        while y1 < 0.25:
            intro.place(relx=0.5, rely=y1, anchor="center")
            y1 += 0.01
            time.sleep(0.01)

        x1=-300
        x2=3060
        yes=tk.Button(base, text="✔", font=("Comic Sans MS", 50), bg="green", fg="white", command=lambda:option.set("yes"))
        no=tk.Button(base, text="✖", font=("Comic Sans MS", 50), bg="red", fg="white", command=lambda:option.set("no"))
        while x1!=1080 and x2!=1680:
            x1 += 10
            x2 -= 10
            yes.place(x=x1, y=600)
            no.place(x=x2, y=600)
            time.sleep(0.001)

    option = tk.StringVar()
    base.after(1, enrollment())
    base.wait_variable(option)

    if option.get() == "no":
        result = register()
        if result == "error":
            notify("Registration timed out for technical reasons please wait while we resolve the issue!",60)
            register()
        elif result == "alr_reg":
            recursion=True
            option.set("yes")
        else:
            main()

    if option.get() == "yes":
        result = verify(recursion)
    if result is True:
        notice = tk.Label(base, text="Verification successful, Welcome to OFS!", font=("Impact", 40), bg="skyblue", fg="dark green")
        y1 = -0.2
        while y1 < 0.5:
            notice.place(relx=0.5, rely=y1, anchor="center")
            y1 += 0.01
            time.sleep(0.01)
        time.sleep(10)
        while y1 > -0.2:
            notice.place(relx=0.5, rely=y1, anchor="center")
            y1 -= 0.01
            time.sleep(0.01)
        notice.destroy()
        os.system("cls")
        main()
    elif result == "Invalid Biometrics":
        notify("Biometric data not found. Please register first.",3)
        main()
    elif result == "error":
        notify("Verification timed out for technical reasons please wait while we resolve the issue!",60)
        os.system("cls")
        verify(recursion)
    else:
        notice = tk.Label(base, text="Verification failed, entry denied!", font=("Impact", 40), bg="deepskyblue", fg="red")
        y1 = -0.2
        while y1 < 0.3:
            notice.place(relx=0.5, rely=y1, anchor="center")
            y1 += 0.01
            time.sleep(0.01)
        time.sleep(10)
        while y1 > -0.2:
            notice.place(relx=0.5, rely=y1, anchor="center")
            y1 -= 0.01
            time.sleep(0.01)
        notice.destroy()
        os.system("cls")
        main()

def notify(notice,timer):
        global y1
        notice = tk.Label(base, text=notice, font=("Comic Sans MS", 24), bg="skyblue", fg="black")
        y1 = -0.2
        while y1 < 0.3:
            notice.place(relx=0.5, rely=y1, anchor="center")
            y1 += 0.01
            time.sleep(0.01)
        time.sleep(timer)
        while y1 > -0.2:
            notice.place(relx=0.5, rely=y1, anchor="center")
            y1 -= 0.01
            time.sleep(0.01)
        notice.destroy()

def error():
    global y_error
    error= tk.Label(base, text="We are currently experiencing some technical difficulties. Please wait.", font=("Comic Sans MS", 24), bg="skyblue", fg="black")
    y_error = -0.2
    while y_error < 0.3:
        error.place(relx=0.5, rely=y_error, anchor="center")
        y_error += 0.01
        time.sleep(0.01)
    time.sleep(3)
    while y_error > -0.2:
        error.place(relx=0.5, rely=y_error, anchor="center")
        y_error -= 0.01
        time.sleep(0.01)
    error.destroy()


def register():
    global intro, yes, no, x1, x2, y1
    while x1!=-300 and x2!=3060:
        x1 -= 10
        x2 += 10
        yes.place(x=x1, y=600)
        no.place(x=x2, y=600)
        time.sleep(0.001)

    while y1 < 1.2:
        intro.place(relx=0.5, rely=y1, anchor="center")
        y1 += 0.01
        time.sleep(0.01)

    intro.destroy()
    yes.destroy()
    no.destroy()

    def registration_animation():
        global y1, y2, name_input, name_text, name, option, counter_label
        y1 = -0.2
        name_text = tk.Label(base, text="Please enter your name (Max 16 characters):", font=("Comic Sans MS", 24), bg="skyblue", fg="black")
        name_text.place(relx=0.3, rely=y1, anchor="center")
        while y1 < 0.25:
            name_text.place(relx=0.3, rely=y1, anchor="center")
            y1 += 0.01
            name_text.update()
            time.sleep(0.01)
        global name_input
        name_input = tk.Entry(base, font=("Comic Sans MS", 24), bg="Deepskyblue", fg="black", textvariable=name)
        name_input.place(relx=0.65, rely=0.24, anchor="center")
        name_input.focus_set()
        name_input.bind("<Return>", lambda event: submit())

        y2 = -0.15
        counter_label=tk.Label(base, text=f"{len(name_input.get().strip())} / 16", font=("Comic Sans MS", 16), bg="skyblue", fg="black")
        counter_label.place(relx=0.65, rely=y1+0.05, anchor="center")
        def counter(*args):
            global counter_label
            counter_label.destroy()
            length = len(name_input.get().strip())
            fg_color = "red" if length > 16 else "black"
            counter_label = tk.Label(base, text=f"{length} / 16", font=("Comic Sans MS", 16), bg="skyblue", fg=fg_color)
            counter_label.place(relx=0.65, rely=y1 + 0.05, anchor="center")
            counter_label.update()
        name.trace_add("write", lambda *args: counter())

    def submit():
        global name, option, name_input
        name=str(name_input.get().strip())
        option.set(True)

    global name,option
    option= tk.BooleanVar()
    name = tk.StringVar()
    base.after(1,lambda: registration_animation())
    base.wait_variable(option)

    while y1 > -0.2:
        global y2, name_text, counter_label
        name_text.place(relx=0.3, rely=y1, anchor="center")
        y1 -= 0.01
        if y2 < 0.1:
            name_input.destroy()
            counter_label.destroy()
        time.sleep(0.01)
    name_text.destroy()

    if len(name) > 16:
        name = name[:16]
        notify("Name too long, automatically reformatting.", 2)
    try:
        os.makedirs(f"C:/Users/prith/Desktop/School/Other Suff/Stored Biometrics/{name}", exist_ok=False)
    except FileExistsError:
        if len(os.listdir(f"C:/Users/prith/Desktop/School/Other Suff/Stored Biometrics/{name}")) > 0:
            notify("You have already registered for the program, proceeding directly to verification... ",3)
            return "alr_reg"
        else:
            print("Empty Biometrics folder.")
            os.rmdir(f"C:/Users/prith/Desktop/School/Other Suff/Stored Biometrics/{name}")
            return "error"
    result = write_nfc(name)
    if result== "error":
        return "error"
    elif result is True:
        result = capture_biometrics(name)
        if result == "error":
            return "error"
        else:
            main()
    else:
        main()
    return True

def write_nfc(name):
    global y2,y3, y_error
    reader = readers()
    if len(reader) < 2:
        error()
        print("NFC Reader not connected.")
        return "error"
    connection = (reader[0].createConnection())
    passport1 = tk.Label(base, text="Your biodata will now be uploaded to the passport.", font=("Comic Sans MS", 24), bg="skyblue", fg="black")
    passport2 = tk.Label(base, text="Please place your passport on the reader.", font=("Comic Sans MS", 24), bg="skyblue", fg="black")

    diagram = Image.open("C:/Users/prith/Desktop/School/Grade 9 & 10/Personal Project/Images/Card Tapping.png")
    diagram_width, diagram_height = diagram.size
    diagram = diagram.resize((int(diagram_width * 2.25), int(diagram_height * 2.25)))
    diagram = ImageTk.PhotoImage(diagram)
    diagram.image = diagram
    diagram = tk.Label(base, image=diagram, bg="skyblue")

    y2 = -0.2
    y3 = -0.15
    x3=1.5
    while y2 < 0.25 and y3 < 0.3:
        passport1.place(relx=0.5, rely=y2, anchor="center")
        passport2.place(relx=0.5, rely=y3, anchor="center")
        diagram.place(relx=x3, rely=1, anchor="s")
        y2 += 0.01
        y3 += 0.01
        x3 -= 0.01
        time.sleep(0.01)
    while x3 > 0.85:
        diagram.place(relx=x3, rely=1, anchor="s")
        x3 -= 0.01
        time.sleep(0.01)
    encoded_name=name.encode('ascii')
    if len(name) < 16:
        encoded_name = encoded_name.ljust(16, b'\x00')

    start_time = time.time()
    connected = False
    while time.time() - start_time <= 15:
        try:
            connection.connect()
            connected = True
            while y2 > -0.2 and y3 > -0.15:
                passport1.place(relx=0.5, rely=y2, anchor="center")
                passport2.place(relx=0.5, rely=y3, anchor="center")
                diagram.place(relx=x3, rely=1, anchor="s")
                y2 -= 0.01
                y3 -= 0.01
                x3+= 0.01
                time.sleep(0.01)
            while x3 < 1.5:
                diagram.place(relx=x3, rely=1, anchor="s")
                x3 += 0.01
                time.sleep(0.01)
            passport1.destroy()
            passport2.destroy()
            diagram.destroy()
            notify("Passport detected, writing data...",2)
            break
        except NoCardException:
            connected = False
    if connected is False:
        while y2 > -0.2 and y3 > -0.15:
                passport1.place(relx=0.5, rely=y2, anchor="center")
                passport2.place(relx=0.5, rely=y3, anchor="center")
                diagram.place(relx=x3, rely=1, anchor="s")
                y2 -= 0.01
                y3 -= 0.01
                x3+= 0.01
                time.sleep(0.01)
        while x3 < 1.5:
            diagram.place(relx=x3, rely=1, anchor="s")
            x3 += 0.01
            time.sleep(0.01)
        notify("No passport detected. Rescanning for passport...",2)
        write_nfc(name)

    key1 = [0xff, 0x82, 0x00, 0x00, 0x06, 0xff, 0xff, 0xff, 0xff, 0xff, 0xff]
    block1 = [0xff, 0x86, 0x00, 0x00, 0x05, 0x01, 0x00, 1, 0x60, 0x00]  
    key2 = [0xff, 0xd6, 0x00, 1, len(encoded_name)] + list(encoded_name)

    data, error1, error2 = connection.transmit(key1)
    if not (error1 == 0x90 and error2 == 0x00):
        error()
        print("command error:")
        print(error1, error2)
        return "error"

    data, error1, error2 = connection.transmit(block1)
    if not (error1 == 0x90 and error2 == 0x00):
        error()
        print("authentication error (block 1):")
        print(error1, error2)
        return "error"

    data, error1, error2 = connection.transmit(key2)
    if not (error1 == 0x90 and error2 == 0x00):
        error()
        print("write name error:")
        print(error1, error2)
        return "error"

    notify("Biodata successfully uploaded to passport.",2)
    return True

def capture_biometrics(name):
    global y2, y3
    label1 = tk.Label(base, text="Your face will now be captured for biometric verification", font=("Comic Sans MS", 24), bg="skyblue", fg="black")
    label2 = tk.Label(base, text="Please take off all accessories and head gear and look at the camera.", font=("Comic Sans MS", 24), bg="skyblue", fg="black")
    y2 = -0.2
    y3 = -0.15
    while y2 < 0.3 and y2 < 0.35:
        label1.place(relx=0.5, rely=y2, anchor="center")
        label2.place(relx=0.5, rely=y3, anchor="center")
        y2 += 0.01
        y3 += 0.01
        time.sleep(0.01)
    time.sleep(3)
    feed = cv.VideoCapture(0)
    if feed.isOpened() is False:
        error()
        print("Camera error.")
        return "error"
    
    width = get_monitors()[0].width
    height = get_monitors()[0].height
    cv.namedWindow("image", cv.WINDOW_NORMAL)
    cv.resizeWindow("image", width,height)
    cv.setWindowProperty("image", cv.WND_PROP_TOPMOST, 1)
    feed.set(cv.CAP_PROP_FRAME_WIDTH, 1920)
    feed.set(cv.CAP_PROP_FRAME_HEIGHT, 1080)

    start_time = time.time()
    counter=0
    label1.destroy()
    label2.destroy()
    while time.time() - start_time <= 10:
        error, frame = feed.read()
        cv.imshow("image", frame)
        if cv.waitKey(1) & 0xFF == ord('q'):  
            break
        if error is False:
            error()
            print("Failed to capture image. Please try again.")
            return "error"
        frame=cv.cvtColor(frame, cv.COLOR_BGR2RGB)
        if fr.face_locations(frame):
            counter += 1
            cv.imwrite(f"C:/Users/prith/Desktop/School/Other Suff/Stored Biometrics/{name}/{name}{counter}.jpg", frame)

    if counter <2:
        feed.release()
        cv.destroyAllWindows()
        notify("Insufficient biometric data collected, retrying...",2)
        capture_biometrics(name)
    else:
        feed.release()
        cv.destroyAllWindows()
        notify("Biometric data successfully captured and stored.",4)
        notify("You have been successfully enrolled in the verification program!",4)
        return True

global recursion
def verify(recursion):
    global intro, yes, no, x1, x2, y1, option
    if recursion is True:
        option = tk.StringVar()
        intro = tk.Label(base, text="Verification in progress...", font=("Comic Sans MS", 24), bg="skyblue", fg="black")
        yes = tk.Button(base, text="✔", font=("Comic Sans MS", 50), bg="green", fg="white", command=lambda: option.set("yes"))
        no = tk.Button(base, text="✖", font=("Comic Sans MS", 50), bg="red", fg="white", command=lambda: option.set("no"))
        x1 = -300
        x2 = 3060
        y1 = 1.2
        recursion = False

    while x1!=-300 and x2!=3060:
        x1 -= 10
        x2 += 10
        yes.place(x=x1, y=600)
        no.place(x=x2, y=600)
        time.sleep(0.001)

    while y1 < 1.2:
        intro.place(relx=0.5, rely=y1, anchor="center")
        y1 += 0.01
        time.sleep(0.01)
    
    intro.destroy()
    yes.destroy()
    no.destroy()

    name=read_nfc()
    if name == "error":
        return "error"
    elif name not in os.listdir("C:/Users/prith/Desktop/School/Other Suff/Stored Biometrics"):
        return "Invalid Biometrics"
    
    result = verify_biometrics(name)
    if result is True:
        return True
    elif result == "error":
        return "error"
    else:
        return False

def read_nfc():
    start_time = time.time()
    reader= readers()
    if len(reader) < 2:
        print("NFC Reader not connected.")
        error()
        return "error"
    connection=(reader[0].createConnection())

    global y2, y3
    y2 = -0.2
    y3 = -0.2
    passport1 = tk.Label(base, text="Please place your passport on the reader.", font=("Comic Sans MS", 24), bg="skyblue", fg="black")
    while y2 < 0.3:
        passport1.place(relx=0.5, rely=y2, anchor="center")
        y2 += 0.01
        time.sleep(0.01)
    time.sleep(0.1)

    start_time = time.time()
    connected = False
    while time.time() - start_time <= 15:
        try:
            connection.connect()
            connected = True
            while y2 > -0.2:
                passport1.place(relx=0.5, rely=y2, anchor="center")
                y2 -= 0.01
                time.sleep(0.01)
            passport1.destroy()
            passport2 = tk.Label(base, text="Passport detected, reading data...", font=("Comic Sans MS", 24), bg="skyblue", fg="black")
            while y3 < 0.3:
                passport2.place(relx=0.5, rely=y3, anchor="center")
                y3 += 0.01
                time.sleep(0.01)
            time.sleep(0.1)
            break
        except NoCardException:
            connected = False
    if connected is False:
        notify("No passport detected. Rescanning for passport...",2)
        return read_nfc()

    key1=[0xff, 0x86, 0x00, 0x00, 0x05, 0x01, 0x00, 1, 0x60, 0x00]
    data,error1,error2=connection.transmit(key1)
    if not (error1==0x90 and error2==0x00):
        error()
        print("Read authentication error (block 1):")
        print(error1, error2)
        return "error"

    key2=[0xff, 0xb0, 0x00, 1, 16]
    data1,error1,error2=connection.transmit(key2)
    if not (error1==0x90 and error2==0x00):
        error()
        print("Read error (block 1):")
        print(error1, error2)
        return "error"

    data=bytes(data1).decode('ascii').rstrip('\x00')
    time.sleep(3)

    while y3 > -0.2:
                passport2.place(relx=0.5, rely=y3, anchor="center")
                y3 -= 0.01
                time.sleep(0.01) 
    passport2.destroy()
    if data not in ["", " ", None]:
        return data
    else:
        notify("Passport data is empty or invalid.", 3)
        print("Invalid passport data.")
        return "error"

def verify_biometrics(name):
    global y2, y3
    label1 = tk.Label(base, text=f"Welcome {name}!", font=("Comic Sans MS", 24), bg="skyblue", fg="blue")
    label2 = tk.Label(base, text="Please wait while we load the data.", font=("Comic Sans MS", 24), bg="skyblue", fg="black")
    y2 = -0.2
    y3 = -0.15
    while y2 < 0.3 and y2 < 0.35:
        label1.place(relx=0.5, rely=y2, anchor="center")
        label2.place(relx=0.5, rely=y3, anchor="center")
        y2 += 0.01
        y3 += 0.01
        time.sleep(0.01)
    
    stored_biometrics = []

    # --- FIXED SECTION ---
    for fname in os.listdir(f"C:/Users/prith/Desktop/School/Other Suff/Stored Biometrics/{name}"):
        image_path = f"C:/Users/prith/Desktop/School/Other Suff/Stored Biometrics/{name}/{fname}"
        image = cv.imread(image_path)
        if image is None:
            continue
        image = cv.cvtColor(image, cv.COLOR_BGR2RGB)
        faces = fr.face_locations(image, model="hog")
        if not faces:
            continue  # Skip images without faces

        # Pick largest face by area
        face_location = max(faces, key=lambda f: (f[2] - f[0]) * (f[1] - f[3]))

        enc = fr.face_encodings(image, [face_location])
        if enc:
            stored_biometrics.append(enc[0])

    if not stored_biometrics:
        notify("No valid stored biometrics found for this user. Please re-enroll.", 4)
        return "Invalid Biometrics"
    # --- END FIXED SECTION ---

    feed = cv.VideoCapture(0)
    if feed.isOpened() is False:
        error()
        print("Camera error.")
        return "error" 
    
    while y2 > -0.2 and y3 > -0.15:
        label1.place(relx=0.5, rely=y2, anchor="center")
        label2.place(relx=0.5, rely=y3, anchor="center")
        y2 -= 0.01
        y3 -= 0.01
        time.sleep(0.01)

    notify("Please look directly at the camera now.", 3)

    width = get_monitors()[0].width
    height = get_monitors()[0].height
    cv.namedWindow("image", cv.WINDOW_NORMAL)
    cv.resizeWindow("image", width, height)
    cv.setWindowProperty("image", cv.WND_PROP_TOPMOST, 1)
    feed.set(cv.CAP_PROP_FRAME_WIDTH, 1920)
    feed.set(cv.CAP_PROP_FRAME_HEIGHT, 1080)

    label1.destroy()
    label2.destroy()
    
    comparison = []
    start_time = time.time()
    
    while True:
        error, image = feed.read()
        if error is False:
            print("Failed to capture image.")
            return "error"
        cv.imshow("image", image)
        if cv.waitKey(1) & 0xFF == ord('q'):
            break
        image = cv.cvtColor(image, cv.COLOR_BGR2RGB)
        faces = fr.face_locations(image, model="hog")
        max_area = 0
        face_location = None
        encoding = []
        if faces:
            for face in faces:
                t, r, b, l = face
                size = (b - t) * (r - l)
                if size > max_area:
                    max_area = size
                    face_location = face
            encoding = fr.face_encodings(image, [face_location])
        if len(encoding) == 0 and (time.time() - start_time <= 10):
            continue
        elif time.time() - start_time > 10:
            feed.release()
            cv.destroyAllWindows()
            return False
        else:
            for i in encoding:
                comparison = fr.compare_faces(stored_biometrics, i, tolerance=0.3)
                if comparison.count(True)>=1:
                    feed.release()
                    cv.destroyAllWindows()
                    return True
                    
width = get_monitors()[0].width
height = get_monitors()[0].height
base = tk.Tk(screenName=None, baseName=None, className=' Overseas Family School Border Control', useTk=1)
base.geometry(f"{width}x{height}+0+0")
base.config(bg="sky blue")
title = tk.Label(base, text="Overseas Family School Border Control", font=("Impact", 60),bg="deepskyblue", fg="red", anchor='center')
title.pack()
threading.Thread(target=main, daemon=True).start()
base.mainloop()
