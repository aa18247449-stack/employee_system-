employees = []


while True:
    print("\n====نظام ادارة الموظفين====")
    print("1.اضافة موظف")
    print("2.عرض الموظفين")
    print("3.البحث عن موظف")
    print("4.تعديل بيانات موظف")
    print("5.حذف موظف")
    print("6.خروج")

    choice = input("اختر عمليه:")

    if choice == "1.":
        name = input("اسم الموظف:")
        age = input("العمر:")
        job = input("الوظيفه:")

        employee = {
           "name":name,
           "age":age,
           "job":job,
        }

        employees.append(employee)
        print("تمت اضافة الموظف")

    elif choice == "2.":
      if len (employees) == 0:
         print("لا يوجد موظفين")
      else:
         for i, emp in enumerate (employees):
            print(f"\n الرقم{i}")
            print(f"الاسم: {emp['name']}")
            print(f"العمر: {emp['age']}")
            print(f"الوظيفه: {emp['job']}")

    elif choice == "3.":
         search = input("ادخل اسم الموظف:")
         found = False

         for emp in employees:
           if emp ["name"] == search:
            print("تم العثور على الموظف")
            print(emp)
            found = True
            break

         if not found :
          print("غير موجود")      

    elif choice == "4.":
         search = input("اسم الموظف للتعديل:") 
         found = False

         for emp in employees:
             if emp ["name"] == search:
                 print("تم العثور على الموظف")

                 new_name = input("اسم جديد:")
                 new_age = input("عمر جديد:")
                 new_job = input("وظيفه جديده:")

                 if new_name != "":
                   emp ["name"] = new_name
                 if new_age != "":
                  emp ["age"] = new_age
                 if new_job != "":
                  emp ["job"] = new_job 

                  print("تم التعديل") 
                  found = True
                  break

         if not found:
          print("غير موجود")

    elif choice == "5.":
          search = input("اسم الموظف المحذوف:")  

          for emp in employees:
            if emp ["name"] == search:
               employees . remove(emp)
               print("تم الحذف")
               break
          
          else:
             print("غير موجود")
 
    elif choice == "6.":
       print("تم الخروج")
       break
    else:
       print("اختيار غير صحيح")