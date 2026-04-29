print("############### CLINIC QUEUE MANAGEMENT SYSTEM ###############")

Patient_information = {
    11: {"Patient_name": "Effiong", "Status": "Not Admitted", "phonenumber": "012322433", "medical_history": "malaria"},
    33: {"Patient_name": "Geoge", "Status": "Not Admitted", "phonenumber": "012344543", "medical_history": "running stomach"}, 
    22: {"Patient_name": "Blessing", "Status": "Admitted", "phonenumber": "012656786", "medical_history": "high fever"},
    44: {"Patient_name": "Alfred", "Status": "Admitted", "phonenumber": "012889089", "medical_history": "pneumonia"},
    55: {"Patient_name": "Victor", "Status": "Admitted", "phonenumber": "012093876", "medical_history": "lassa fever"},
    66: {"Patient_name": "Angella", "Status": "Not Admitted", "phonenumber": "01246578", "medical_history": "typhoid fever"},
    77: {"Patient_name": "Capa", "Status": "Not Admitted", "phonenumber": "012898767", "medical_history": "malaria"},
    88: {"Patient_name": "Saptue", "Status": "Not Admitted", "phonenumber": "012908090", "medical_history": "body pain"},
    99: {"Patient_name": "Kabbia", "Status": "Admitted", "phonenumber": "012678909", "medical_history": "cancer"},
    10: {"Patient_name": "Rejoice", "Status": "Not Admitted", "phonenumber": "012676655", "medical_history": "severe stomach pain"}
}
Patient_id=0
while True:
    Patient_name = input("\nEnter Patient name: ").title()
    Patient_id = int(input("Enter Patient Id: "))
    try:
        if isinstance(Patient_id, str):
            print("id should be integer")
            continue
        
    
    except ValueError:
        print("Id should be a numeric value")

    if Patient_id in Patient_information:
        patient = Patient_information[Patient_id]

        if patient["Patient_name"] == Patient_name:
            print(f"""
Patient name: {patient['Patient_name']}
Patient ID: {Patient_id}
Status: {patient['Status']}
Phone number: {patient['phonenumber']}
Medical history: {patient['medical_history']}
""")
        else:
            print("Name does not match the ID.")
    else:
        print("Patient ID not found.")

    question = input("Press 1 to quit or any other key to continue: ")
    if question == "1":
        print("System exiting......")
        break