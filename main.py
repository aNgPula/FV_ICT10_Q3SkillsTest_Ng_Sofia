from pyscript import document, display

def SignUpInput(e): #When the button is clicked, the following block of code will trigger.
    UserInput = document.getElementById("UserInput").value #Gets the inputted info for the username of the user via the getElementById function
    PasswordInput = document.getElementById("PasswordInput").value #Gets the inputted info for the password of the user via the getElementById function
    RequiredUserCharacters = 7 #This will be used as the guidelines say that the minimum characters for the username is 7 which will be later used to validate the length of the username.
    RequiredPasswordCharacters = 10 #This will be used as the guidelines say that the minimum characters for the password is 10 which will be later used to validate the length of the password.

    if any(UserInput): #Using the any function, we check if the user inputted anything in the username section. If they have inputted anything in the username section, then the following chain of code will trigger.
        if any(PasswordInput): #Using the any function, we check if the user inputted anything in the password section. If they have inputted anything in the password section, then the following chain of code will trigger.
            if len(UserInput) >= RequiredPasswordCharacters: #Using the lens function, we check the amount of characters present in the username that the user inputted, if the inputted value is greater than or equal to the required number of characters for the username (which is 7), then the following chain of code will trigger.
                if len(PasswordInput) >= RequiredPasswordCharacters: #Using the lens function, we check the amount of characters present in the password that the user inputted, if the inputted value is greater than or equal to the required number of characters for the username (which is 10), then the following chain of code will trigger.
                    if not PasswordInput.isalpha() and not PasswordInput.isdigit():
                        display("Congratulations! Your account has been officially made.", target="InputMessage")
                        #This checks if the password is NOT just letters or numbers since it must contain both, so we use the 'not' logical operator to ensure this. As when the password has both letters and numbers, then both the 'isalpha' and 'isdigit' method will return false which will trigger this message that the user was able to successfully make the account.
                    elif PasswordInput.isalpha():
                        display("Your password needs to contain 1 number.", target="InputMessage")
                        #Using the 'isalpha' method, if it returns true then that means that the password only contains letters. The guidelines say that the password should contain at least 1 number as well in the code so if the method returns true then it means there is no digit in the password. So this message will be prompted to the user, indicating that there should be at least 1 number in their password.
                    elif PasswordInput.isdigit():
                        display("Your password needs to contain 1 letter.", target="InputMessage")
                        #Using the 'isdigit' method, if it returns true then that means that the password only contains digits. The guidelines say that the password should contain at least 1 letter as well in the code so if the method returns true then it means there is no letter in the password. So this message will be prompted to the user, indicating that there should be at least 1 letter in their password.

                else: 
                    Needed_PasswordCharacters = RequiredPasswordCharacters - len(PasswordInput)
                    display(f"Your Password needs at least {Needed_PasswordCharacters} more characters to be valid.", target="InputMessage")
                #Using the lens function, if the inputted password of the user is less than the required number of characters, then this code block will trigger.
                #It will first do subtraction to know how many characters are needed left for the password using the lens function.
                #Then it will indicate to the user how many characters are still needed to the password via the f-string to get the value from the Needed_PasswordCharacters.
            else: 
                Needed_UserCharacters = RequiredUserCharacters - len(UserInput) 
                display(f"Your username needs at least {Needed_UserCharacters} more characters to be valid.", target="InputMessage") 
                #Using the lens function, if the inputted username of the user is less than the required number of characters, then this code block will trigger.
                #It will first do subtraction to know how many characters are needed left for the username using the lens function.
                #Then it will indicate to the user how many characters are still needed to the username via the f-string to get the value from the Needed_UserCharacters.
        else:
            display("Please enter a password.", target="InputMessage") #Using the any function, if the user did not inputted anything in the password section, then the function will return false which will cause this condition will trigger, which will indicate the user that they need to input a password to proceed.
    else: 
        display("Please enter a username.", target="InputMessage") #Using the any function, if the user did not inputted anything in the username section, then the function will return false which will cause this condition will trigger, which will indicate the user that they need to input an username to proceed.