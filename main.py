import csv
import time
from time import *
from time import perf_counter
import random
import datetime
def login():
    print("=========================")
    print("          Login")
    print("=========================")

    i=0
#uses a while loop
    while i<=3:

    #user input
        username=input("Please enter your staff login: ")
        password=input("Please enter your password: ")
    #selection-checks the username and password is correct
        if username== "staff" and password== "password1":
            print ("Sucessfull Login")
            menu()
        else:
                #shows user number of attempts left 
                i = i + 1
                if i == 1: 
                    print("Login failed. You have three attempts left.")
                elif i == 2:
                    print("Login failed. You have two attempts left.")
                elif i == 3:
                    print("Login failed. You have one attempts left.")
          
    #user used all attempts       
    if i==4:
        print("You have used your four attempts your account has been locked,please exit the program")
        exit()

def menu():
    print("=========================")
    print("         Menu")
    print("=========================")
    #user can chose a number for what they want to do
    print("1. Record pupil details")
    print("2. Calculate length average")
    print("3. Water safety quiz")
    print("4. Reaction test")
    print("5. Store results")
    print("6. Report")
    print("7. Help section ")
    print("8. Exit")

    choice= input("Please enter the number of the option you want to choose:")

    if choice== "1":

        print("You have chosen option 1")
        pupilDetails()
        menu()

    elif choice== "2":
        print("You have chosen option 2")
        lengths()
        menu()

    elif choice== "3":
        print("You have chosen option 3")
        quiz()
        menu()

    elif choice== "4":
        print("You have chosen option 4")
        reaction()
        menu()

    elif choice== "5":
        print("You have chosen option 5")
        StoreResults ()
        menu()

    elif choice== "6":

        print("You have chosen option 6")
        report()
        menu()

    elif choice== "7":

        print("You have chosen option 7")
        help()
        menu()

    elif choice== "8":
        opt=input("You have chose to exit the system. Are you sure you want to do this? Y or N")
        opt = opt. lower()
        if opt=="y":
            print("You will now exit")
            exit()
    else:
        print ("Please enter a valid option")

    menu()


    
def lengths():
#makes the variable global
    global average
    print("============================")
    print("     Number of Lengths      ")
    print("============================")
    # validation so user enters a number and uses while loop
    while True:
        try:
            Firsttime = int(input("How many lengths did you swim on your first attempt,you must a number.:"))
            break
        except:
            print("You must enter a valid number")
    while True:
        try:
            Secondtime = int(input("How many lengths did you swim on your second attempt,you must a number.:"))
            break
        except:
            print("You must enter a valid number")
    average= (Firsttime+Secondtime)/2
    print("Your average lengths is:",(Firsttime+Secondtime)/2)



    # puts student in a group for number of laps they did 
    if average>=13:
        group= "Advanced"
        print(" You are in the advanced group")
        with open("advancedgroup.csv","a") as csvfile:
            writer=csv.writer(csvfile, lineterminator="\n")
            writer.writerow([Name])
        csvfile.close()
    elif average >=7 and average <=12:
        group= "Swimmer"
        print("You are in the middle swimmer group")
        with open("middleswimmergroup.csv","a") as csvfile:
            writer=csv.writer(csvfile, lineterminator="\n")
            writer.writerow([Name])
        csvfile.close()
    else:
        group= "Non-swimmer"
        print("You are in the non-swimmer group")
        with open("nonswimmergroup.csv","a") as csvfile:
            writer=csv.writer(csvfile, lineterminator="\n")
            writer.writerow([Name])
        csvfile.close()        



def pupilDetails():
#makes the variables global
    global Name
    global Surname
    print("=======================")
    print("     Pupil details     ")
    print("=======================")
#asking user for there name, surname and year group
    Name= input("Name:  ")
    Surname= input("Surname:  ")
#validation so user enters a number and uses while loop
    while True:
        try:
            YearGroup= int(input("Year Group: "))

            if YearGroup <11 or YearGroup >14:
                print("You must enter a year group between 11 and 14")
            else:
                break
        except:
            print("You must enter in a number")

