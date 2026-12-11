path=r"C:\Users\Harin\OneDrive\Desktop\AI_session\read_faq\data\faq.md"
file=open(path,"r")
content=file.read()
print(content)
file.close()
def read_faq(path):

    faq = {}

    with open(path, "r") as file:
        lines = file.readlines()

    current_heading = ""
    answer_lines = []

    for line in lines:

        line = line.strip()

        if line.startswith("##"):

            if current_heading:
                faq[current_heading] = " ".join(answer_lines)

            heading = line.replace("##", "").strip()

            current_heading = heading
            answer_lines = []

        elif line:
            answer_lines.append(line)

    if current_heading:
        faq[current_heading] = " ".join(answer_lines)

    return faq


path = r"C:\Users\Harin\Downloads\faq.md"

result = read_faq(path)


while True:

    print("\n========== COLLEGE FAQ SYSTEM ==========")
    print("1. Display all FAQ headings")
    print("2. Search FAQ by heading")
    print("3. Display all questions and answers")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        for heading in result:
            print(heading)

    elif choice == "2":

        search = input("Enter heading to search: ")

        if search in result:
            print("Answer:", result[search])
        else:
            print("Heading not found!")

    elif choice == "3":

        for heading, answer in result.items():
            print("\nHeading:", heading)
            print("Answer:", answer)

    elif choice == "4":

        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")