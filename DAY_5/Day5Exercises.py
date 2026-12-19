# 1. Declare an empty list
empty=[]

# 2. More than 5 items in a list
streaming=["Netflix", "Hulu", "HBO", "Paramount", "Peacock", "Dropout", "Crunchyroll"]

# 3. Find length of the list
print(len(streaming))

# 4. Get first, middle, and last item in list
first_item=streaming[0]
middle_item=streaming[3]
last_index=len(streaming)-1
last_item=streaming[last_index]
print(first_item, middle_item, last_item)

# 5. Declare a list with name, age, height, marital status, and address
mixed_data_types=['Josh', 26, "6'0", True, {'country:':'USA', 'city':'DC', }]
print(mixed_data_types)

# 6. Declare a list of it companies
it_companies=["facebook", "google", "microsoft", "apple", "IBM", "oracle", "amazon"]

# 7. Print the list
print(it_companies)

# 8. Print the number of companies
print(len(it_companies))

# 9. Print first, middle, and last company
first=it_companies[0]
middle_index=len(it_companies)//2
middle=it_companies[middle_index]
last_index=len(it_companies)-1
last=it_companies[last_index]
print(first, middle, last)

# 10. Modify one of the companies, reprint
it_companies[0]='meta'
print(it_companies)

# 11. Add a company to the list
it_companies.append('anthropic')
print(it_companies)

# 12. Insert a company into the middle of the list
it_companies.insert(middle_index, "openAI")
print(it_companies) # I did all the work for this one back on 9. Go me

# 13. Change one of the company names to uppercase (not IBM)
it_companies[3]=it_companies[3].upper()
print(it_companies)

# 14. Join the current string with a string "#;"
string2=["#;"]
print(it_companies+string2)

# 15. Check if a company exists in the list
exists="IBM" in it_companies
print(exists)

# 16. Sort using .sort()
it_companies.sort()
print(it_companies)

# 17. Put the list in descending order
it_companies.reverse()
print(it_companies)

# 18. Slice out the first 3 companies
the_rest=it_companies[3:]
print(the_rest)

# 19. Slice the last 3
the_first=it_companies[:-3]
print(the_first)

# 20. Slice the middle
middle_index=len(it_companies)//2
first_companies=it_companies[0:middle_index]
last_companies=it_companies[middle_index+1:]
print(first_companies+last_companies)

# 21. Remove the first from the list
del it_companies[0]
print(it_companies)

# 22. Remove the middle company
it_companies=["facebook", "google", "microsoft", "apple", "IBM", "oracle", "amazon", "anthropic", "openAI"]
del it_companies[middle_index]
print(it_companies)

# 23. Remove the last from the list
it_companies=["facebook", "google", "microsoft", "apple", "IBM", "oracle", "amazon", "anthropic", "openAI"]
del it_companies[-1]
print(it_companies)

# 24. Remove all from the list
it_companies.clear()
print(it_companies)

# 25. Destroy the list
del it_companies
# printing the deleted list would cause syntax errors in the exercise

# 26. Join two lists together
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
fullstack1=front_end+back_end

# 27. Change to full_stack, make edits
full_stack=fullstack1.copy()
full_stack.insert(5,"Python")
full_stack.insert(6,"SQL")
print(full_stack)

# 28. LEVEL 2 
# 1.1. Sort list
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print(ages)
# 1.2. Add min and max again
ages.insert(0, 19)
ages.append(26)
ages.sort()
print(ages)
# 1.3. Find median age
ages.sort()
middle_index=len(ages)//2
median=ages[middle_index]
print(median)
# 1.4. Find average age
ages.sort()
total=(sum(ages))
average=total/len(ages)
print(average)
# 1.5. Find Range of ages
ages.sort()
first=ages[0]
last=ages[last_index]
age_range=last-first
print(age_range)
# 1.6. Compare the value of min-average and max-average
print(abs(first-average))
print(abs(last-average))
(abs(first-average))
print(abs(first-average)==abs(last-average))

# 2. Use the countries list. Find the middle country
countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
]
middle_index=(len(countries))//2
print(countries[middle_index])

# 3. Divide the countries list into two equal list
print(middle_index)
print(countries[0:98])
print(countries[98:])

# 4. Find China, Russia, USA, Finland, Sweden, Norway, Denmark
# Unpack the first three and the rest as scandic countries'
countries1=["China", "Russia", "USA", "Finland", "Sweden", "Norway","Denmark"]
first_three=countries1[0:3]
scandic=countries1[3:]
print("First Three: ", first_three)
print("Scandic Countries: ", scandic)