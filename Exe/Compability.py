''' 
write a program to accept birth day and birth month from user as separate input. decide zodiac sign as sun rashi from below table 
    input : day 22 month = 4
    Aries: April 14 – May 14
    Taurus: May 15 – June 14
    Gemini: June 15 – July 16
    Cancer: July 17 – August 16
    Leo: August 17 – September 16
    Virgo: September 17 – October 16
    Libra: October 17 – November 15
    Scorpio: November 16 – December 15
    Sagittarius: December 16 – January 13
    Capricorn: January 14 – February 12
    Aquarius: February 13 – March 13
    Pisces: March 14 – April 13
    '''

male_day = int(input("Enter Birth Date (Male) :"))
male_month = int(input("Enter Birth Month (Male) :"))
print()

#days of month in day
days_in_month = [31,29,31,30,31,30,31,30,31,30,31,30]

if male_month < 1  or male_month >12 or male_day < 1 or male_day > days_in_month[male_month-1]:
    print("Enter Valid Date & Month")
    exit()
else:
    #Aries: April 14 – May 14
    if (male_month == 4 and  male_day >= 14) or (male_month == 5 and male_day <= 14):
        male = 'Aries'

    #Taurus: May 15 – June 14
    elif (male_month == 5 and male_day >= 15) or (male_month == 6 and male_day <= 14):
         male = 'Taurus'

    #Gemini: June 15 – July 16
    elif (male_month == 6 and male_day >= 15) or (male_month == 7 and male_day <= 16):
        male = 'Gemini'
    #Cancer: July 17 – August 16
    elif (male_month == 7 and male_day >= 17) or (male_month == 8 and male_day <= 16):
        male = 'Cancer'

    #Leo: August 17 – September 16
    elif (male_month == 8 and male_day >= 17) or (male_month == 9 and male_day <= 16):
       male = 'Leo'

    #Virgo: September 17 – October 16
    elif(male_day == 9 and male_day >= 17) or (male_month == 10 and male_day <= 16):
       male = 'Virgo'

    #Libra: October 17 – November 15
    elif(male_month == 10 and male_day >= 17) or (male_month == 11 and male_day <= 15):
        male = 'Libra'

    #Scorpio: November 16 – December 15
    elif(male_month == 11 and male_day >= 16) or (male_month == 12 and male_day <= 15):
        male = 'Scorpio'

    #Sagittarius: December 16 – January 13
    elif(male_month == 12 and male_day >= 16) or (male_month == 1 and male_day <= 13):
        male = 'Sagittarius'

    #Capricorn: January 14 – February 12
    elif(male_month == 1 and male_day >= 14) or (male_month == 2 and male_day <= 12):
        male = 'Capricorn'

    #Aquarius: February 13 – March 13
    elif(male_month == 2 and male_day >= 13) or (male_month == 3 and male_day <= 13):
       male = 'Aquarius'

    #Pisces: March 14 – April 13
    else:
        male = 'Pisces'
        
print()
female_day = int(input("Enter Birth Date (Female) :"))
female_month = int(input("Enter Birth Month (Female) :"))
print()

days_in_month = [31,29,31,30,31,30,31,30,31,30,31,30]

if female_month < 1  or female_month >12 or female_day < 1 or female_day > days_in_month[female_month-1]:
    print("Enter Valid Date & Month")
    exit()
else:
    #Aries: April 14 – May 14
    if (female_month == 4 and  female_day >= 14) or (female_month == 5 and female_day <= 14):
        Female = 'Aries'

    #Taurus: May 15 – June 14
    elif (female_month == 5 and female_day >= 15) or (female_month == 6 and female_day <= 14):
         Female = 'Taurus'

    #Gemini: June 15 – July 16
    elif (female_month == 6 and female_day >= 15) or (female_month == 7 and female_day <= 16):
        Female = 'Gemini'

    #Cancer: July 17 – August 16
    elif (female_month == 7 and female_day >= 17) or (female_month == 8 and female_day <= 16):
        Female = 'Cancer'

    #Leo: August 17 – September 16
    elif (female_month == 8 and female_day >= 17) or (female_month == 9 and female_day <= 16):
       Female = 'Leo'

    #Virgo: September 17 – October 16
    elif(female_day == 9 and female_day >= 17) or (female_month == 10 and female_day <= 16):
       Female = 'Virgo'

    #Libra: October 17 – November 15
    elif(female_month == 10 and female_day >= 17) or (female_month == 11 and female_day <= 15):
        Female = 'Libra'

    #Scorpio: November 16 – December 15
    elif(female_month == 11 and female_day >= 16) or (female_month == 12 and female_day <= 15):
        Female = 'Scorpio'

    #Sagittarius: December 16 – January 13
    elif(female_month == 12 and female_day >= 16) or (female_month == 1 and female_day <= 13):
        Female = 'Sagittarius'

    #Capricorn: January 14 – February 12
    elif(female_month == 1 and female_day >= 14) or (female_month == 2 and female_day <= 12):
        Female = 'Capricorn'

    #Aquarius: February 13 – March 13
    elif(female_month == 2 and female_day >= 13) or (female_month == 3 and female_day <= 13):
       Female = 'Aquarius'

    #Pisces: March 14 – April 13
    else:
        Female = 'Pisces'


