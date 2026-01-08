from tkinter import *
import re
root = Tk()
root.title("FAQ Chatbot")

def send():
    send = "You - " + e.get()
    txt.insert(END, "\n" + send)
    user = e.get().lower()
    if re.search(r"\b(student\s*accommodation)\b", user):
        txt.insert(END, "\n" + "Bot - Accommodation for students is available for boys and girls. However, extra charges will be incured.")
    elif re.search(r"\b(entry\s*requirements)\b", user):
        txt.insert(END, "\n" + "Bot - You need atleast 65% percentile in any engineering entrance exam (JEE/State Exam).")
    elif re.search(r"documents.*?application", user):
        txt.insert(END, "\n" + "Bot - Any government-approved identification, 10th and 12th certificates, entrance exam admit cards.")
    elif re.search(r"how long.*?receive approval list", user):
        txt.insert(END, "\n" + "Bot - Around 15-20 days.")
    elif re.search(r".*?campus.*?", user):
        txt.insert(END, "\n" + "Bot - The campus is lively indeed! Our campus is the second largest in SIU, with architecture inspired from the Vatican City.")
    elif re.search(r".*?fees.*?", user):
        txt.insert(END, "\n" + "Bot - The fees are normally around 12 lakh for the entire course, but if you have a domicile in Nagpur, the fees can be reduced by Rs. 40,000.")
    elif re.search(r".*?facilities.*?|available.*?facilities|facilities.*?available", user):
        txt.insert(END, "\n" + "Bot - We have a large library, a sports complex, a gym, a mess for the hostellers and a cafeteria. There is also a stationery shop near the mess.")
    elif re.search(r"*?internship.*?placements|.*?placements.*?internship", user):
        txt.insert(END, "\n" + "Bot - For placements, we make a lot of effort in ensuring that our students get placed at great companies. This ranges from training the students in soft skills & interviews to assigning industry-relevant projects.\n\nFor the internship, it is mandatory for students to get a summer internship after completing their second year.")
    elif re.search(r".*?internships.*?|.*?internship.*?", user):
        txt.insert(END, "\n" + "Bot - For the internship, it is mandatory for students to get a summer internship after completing their second year.")
    elif re.search(r".*?placements.*?|.*?placement.*?", user):
        txt.insert(END, "\n" + "Bot - For placements, we make a lot of effort in ensuring that our students get placed at great companies. This ranges from training the students in soft skills & interviews to assigning industry-relevant projects.")
    elif re.search(r".*?companies.*?"):
        txt.insert(END, "\n" + "Bot - So many! From the giants of Accenture and Acquia to growing companies like Cognizant and GlobalLogic, a lot of reputed companies hire our prestigious students.\n\nFor more information, check out our website.")
    elif re.search(r"\b(medical\s*leave)\b", user):
        txt.insert(END, "\n" + "Bot - To apply for a medical leave, you have to inform the HOD, Academic Incharge and Class Incharge by email atleast a day before. Then, after receiving receiving the medical certificate, submit an application with the certificate attached.")
    elif re.search(r".*?research.*?", user):
        txt.insert(END, "\n" + "Bot - We do indeed cultivate research culture into students. Most of our faculty are doctorates after all. By assigning semester projects, we give students the opportunity to tackle real-life problems and engage in continuous learning. Students can use these projects to move further in the field of scientific research.")
    else:
        txt.insert(END, "\n" + "Bot - Sorry! I didn't got you.")
    e.delete(0, END)    


txt = Text(root)
txt.grid(row=0, column=0, columnspan=2)
e = Entry(root, width=100)
e.grid(row=1, column=0)
send = Button(root, text="Send", command=send).grid(row=1, column=1)
root.mainloop()