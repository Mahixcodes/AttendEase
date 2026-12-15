import json
with open("requests.json", "r") as file:
    request = json.load(file)

while True:

    print("=" * 40)
    print("       WELCOME TO AttendEase")
    print("=" * 40)

    print("1. Student Panel")
    print("2. Club Incharge Panel")
    print("3. HOD Panel")
    print("4. Mentor Panel")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    # STUDENT PANEL
    if choice == 1:

        print("\nWELCOME TO STUDENT PANEL")
        print("1. Submit Attendance Request")
        print("2. Track Your Request")

        student_choice = int(input("Enter your choice: "))

        if student_choice == 1:

            name = input("Enter your full name: ")
            enrollment = input("Enter your enrollment number: ")
            branch = input("Enter your branch: ")
            semester = input("Enter your semester: ")
            section = input("Enter your section: ")
            club = input("Enter your club name: ")
            event = input("Enter your event name: ")
            event_date = input("Enter event date: ")
            class_missed=input("Enter subject code for class you have missed ")

            request_number = len(request) + 1
            request_id = "AT00" + str(request_number)

            student = {
                "name": name,
                "enrollment": enrollment,
                "branch": branch,
                "semester": semester,
                "section": section,
                "club": club,
                "event": event,
                "event_date": event_date,
                "class_missed":class_missed,
                "request_id": request_id,
                "status": "submitted"
            }

            request.append(student)
            with open("requests.json", "w") as file:
                json.dump(request, file, indent=4)

            print("\nRequest submitted successfully!")
            print("Your Request ID:", request_id)

        elif student_choice == 2:

            request_id = input("Enter your Request ID: ")

            for student in request:

                if student["request_id"] == request_id:

                    print("Request Status:", student["status"])

                    if "rejection_reason" in student:
                        print("Rejection Reason:", student["rejection_reason"])

                    break

            else:
                print("Request ID does not exist.")

    # CLUB INCHARGE PANEL
    elif choice == 2:

        print("\nWELCOME TO CLUB INCHARGE PANEL")
        print("1. View Submitted Requests")
        print("2. Return to Main Menu")

        club_choice = int(input("Enter your choice: "))

        if club_choice == 1:

            print("\nSUBMITTED REQUESTS")

            for student in request:

                if student["status"] == "submitted":
                    print(student)

            requestID = input("\nEnter Request ID to process: ")

            for student in request:

                if (student["request_id"] == requestID
                        and student["status"] == "submitted"):

                    print("1. ACCEPT")
                    print("2. REJECT")

                    incharge_choice = int(input("Enter your choice: "))

                    if incharge_choice == 1:

                        student["status"] = "ACCEPTED"
                        with open("requests.json", "w") as file:
                            json.dump(request, file, indent=4)
                        print("Request accepted successfully!")

                    elif incharge_choice == 2:

                        reason = input("Enter rejection reason: ")
                        student["status"] = "REJECTED"
                        student["rejection_reason"] = reason
                        with open("requests.json", "w") as file:
                            json.dump(request, file, indent=4)

                        print("Request rejected!")

                    else:
                        print("INVALID CHOICE")

                    break

            else:
                print("No matching submitted request found.")

        elif club_choice == 2:
            print("Returning to Main Menu")

        else:
            print("INVALID CHOICE")

    # HOD PANEL
    elif choice == 3:

        print("\nWELCOME TO HOD PANEL")
        print("1. View Pending Requests")
        print("2. Search Request by ID")
        print("3. View My Approved Requests")
        print("4.View My Rejected Requests")
        print("5.Return To Main Menu")
        hod_choice=int(input("enter your choice"))
        if(hod_choice==1):
            print("\n View Pending Requests")
            for student in request:

                if((student["status"])=="ACCEPTED"):
                    print(student)
                    print("1.ACCEPT")
                    print("2.REJECT")

                    choice1=int(input("enter your choice"))
                    if(choice1==1):
                        print("request accepted")
                        student["status"]="HOD_APPROVED"
                    elif(choice1==2):
                        print("request rejected")
                        rejection_reason=input("enter rejection reason")
                        student["rejection_reason"] = rejection_reason
                        student["status"]="HOD_REJECTED"

                        
                    else:
                        print("INVALID CHOICE")
        elif(hod_choice==2):
            print("\n Serch Request By ID")
            requestid=input("enter request id")
            for student in request:
                if ((student["request_id"])==requestid):
                    print(student)
                    break
            else:
                print("request id does not exit")
        elif(hod_choice==3):
            print("\n View My Approved Request")
            for student in request:

                if(student["status"]=="HOD_APPROVED"):
                    with open("requests.json", "w") as file:
                        json.dump(request, file, indent=4)
                    print(student)          

        elif(hod_choice==4):
            print("\n View My Rejected Request")
            for student in request:

                if((student["status"])=="HOD_REJECTED"):
                    with open("requests.json", "w") as file:
                        json.dump(request, file, indent=4)
                    print(student)
        elif(hod_choice==5):
            print("\nReturning  To Main Menu")
    # MENTOR PANEL
    elif choice == 4:

        print("\nWELCOME TO MENTOR PANEL")
        print("1. View Pending Attendance Requests")
        print("2. Search Request By ID")
        print("3. View Completed Requests")
        print("4. Return To Main Menu")

        mentor_choice = int(input("Enter your choice: "))

        # OPTION 1: VIEW PENDING REQUESTS
        if mentor_choice == 1:

            print("\nPENDING ATTENDANCE REQUESTS")

            found = False

            for student in request:

                if student["status"] == "HOD_APPROVED":
                    print(student)
                    found = True

            if found:

                reqid = input("\nEnter Request ID you want to update: ")

                for student in request:

                    if (student["request_id"] == reqid
                            and student["status"] == "HOD_APPROVED"):

                        print("\nStudent Attendance Updated Successfully!")
                        student["status"] = "COMPLETED"
                        with open("requests.json", "w") as file:
                            json.dump(request, file, indent=4)
                        break

                else:
                    print("No matching pending request found.")

            else:
                print("No pending attendance requests.")


        elif mentor_choice == 2:

            print("\nSEARCH REQUEST BY ID")

            reqid = input("Enter Request ID: ")

            for student in request:

                if student["request_id"] == reqid:
                    print(student)
                    break

            else:
                print("Request ID does not exist.")


        elif mentor_choice == 3:

            print("\nCOMPLETED REQUESTS")

            found = False

            for student in request:

                if student["status"] == "COMPLETED":
                    print(student)
                    found = True

            if not found:
                print("No completed requests.")


        elif mentor_choice == 4:

            print("\nReturning To Main Menu")

        else:
            print("INVALID CHOICE")
    elif choice == 5:
        print("Thank you for using AttendEase!")
        break

    else:
        print("INVALID CHOICE")