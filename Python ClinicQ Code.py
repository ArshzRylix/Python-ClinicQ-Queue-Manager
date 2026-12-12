def display_waiting_count(queue):
    print(f"--> Patients currently waiting: {len(queue)}\n")


def add_normal_appointment(queue, token_no, patient_name):
    clean_name = patient_name.strip()

    if clean_name == "":
        print("Error: Patient name cannot be empty.")
        display_waiting_count(queue)
        return False

    appointment = (token_no, clean_name, "normal")
    queue.append(appointment)
    print(f"Added NORMAL appointment: Token #{token_no} - {clean_name}")
    display_waiting_count(queue)
    return True


def add_emergency_appointment(queue, token_no, patient_name):
    clean_name = patient_name.strip()

    if clean_name == "":
        print("Error: Patient name cannot be empty.")
        display_waiting_count(queue)
        return False

    appointment = (token_no, clean_name, "emergency")
    queue.insert(0, appointment)
    print(f"Added EMERGENCY appointment: Token #{token_no} - {clean_name} (Moved to front!)")
    display_waiting_count(queue)
    return True


def serve_next_patient(queue):
    if len(queue) == 0:
        print("Queue is empty. No patients to serve.")
    else:
        served = queue.pop(0)
        token = served[0]
        name = served[1]
        p_type = served[2]
        print(f"Now Serving -> Token #{token} | Name: {name} | Type: {p_type.upper()}")

    display_waiting_count(queue)


def cancel_appointment(queue, token_no):
    target = None

    for appt in queue:
        if appt[0] == token_no:
            target = appt
            break

    if target is not None:
        queue.remove(target)
        print(f"Cancelled appointment: Token #{target[0]} - {target[1]}")
    else:
        print(f"Error: Token #{token_no} not found in the queue.")

    display_waiting_count(queue)


def show_full_queue(queue):
    print("\n--- Current Appointment Queue ---")
    if len(queue) == 0:
        print("The queue is currently empty.")
    else:
        position = 1
        for appt in queue:
            token = appt[0]
            name = appt[1]
            p_type = appt[2]
            print(f"{position}. Token #{token} | {name} | [{p_type.upper()}]")
            position += 1

    display_waiting_count(queue)


def show_next_three_patients(queue):
    print("\n--- Next 3 Patients to be Served ---")
    next_three = queue[:3]

    if len(next_three) == 0:
        print("No patients in the queue.")
    else:
        position = 1
        for appt in next_three:
            token = appt[0]
            name = appt[1]
            p_type = appt[2]
            print(f"{position}. Token #{token} | {name} | [{p_type.upper()}]")
            position += 1

    display_waiting_count(queue)


def get_sort_key(appt):
    if appt[2] == "emergency":
        priority = 0
    else:
        priority = 1
    token_no = appt[0]
    return (priority, token_no)


def sort_queue(queue):
    if len(queue) == 0:
        print("Queue is empty. Nothing to sort.")
    else:
        queue.sort(key=get_sort_key)
        print("Queue sorted: Emergency patients first, then by Token Number.")

    display_waiting_count(queue)


def main():
    queue = []
    next_token = 101

    while True:
        print("==========================================")
        print("   CLINICQ - HOSPITAL QUEUE MANAGER")
        print("==========================================")
        print("1. Add Normal Appointment")
        print("2. Add Emergency Appointment (Front)")
        print("3. Serve Next Patient")
        print("4. Cancel Appointment by Token")
        print("5. Show Full Queue")
        print("6. Show Next 3 Patients (Slicing)")
        print("7. Sort Queue (Emergency First, Then Token)")
        print("8. Exit")
        print("------------------------------------------")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            name = input("Enter patient name: ")
            if add_normal_appointment(queue, next_token, name):
                next_token += 1

        elif choice == "2":
            name = input("Enter emergency patient name: ")
            if add_emergency_appointment(queue, next_token, name):
                next_token += 1

        elif choice == "3":
            serve_next_patient(queue)

        elif choice == "4":
            try:
                token = int(input("Enter token number to cancel: "))
                cancel_appointment(queue, token)
            except ValueError:
                print("Invalid input! Please enter a numeric token number.")
                display_waiting_count(queue)

        elif choice == "5":
            show_full_queue(queue)

        elif choice == "6":
            show_next_three_patients(queue)

        elif choice == "7":
            sort_queue(queue)

        elif choice == "8":
            print("Exiting ClinicQ. Have a great day!")
            break

        else:
            print("Invalid choice. Please select a number between 1 and 8.")
            display_waiting_count(queue)


main()