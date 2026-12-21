
from Tax import Tax
from Staff import Staff

# สร้างพนักงาน 5 คน
staff1 = Staff("มูมู่", "Manager", 15000)
staff2 = Staff("โค้ด", "Accountant", 20000)
staff3 = Staff("จ๊วด", "Programmer", 35000)
staff4 = Staff("เตย์ศิษย์", "Secretary", 50000)
staff5 = Staff("ตาม", "Director", 80000)

# เก็บพนักงานทั้งหมดไว้ใน List
staff_list = [staff1, staff2, staff3, staff4, staff5]

# แสดงข้อมูลและภาษีของพนักงาน
print("===== STAFF TAX REPORT =====")

for staff in staff_list:
    income = staff.yearIncome()
    tax = Tax.calcualteTax(income)

    print("------------------------------")
    print("Name:", staff.name)
    print("Position:", staff.position)
    print("Monthly Salary:", staff.salary, "Baht")
    print("Yearly Income:", income, "Baht")
    print("Tax:", tax, "Baht")

print("==============================")