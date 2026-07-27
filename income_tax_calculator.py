# Simple Income Tax Calculator

inc = int(input("Enter the income amount: "))
tax_inc = 0         # tax_inc - to find the tax amount for the income.
tax = 0             # tax - the amount of tax to be paid. 
five_tax = (400000 * 5/100)
ten_tax = (400000 * 10/100) + (400000 * 5/100)
fifteen_tax = (400000 * 15/100) + (400000 * 10/100) +(400000 * 5/100)
twenty_tax = (400000 * 20/100) + (400000 * 15/100) + (400000 * 10/100) +(400000 * 5/100)
twfive_tax = (400000 * 25/100) +(400000 * 20/100) + (400000 * 15/100) + (400000 * 10/100) +(400000 * 5/100)

if inc <= 400000:
    tax = 0

elif inc <= 800000:
    tax_inc = (inc - 400000)
    tax = (tax_inc * 5/100)

elif inc <= 1200000:
    tax_inc = (inc - 800000)
    tax = (five_tax + (tax_inc * 10/100))

elif inc <= 1600000:
    tax_inc = (inc - 1200000)
    tax = (ten_tax + (tax_inc * 15/100))

elif inc <= 2000000:
    tax_inc = (inc - 1600000)
    tax = (fifteen_tax + (tax_inc * 20/100))

elif inc <= 2400000:
    tax_inc = (inc - 2000000)
    tax = (twenty_tax + (tax_inc * 25/100))

else:
    tax_inc = (inc - 2400000) 
    tax = (twfive_tax + (tax_inc * 30/100))

print("The Tax amount is ", tax)