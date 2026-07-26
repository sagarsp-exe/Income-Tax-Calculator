# Simple Income Tax Calculator

inc = int(input("Enter the income amount: "))
tax_inc = 0         # tax_inc - to find the tax amount for the income.
tax = 0             # tax - the amount of tax to be paid. 
tax1 = 0            # tax1 - the amount of tax to be paid for the income between 4 lakhs and 8 lakhs.  
tax2 = 0            # tax2 - the amount of tax to be paid for the income between 8 lakhs and 12 lakhs. 
tax3 = 0            # tax3 - the amount of tax to be paid for the income between 12 lakhs and 16 lakhs.
tax4 = 0            # tax4 - the amount of tax to be paid for the income between 16 lakhs and 20 lakhs.
tax5 = 0            # tax5 - the amount of tax to be paid for the income between 20 lakhs and 24 lakhs.
tax6 = 0            # tax6 - the amount of tax to be paid for the income above 24 lakhs.

if inc <= 400000:
    tax = 0
    print("The Tax amount is ", tax)

elif inc <= 800000:
    tax_inc = (inc - 400000)
    tax1 = (tax_inc * 5/100)
    print("The Tax amount is ", tax1)

elif inc <= 1200000:
    tax_inc = (inc - 800000)
    tax2 = ((400000 * 5/100) + (tax_inc * 10/100))
    print("The Tax amount is ", tax2)

elif inc <= 1600000:
    tax_inc = (inc - 1200000)
    tax3 = ((400000 * 10/100) + (400000 * 5/100) + (tax_inc * 15/100))
    print("The Tax amount is ", tax3)

elif inc <= 2000000:
    tax_inc = (inc - 1600000)
    tax4 = (400000 * 15/100) + (400000 * 10/100) +(400000 * 5/100) + (tax_inc * 20/100)
    print("The Tax amount is ", tax4)

elif inc <= 2400000:
    tax_inc = (inc - 2000000)
    tax5 = (400000 * 20/100) + (400000 * 15/100) + (400000 * 10/100) +(400000 * 5/100) + (tax_inc * 25/100)
    print("The Tax amount is ", tax5)

else:
    tax_inc = (inc - 2400000) 
    tax6 = (400000 * 25/100) +(400000 * 20/100) + (400000 * 15/100) + (400000 * 10/100) +(400000 * 5/100) + (tax_inc * 30/100)
    print("The Tax amount is ", tax6)