#asks user for there gender
    while True:
        Gender= input("Gender (M/F/O):")
        Gender=Gender.upper()
        if Gender== "M" or Gender== "F" or Gender== "O":
           break
        else:
            print(" You must enter a valid gender")

        
        #presence check to ensure that all details have been collected 
    if Name=="" or Surname=="" or YearGroup=="" or Gender=="":
        print("Please type in all details")
        pupilDetails()
#code to create csv
    else:
        
        with open("pupilDetails.csv","a") as csvfile:
            writer=csv.writer(csvfile, lineterminator="\n")
            writer.writerow([Name,Surname,YearGroup,Gender])
        csvfile.close()
        print("Thanks for typing in all details")

def quiz():
#makes the variable global
    global score
#creates the variable score
    score=0
    print("============================")
    print("          QUIZ              ")
    print("============================")
    
    print("=========================")
    print("          Question 1")
    print("=========================")
    input("Press enter  to start quiz")
    print("What number should you call if someone needs help?")
    print("A:203")
    print("B:701")
    print("C:999")
    print("D:671")
    
    #code to make sure the answer is in upper case
    Q1 = input("Enter the letter of the answer which you think is the correct answer: ")
    Q1=Q1.upper()
    if Q1=="C":
        print("Correct")
# if question is right their score goes up
        score=score+1
    else:
        print("Incorrect now you will try question 2")
        
    print("=========================")
    print("          Question 2")
    print("=========================")


   
    print("What colour t-shirts do lifeguards normally wear?")
    print("A:Pink")
    print("B:Blue")
    print("C:Red")
    print("D:Yellow")


    Q2 = input("Enter the letter of the answer which you think is the correct answer: ")
    Q2=Q2.upper()
    if Q2=="D":
            print("Correct")
            score=score+1
            
    else:
        print("Incorrect now you will try question 3")
           
    print("=========================")
    print("          Question 3")
    print("=========================")
    print("If the lifeguard blows his whistle what should you do?")
    print("A:Carry on swimming")
    print("B:Stop and listen")
    print("C:Splash your freind")
    print("D:Get out the pool")



    Q3 = input("Enter the letter of the answer which you think is the correct answer: ")
    Q3=Q3.upper()
    if Q3=="B":
            print("Correct")
            score=score+1
    else:
        print("Incorrect now you will try question 4")
    print("=========================")
    print("          Question 4")
    print("=========================")
    print("What should you throw to help someone?")
    print("A:Shampoo")
    print("B:Your teacher")
    print("C:A brick")
    print("D:A Life Ring")



    Q4 = input("Enter the letter of the answer which you think is the correct answer: ")
    Q4=Q4.upper()
    if Q4=="D":
            print("Correct")
            score=score+1
    else:
        print("Incorrect now you will try question 5")
    print("=========================")
    print("          Question 5")
    print("=========================")
    print("If you hurt yourself in a swimming pool without your Teachers who should you tell?")
    print("A:Lifeguard")
    print("B:Friend")
    print("C:A Stanger")
    
    Q5 = input("Enter the letter of the answer which you think is the correct answer: ")
    Q5=Q5.upper()
    if Q5=="A":
            print("Correct")
            score=score+1
    else:
        print("Incorrect")

    print("=========================")
    print("          Question 6")
    print("=========================")
    print("When are you allowed into the water?")
    print("A:When your friends are ready")
    print("B:When teacher allows to")
    print("C:When teacher is getting ready")
    print("D:Straight after you ready and teacher isnt")
    
    Q6 = input("Enter the letter of the answer which you think is the correct answer: ")
    Q6=Q6.upper()
    if Q6=="B":
        #tells the student their overall score from the quiz
            print("Correct,you have now finshed the quiz")
            score=score+1
    else:
        print("Incorrect you have now completed the Quiz")

    print("You scored: ", score)

