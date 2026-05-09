def view_log(): #this is where all the info gathered by the user is seen
    print("Welcome to view log Page")
    print("the user for today" , username )
    print("the info gather by" , username)
    print(patient_list)#shows all patients attended to in the day and their info

    print("\n--- Current Patients ---")
    if not patient_list:
        print("No patients currently admitted.")
    else:
        print(f"{'No.':<5}{'Name':<15}{'Age':<5}{'State':<15}{'Room':<10}{'Admitted':<25}")
        print("-" * 75)
        for i, patient in enumerate(patient_list, start=1):
            print(
                f"{i:<5}{patient['name']:<15}{patient['age']:<5}{patient['state']:<15}{patient['room']:<10}{patient['datetime']}")

    print("\n--- Discharged Patients ---")
    if not discharged_list:
        print("No patients have been discharged yet.")
    else:
        print(f"{'No.':<5}{'Name':<15}{'Age':<5}{'State':<15}{'Room':<10}{'Admitted':<25}")
        print("-" * 75)
        for attempt, patient in enumerate(discharged_list, start=1):
            print(
                f"{i:<5}{patient['name']:<15}{patient['age']:<5}{patient['state']:<15}{patient['room']:<10}{patient['datetime']}")


def remove_patient():
    print("Welcome to remove patient")
    if len(patient_list) == 0:
        print("no patient to remove")
        return
    return_name = input("Enter your removed_patient name")
    for patient in patient_list:
        if patient['name'] == return_name:
            patient_list.remove(patient)
            discharged_list.append(patient)
            print('removed patient SUCCESSFULLY')
            return



from datetime import datetime

patient_list = []
discharged_list = []


def add_patient():
    if len(patient_list) < 10:
        patient_name = input("Enter your patient name")
        patient_age = input("Enter your patient age")
        patient_state = input("Enter your patient state")
        patient_room = input("Enter your patient room")
        current = datetime.now()
        print('patient info')

        patient_info = {"name": patient_name, "age": patient_age, "state": patient_state, "room": patient_room,
                        "datetime": current}
        patient_list.append(patient_info)

        print("Patient info added successfully!")
        print(patient_info)
        # Add to patient_list

    else:
        print("Patient list is full (max 10 patients).")


def dashboard():
    while True:
        print("Welcome To Dashboard")
        print('press 1 : add patient')
        print('press 2 : remove patient')
        print('press 3 : view log')
        print('press 4 : back to login')
        choice = int(input("Enter your choice"))
        if choice == 1:
            add_patient()
        elif choice == 2:
            remove_patient()
        elif choice == 3:
            view_log()
        elif choice == 4:
            login()
        else:
            print("invalid choice.....{1-4}try again")


def login():
    print("Welcome to Login Page")


created_username = input("Enter your username")
created_password = input("Enter your password")

max_try = 3
print('re-enter details for confirmation')
for i in range(max_try):
    username = input("Enter your username")
    password = input("Enter your password")

    if username == created_username and password == created_password:
        print("Login Successful")
        dashboard()
        break

    else:
        print("Login Failed....try again")


def remove_patient ():
    print("Welcome to remove patient")
    if len(patient_list) < 0 :
        print("no patient to remove")
        return
    return_name = input("Enter your removed_patient name")
    for patient in patient_list:
        if patient ['name'] == return_name:
            patient_list.remove(patient)
            discharged_list.append(patient)
            print('removed patient SUCCESSFULLY')
            return




from datetime import datetime
patient_list = []
discharged_list = []

def add_patient():
    if len(patient_list) < 10:
        patient_name = input("Enter your patient name")
        patient_age = input("Enter your patient age")
        patient_state = input("Enter your patient state")
        patient_room = input("Enter your patient room")
        current = datetime.now()
        print('patient info')

        patient_info = {"name": patient_name,"age": patient_age,"state": patient_state,"room": patient_room,"datetime": current}
        patient_list.append(patient_info)

        print("Patient info added successfully!")
        print(patient_info)
# Add to patient_list
        patient_list.append(patient_info)
    else :
            print("Patient list is full (max 10 patients).")





def dashboard():
    while True:
             print("Welcome To Dashboard")
             print('press 1 : add patient')
             print('press 2 : remove patient')
             print('press 3 : view log')
             print('press 4 : back to login')
             choice = int(input("Enter your choice"))
             if choice == 1:
                    add_patient()
             elif choice == 2:
                     remove_patient()
             elif choice == 3:
                     view_log()
             elif choice == 4:
                 login()
             else :
                    print("invalid choice.....{1-4}try again")




def login ():
    print("Welcome to Login Page")
created_username = input("Enter your username")
created_password = input("Enter your password")

max_try=3
print('re-enter details for confirmation')
for i in range(max_try):
    username = input("Enter your username")
    password = input("Enter your password")


    if username == created_username and password == created_password:
        print("Login Successful")
        dashboard()
        break

    else :
     print("Login Failed....try again")

