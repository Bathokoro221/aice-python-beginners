# Floor division and modulo in action

total_eggs = 125
crates = 6
total_money = 25000
people = 7
number = 125

eggs_per_crate = total_eggs // crates
eggs_left_over = total_eggs % crates

print("Total eggs:", total_eggs)
print("Number of crates:", crates)
print("Complete eggs per crate (//):", eggs_per_crate)
print("Eggs left over (%):", eggs_left_over)

money_per_person = total_money // people
money_left_over = total_money % people

print("Total money:", total_money)
print("Number of people:", people)
print("Complete share per person (//):", money_per_person)
print("Money left over (%):", money_left_over)

print("Is", number, "even?", number % 2 == 0)
print("Remainder when divided by 2:", number % 2)
