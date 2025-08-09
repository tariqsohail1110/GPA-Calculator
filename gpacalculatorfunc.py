def calculateGPA ():
    #take input for subjects and labs
    print("Enter the number of Subjects")
    subjects = int(input())
    print("Enter the number of Labs")
    labs = int(input())
    subjects = subjects - labs
    
    #for subjects
    def calculate_subject_gpa(subjects):
        totalgpa_x_crhrs = 0
        gpa_x_crhrs = 0
        while subjects > 0:
            print("Enter subject Name")
            sub_name = input()
            print("Enter subject Marks")
            sub_marks = int(input())
            print("Enter subject Credit Hours")
            sub_cr_hrs = int(input())
            if sub_marks > 85:
                sub_gpa = 4.00
            elif sub_marks > 79 and sub_marks < 86:
                sub_gpa = 3.66
            elif sub_marks > 74 and sub_marks < 80:
                sub_gpa = 3.33
            elif sub_marks > 69 and sub_marks < 75:
                sub_gpa = 3.00
            elif sub_marks > 66 and sub_marks < 70:
                sub_gpa = 2.66
            elif sub_marks > 62 and sub_marks < 67:
                sub_gpa = 2.33
            elif sub_marks > 59 and sub_marks < 63:
                sub_gpa = 2.00
            elif sub_marks > 56 and sub_marks < 60:
                sub_gpa = 1.66
            elif sub_marks > 53 and sub_marks < 57:
                sub_gpa = 1.30
            elif sub_marks > 49 and sub_marks < 54:
                sub_gpa = 1.00
            else: 
                sub_gpa = 0
            print("\nSubject Name: ", sub_name, "\nSubject GPA: ", sub_gpa)
            print()
            gpa_x_crhrs = sub_cr_hrs * sub_gpa
            totalgpa_x_crhrs += gpa_x_crhrs
            subjects -= 1
        return totalgpa_x_crhrs
    
    #for labs
    def calculate_lab_gpa(labs):
        totalgpa_x_crhrslab = 0
        gpa_x_crhrslab = 0
        while labs > 0:
            print("Enter Lab Name")
            lab_name = input()
            print("Enter Lab Marks")
            lab_marks = int(input())
            print("Enter Lab Credit Hours")
            lab_cr_hrs = int(input())
            if lab_marks > 44:
                lab_gpa = 4.00
            elif lab_marks > 39 and lab_marks < 45:
                lab_gpa = 3.66
            elif lab_marks > 34 and lab_marks < 40:
                lab_gpa = 3.33
            elif lab_marks > 29 and lab_marks < 35:
                lab_gpa = 3.00
            elif lab_marks > 24 and lab_marks < 30:
                lab_gpa = 2.66
            else: 
                lab_gpa = 0
            print("\nLab Name: ", lab_name, "\nLab GPA: ", lab_gpa)
            print()
            gpa_x_crhrslab = lab_cr_hrs * lab_gpa
            totalgpa_x_crhrslab += gpa_x_crhrslab
            labs -= 1 
        return totalgpa_x_crhrslab

    # final GPA calculation
    totalgpa_x_crhrs = calculate_subject_gpa(subjects)
    totalgpa_x_crhrslab = calculate_lab_gpa(labs)
    print("Enter your total Credit Hours")
    total_crhrs = int(input())
    grand_total = totalgpa_x_crhrs + totalgpa_x_crhrslab
    GPA = grand_total / total_crhrs
    print("\nYour GPA is: ", GPA)  

calculateGPA()