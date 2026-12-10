#University Course & Student Portal Manager
sem1_courses = {"Programming Fundamentals", "ICT", "Applied Physics", "Calculus"}
preme_deficiency = {"Calculus", "ICT", "Basic Mathematics"}
sem1_courses.add("English Composition")
print(sem1_courses.intersection(preme_deficiency))
print(sem1_courses.union(preme_deficiency))
stu_name = input("Enter your Name : ")
stu_name = stu_name.strip().title()
print("NOTE : Roll Number should be of 10 digits.")
roll_num = (input("Enter your Roll Number : "))
length = len(roll_num)
if(length == 10):
	mark1 = float(input("ICT :"))
	if(mark1 >= 0) and (mark1 <= 100):
		mark2 = float(input("PF : "))
		if(mark2 >= 0) and (mark2 <= 100):
			mark3 = float(input("Physics : "))
			if(mark3 >= 0) and (mark3 <= 100):
				student_profile = { 
				"Name" : stu_name,
				"Roll Number" : roll_num,
				"Marks" : {
				"ICT" : mark1,
				"PF" : mark2,
				"Physics" : mark3}}
				student_profile["Department"] = "Software Engineering"
				print(student_profile.keys())
				print(student_profile["Marks"])
				print(student_profile.get("Scholarship", "Not evaluated yet"))
				average = (mark1 + mark2 + mark3)/3
				print("Average Marks : ", average)
				if(average >= 85):
					student_profile["Scholarship"] = "Merit Scholarship Approved"
				else:
					student_profile["Scholarship"] = "Standard Enrollment"
				print(student_profile)
			else:
				print("Invalid Marks Entered!")
		else:
			print("Invalid Marks Entered!")
	else:
		print("Invalid Marks Entered!")
else:
	print("Invalid Roll Number!")