def reaction():
#makes the variable global
    global final
    print("=======================")
    print("     Reaction time     ")
    print("=======================")

    
    print("You need to the enter button when I say go!!!! You must hit enter within 1 second to complete the challenge.")
    attempt= 1

    while attempt <=3:
        print("Are you ready")
        sleep(2)
        print("Steady")
        sleep(random.randint(0,10))
        print("GOOOOOOOOOOOOO!!!!!!!!!!!!!!!!!")
        first= perf_counter()
        input()
        second=perf_counter()
        final=second-first
        final=round(final,2)
        print(final)

        if final<=0.7:
            score= 10
            print("Well done you have completed the reaction timer, your score is:",score)
           #gives student 4 attmepts         
            break
        else:
            attempt= attempt+1
            attemptsleft=4-attempt
            print("Reaction timer failed. You have " ,attemptsleft, "attempts left")
    if attempt==4:
        score=0
        print("You have used all your attempts and you have failed the reaction timer. Your score is: ",score)

def StoreResults():
    global Name
    global Surname
    global score
    global average
    global final


    print("=======================")
    print("     Store results     ")
    print("=======================")
#makes sure the user has inputed all their data before its stored
    complete= input("Before you can store your data you must entered number of laps, answered all the question on the quiz and got your time from the reaction timer. Y/N")
    complete.upper
#if they havent entered in all the code it foes back to rhe start
    if complete== "N":
        complete=complete.upper()
        print("Your results havent been stored you will now go back to the menu" )
        menu()

    elif complete=="Y":
        complete=complete.upper()
        #creates a csv file called results
        with open("Results.csv","a") as csvfile:
            writer=csv.writer(csvfile, lineterminator="\n")
            writer.writerow([Name,Surname,score,average,final])
        csvfile.close()

        print("Results stored")
    else:
        print("You need to enter either Y or N")
        StoreResults()

