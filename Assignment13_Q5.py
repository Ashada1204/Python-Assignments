def display_grade():
    marks = float(input("Enter marks: "))
    
    if marks >= 75:
        print("Output: Distinction")
    elif marks >= 60:
        print("Output: First Class")
    elif marks >= 50:
        print("Output: Second Class")
    else:
        print("Output: Fail")

if __name__ == "__main__":
    display_grade()
