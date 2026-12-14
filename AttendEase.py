
request = []

while True:

    print("=" * 40)
    print("       WELCOME TO AttendEase")
    print("=" * 40)

    print("1. Student Panel")
    print("2. Club Incharge Panel")
    print("3. HOD Panel")
    print("4. Faculty Panel")
    print("5. Mentor Panel")
    print("6. Admin Dashboard")
    print("7. Exit")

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
            classes_missed = input("Enter classes missed: ")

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
                "classes_missed": classes_missed,
                "request_id": request_id,
                "status": "submitted"
            }

            request.append(student)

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

                    print("--------------------------------")
                    print("Request ID:", student["request_id"])
                    print("Student Name:", student["name"])
                    print("Event:", student["event"])
                    print("Event Date:", student["event_date"])
                    print("Classes Missed:", student["classes_missed"])

            requestID = input("\nEnter Request ID to process: ")

            for student in request:

                if (student["request_id"] == requestID
                        and student["status"] == "submitted"):

                    print("1. ACCEPT")
                    print("2. REJECT")

                    incharge_choice = int(input("Enter your choice: "))

                    if incharge_choice == 1:

                        student["status"] = "ACCEPTED"
                        print("Request accepted successfully!")

                    elif incharge_choice == 2:

                        reason = input("Enter rejection reason: ")
                        student["status"] = "REJECTED"
                        student["rejection_reason"] = reason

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
                    print(student)          

        elif(hod_choice==4):
            print("\n View My Rejected Request")
            for student in request:

                if((student["status"])=="HOD_REJECTED"):
                    print(student)
        elif(hod_choice==5):
            print("\nReturning  To Main Menu")



