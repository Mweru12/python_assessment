test_score = int(input("Enter your test score: "))

if 80 <= test_score <= 100:
    print("Excellent")
elif 50 <= test_score <= 79:
    print("Good")
elif 0 <= test_score <= 49:
    print("Needs Improvement")
else:
    print("Invalid score entered.")