def report():
    print("=========================")
    print("         Report Menu")
    print("=========================")

    print("1.Pupil results data  ")
    print("2.Advanced List")
    print("3.Middle Swimmer List")
    print("4.Non- Swimmer List")
    print("5.Gender list  ")
    print("6.Exit")

    choice=input("Select the report you want to produce")

    if choice== "1":
        print("You have chosen option 1")
        resultsfile= open("scoredata.txt","w")
        resultsfile.write("Bayside High School Lakeside Activity Centre Trip\n\n")
        resultsfile.write("Pupils results data\n\n")
        todays_date=datetime.date.today()
        resultsfile.write("Report Created: " + str (todays_date) + "\n\n")

        with open ("Results.csv","r") as csvfile:
            csvreader=csv.reader(csvfile)
            for row in csvreader:
                name=row[0]
                surname=row[1]
                quiz=row[2]
                average=row[3]
                time=row[4]
                print(name,surname,quiz,average,time)
                resultsfile.write("Name: " +str(name) + "\n")
                resultsfile.write("Surname: " +str(surname) + "\n")
                resultsfile.write("Quiz score: " +str(quiz) + "\n")
                resultsfile.write("Average lengths: " +str(average) + "\n")
                resultsfile.write("Reaction time: " +str(time) + "\n")

            resultsfile.close()
        report()


    if choice== "2":
        print("You have chosen option 2")
        def bubblesort(sortlist):
            for outerloop in range(0,len(sortlist)-1):
                sorted = True
                for innerloop in range (0, len (sortlist)-(1+outerloop)):
                    if sortlist[innerloop]>sortlist[innerloop+1]:
                        temp=sortlist[innerloop]
                        sortlist[innerloop]= sortlist[innerloop+1]
                        sortlist[innerloop+1] = temp
                        sorted = False
                if sorted==True:

                    return sortlist


        pupils=[]

        with open ("advancedgroup.csv","r") as csvfile:
             csvreader=csv.reader(csvfile)
             for row in csvreader:
                 name= row[0]
                 pupils.append (name)

        with open("sortedadvancedgroup.csv","w") as csvfile:
             for i in range (0,len(pupils)):
                 writer=csv.writer(csvfile, lineterminator="\n")
                 writer.writerow([pupils[i]])
        csvfile.close
        print("The report has now been created, please check your files")
        groupfile= open("advancedgroup.txt","w")
        groupfile.write("Bayside High School Lakeside Activity Centre Trip\n\n")
        groupfile.write("Advanced group\n\n")
        todays_date=datetime.date.today()
        groupfile.write("Report Created: " + str (todays_date) + "\n\n")


        with open ("sortedadvancedgroup.csv","r") as csvfile:
            csvreader=csv.reader(csvfile)
            for row in csvreader:
                name=row[0]

                groupfile.write(str(name) + "\n")
                

        groupfile.close()
        report()
    if choice== "3":
        print("You have chosen option 3")
        def bubblesort(sortlist):
            for outerloop in range(0,len(sortlist)-1):
                sorted = True
                for innerloop in range (0, len (sortlist)-(1+outerloop)):
                    if sortlist[innerloop]>sortlist[innerloop+1]:
                        temp=sortlist[innerloop]
                        sortlist[innerloop]= sortlist[innerloop+1]
                        sortlist[innerloop+1] = temp
                        sorted = False
                if sorted==True:

                    return sortlist


        pupils=[]

        with open ("middleswimmergroup.csv","r") as csvfile:
             csvreader=csv.reader(csvfile)
             for row in csvreader:
                 name= row[0]
                 pupils.append (name)

        with open("sortedmiddlegroup.csv","w") as csvfile:
             for i in range (0,len(pupils)):
                 writer=csv.writer(csvfile, lineterminator="\n")
                 writer.writerow([pupils[i]])
        csvfile.close
        print("The report has now been created, please check your files")
        groupfile= open("middleswimmergroup.txt","w")
        groupfile.write("Bayside High School Lakeside Activity Centre Trip\n\n")
        groupfile.write("Advanced group\n\n")
        todays_date=datetime.date.today()
        groupfile.write("Report Created: " + str (todays_date) + "\n\n")


        with open ("sortedmiddlegroup.csv","r") as csvfile:
            csvreader=csv.reader(csvfile)
            for row in csvreader:
                name=row[0]

                groupfile.write(str(name) + "\n")
                

        groupfile.close()
        report()
    if choice== "4":
        print("You have chosen option 4")
        def bubblesort(sortlist):
            for outerloop in range(0,len(sortlist)-1):
                sorted = True
                for innerloop in range (0, len (sortlist)-(1+outerloop)):
                    if sortlist[innerloop]>sortlist[innerloop+1]:
                        temp=sortlist[innerloop]
                        sortlist[innerloop]= sortlist[innerloop+1]
                        sortlist[innerloop+1] = temp
                        sorted = False
                if sorted==True:

                    return sortlist


        pupils=[]

        with open ("nonswimmergroup.csv","r") as csvfile:
             csvreader=csv.reader(csvfile)
             for row in csvreader:
                 name= row[0]
                 pupils.append (name)

        with open("sortednon-swimmergroup.csv","w") as csvfile:
             for i in range (0,len(pupils)):
                 writer=csv.writer(csvfile, lineterminator="\n")
                 writer.writerow([pupils[i]])
        csvfile.close
        print("The report has now been created, please check your files")
        groupfile= open("nonswimmergroup.txt","w")
        groupfile.write("Bayside High School Lakeside Activity Centre Trip\n\n")
        groupfile.write("Advanced group\n\n")
        todays_date=datetime.date.today()
        groupfile.write("Report Created: " + str (todays_date) + "\n\n")


        with open ("sortednon-swimmergroup.csv","r") as csvfile:
            csvreader=csv.reader(csvfile)
            for row in csvreader:
                name=row[0]

                groupfile.write(str(name) + "\n")
                

        groupfile.close()
        report()

        
    elif choice== "5":
        print("You have chosen option 5")
        gender=input("Chose the gender you would like to search for M/F/O")
        gender=gender.upper()

        if gender== "F":
            femalefile= open("Female.txt","w")
            femalefile.write("Bayside High School Lakeside Activity Centre Trip\n\n")
            femalefile.write("Female Students\n\n")
            todays_date=datetime.date.today()
            femalefile.write("Report Created: " + str (todays_date) + "\n\n")

            with open ("pupilDetails.csv","r") as csvfile:
                    csvreader=csv.reader(csvfile)
                    for row in csvreader:
                        if row[3]=="F":
                            name=row[0]
                            surname=row[1]
                            year=row[2]
                            print(name,surname,year)
                            femalefile.write("Name: " +str(name) + "\n")
                            femalefile.write("Surname: " +str(surname) + "\n")
                            femalefile.write("Year: " +str(year) + "\n")

            print("Your results have been stored now check your files.")            
            femalefile.close()

        elif gender== "M":
            malefile= open("Male.txt","w")
            malefile.write("Bayside High School Lakeside Activity Centre Trip\n\n")
            malefile.write("Male Students\n\n")
            todays_date=datetime.date.today()
            malefile.write("Report Created: " + str (todays_date) + "\n\n")

            with open ("pupilDetails.csv","r") as csvfile:
                csvreader=csv.reader(csvfile)
                for row in csvreader:
                    if row[3]=="M":
                        name=row[0]
                        surname=row[1]
                        year=row[2]
                        print(name,surname,year)
                        malefile.write("Name: " +str(name) + "\n")
                        malefile.write("Surname: " +str(surname) + "\n")
                        malefile.write("Year: " +str(year) + "\n")

            print("Your results have been stored now check your files.")
            malefile.close()

        elif gender== "O":
            otherfile= open("Male.txt","w")
            otherfile.write("Bayside High School Lakeside Activity Centre Trip\n\n")
            otherfile.write("Other Students\n\n")
            todays_date=datetime.date.today()
            otherfile.write("Report Created: " + str (todays_date) + "\n\n")

            with open ("pupilDetails.csv","r") as csvfile:
                csvreader=csv.reader(csvfile)
                for row in csvreader:
                    if row[3]=="O":
                        name=row[0]
                        surname=row[1]
                        year=row[2]
                        print(name,surname,year)
                        otherfile.write("Name: " +str(name) + "\n")
                        otherfile.write("Surname: " +str(surname) + "\n")
                        otherfile.write("Year: " +str(year) + "\n")
            
            print("Your results have been stored now check your files.")
            otherfile.close()

        else:
            print("Invalid option")
            report()




    elif choice== "6":
        menu()

