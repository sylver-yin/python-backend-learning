print("My own text converter for personal usage. It quits automatically.")

case_prompt = "Please, choose the type of case you want: \n1. UPPERCASE; 2. lowercase; 3. Title Case;\n"
text_prompt = "Please, type the text you want to convert:\n"

user_text = input(text_prompt)
case_type = input(case_prompt).lower().strip()
if case_type == "1":
    print(user_text.upper())
elif case_type == "2":
    print(user_text.lower())
elif user_text == "3":
    print(user_text.title())
