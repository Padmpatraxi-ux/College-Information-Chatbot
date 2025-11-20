import webbrowser

print("Lachoo College ChatBot: Hello! Ask me anything. Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    # Greetings
    if "hello" in user or "hi" in user:
        print("Bot: Hello! Welcome to Lachoo Memorial College 😊")

    # Courses
    elif "courses" in user or "course" in user:
        print("Bot: Lachoo College offers BCA, BBA, B.Sc, M.Sc, B.Pharm, M.Pharm, D.Pharm, and many more.")

    # Departments
    elif "department" in user or "departments" in user:
        print("Bot: Departments include Science, Pharmacy, Computer Science, Management, and Humanities.")

    # Admissions
    elif "admission" in user or "apply" in user:
        print("Bot: Admissions start in June–July. You can apply online through the official website.")

    # Fee Structure
    elif "fees" in user or "fee" in user:
        print("Bot: Fees depend on the course. Please check the website or contact the office for exact details.")

    # Contact info
    elif "contact" in user or "phone" in user or "helpline" in user:
        print("Bot: You can contact the college at 0291-2546346.")

    # Location
    elif "location" in user or "where" in user:
        print("Bot: Lachoo Memorial College is located in Jodhpur, Rajasthan.")

    # Hostel
    elif "hostel" in user:
        print("Bot: Yes, hostel facilities are available for both boys and girls.")

    # Library
    elif "library" in user:
        print("Bot: The college has a large digital and physical library for students.")

    # Faculty
    elif "faculty" in user or "teachers" in user:
        print("Bot: The college has highly experienced and qualified faculty in all departments.")

    # Placements
    elif "placement" in user or "placements" in user:
        print("Bot: The college provides good placement opportunities, especially in Pharmacy & Computer Science.")

    # Timings
    elif "timing" in user or "time" in user:
        print("Bot: College timings are usually 9:00 AM to 4:00 PM depending on the course.")

    # Events
    elif "event" in user or "fest" in user:
        print("Bot: The college organizes cultural fests, sports events, and academic seminars every year.")

    # Principal
    elif "principal" in user:
        print("Bot: Please check the latest update from the official website for the current principal.")

    # Visit Website
    elif "website" in user or "link" in user:
        print("Bot: Opening Lachoo College website for more details...")
        webbrowser.open("https://www.lachoomemorial.org/")

    # Exit
    elif "bye" in user:
        print("Bot: Goodbye! Have a great day 😊")
        break

    # Unknown Case
    else:
        print("Bot: Sorry, I don't understand. Please ask about college, courses, timing, website, etc.")