def help():
    print("=========================")
    print("         Help Section")
    print("=========================")

    print("WELCOME TO THE HELP MENU.\nWHAT DO YOU NEED HELP WITH?\nPLEASE CHOOSE ONE OF THE FOLLOWING:")
    print("1.AN ERROR HAS OCCURED ")
    print("2.RECORDING LAPS")
    print("3.HOW DO I GET SCORES?")
    print("4.HOW DO I RE-ENTER MY DETAILS")
    print("5.HOW DO I CHECK MY SWIM LEVEL ")
    print("6.Exit")

    choice= input("please choose an option")
    #check to see what option they have chose and give them a solution
    while True:#each option gives a different solution to a different problem
        if choice=="1":
            print("you have chosen option 1- Error\n If an error message appears you moslt likely entered wrong piece of data, so back and make sure you enter all data correctly")
            help()
        elif choice=="2":
            print("you have chosen option 2- Laps\n You can record your laps in the menu on option 2. You enter the first number that you did on your first try and then the second on the second try")
            help()
        elif choice=="3":
            print("you have chosen option 3- Scores\n You get your score by completing the water saftey quiz. You start the quiz by choosing option three in the menu. Then the questions will appear and you enter the letter whiich you think is the correct answer.")
            help()
        elif choice=="4":
            print("you have chosen option 4- Details\n You can re-enter your details by exiting and entering the deatils again.")
            help()
        elif choice=="5":
            print("you have chosen option 5- Swim Level\n You get your swim level after you complete your average laps, so go back to that and it will tell you your swimming group")
            help()
        elif choice=="6":
            opt=input("You have chose to exit the system. Are you sure you want to do this? Y or N")
            opt = opt. lower()
            if opt=="y":
                print("You will now exit")
                exit()
        else:
            print ("Please enter a valid option")
            help()




login()    

            