print("Male Sign : ",male)
print()
print("Female Sign :",Female)

if male == 'Aries':
    if Female =='Pisces' or Female == 'Virgo':
        print("Favorable Match")
    elif Female == 'Taurus' or Female == 'Capricorn' or Female == 'Cancer' or Female == 'Scorpio':
        print("Not Favorable ")
    else:
        print("Grate Match.")
elif male == 'Leo':
    if Female == 'Virgo' or Female == 'Capricorn':
        print("Not Favorable")  
    elif Female == 'Taurus' or Female == 'Aquarius' or Female == 'Cancer' or Female == 'Scorpio' or Female == 'Pisces':
        print("Favorable Match")
    else:
        print("Great Match.")
elif male == 'Sagittarius':
    if Female == 'Taurus' or Female == 'Virgo' or Female == 'Capricorn':
        print("Not Favorable")
    elif Female == 'Cancer' or Female == 'Scorpio' or Female == 'Pisces':
        print("Favorable Match")
    else:
        print("Great Match")
elif male == 'Taurus':
    if Female == 'Aries' or Female == 'Sagittarius' or Female == 'Gemini' or Female == 'Aquarius':
        print("Not Favorable")
    elif Female == 'Leo' or Female == 'Libra':
        print("Favorable Match")
    else:
        print("Great Match.")
elif male == 'Virgo':
    if Female == 'Leo' or Female == 'Aquarius' or Female == 'Pisces':
        print("Favorable Match")
    elif Female == 'Aries' or Female == 'Sagittarius' or Female == 'Gemini' or Female == 'Libra':
        print("Not Favorable")
    else:
        print("Great Match")
elif male == 'Capricorn':
    if Female == 'Leo' or Female == 'Libra':
        print("Favorable Match")
    elif Female == 'Aries' or Female == 'Sagittarius' or Female == 'Gemini' or Female == 'Aquarius':
        print("Not Favorable")
    else:
        print("Great Match.")
elif male == 'Gemini':
    if Female == 'Virgo' or Female == 'Capricorn':
        print("Favorarable Match")
    elif Female == 'Taurus' or Female == 'Cancer' or Female == 'Scorpio' or Female == 'Pisces':
        print("Not Favorable")
    else:
        print("Great Match.")
elif male == 'Libra':
    if Female == 'Aries' or Female == 'Taurus' or Female == 'Pisces':
        print("Favorable Match")
    elif Female == 'Virgo' or Female == 'Capricorn' or Female == 'Cancer' or Female == 'Scorpio':
        print("Not Favorable")
    else:
        print("Great Match.")
elif male == 'Aquarius':
    if Female == 'Scorpio' or Female == 'Pisces':
        print("Not Favorable")
    elif Female == 'Taurus' or Female == 'Virgo' or Female == 'Capricorn':
        print("Favorable Match")
    else:
        print("Grate Match.")
elif male == 'Cancer':
    if Female == 'Leo' or Female == 'Sagittarius':
        print("Favorable Match")
    elif Female == 'Aries' or Female == 'Gemini' or Female == 'Libra' or Female == 'Aquarius':
        print("Not Favorable")
    else:
        print("Great Match.")
elif male == 'Scorpio':
    if Female == 'Aries' or Female == 'Leo':
        print("Favorable Match")
    elif Female == 'Sagittarius' or Female == 'Gemini' or Female == 'Libra' or Female == 'Aquarius':
        print("Not Favorable")
    else:
        print("Great Match.")
elif male == 'Pisces':
    if Female == 'Aries' or Female == 'Leo' or Female == 'Sagittarius' or Female == 'Virgo':
        print("Favorable Match")
    elif Female == "Gemini" or Female == 'Libra' or Female == 'Aquarius':
        print("Not Favorable")
    else:
        print("Great Match.")