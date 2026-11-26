print("===================================")
print("CYBERGUARD v1.0")
print("PERSONAL SECURITY MONITORING SYSTEM")
print("===================================")

print()

print("Welcome, Security Analyst!")

print("Your mission is to monitor account")
print("information and identify potential threats.")

print()

print("Starting security assessment...")

print()
print("====================================")
print("ACCOUNT INFORMATION")
print("====================================")

username = input("Enter username: ")
email = input("Enter email address: ")
password = input("Enter password: ")
age = int(input("Enter your age: "))
ip_address = input("Enter IP address: ")
failed_attempts = int(input("Enter failed login attempts: "))

print()

account_status = input("Is this account Active or Inactive?")

if account_status == "Active":
    is_active = True
else:
    is_active = False

    print()

    print("Account status collected successfully!")
    print("Is account active:", is_active)

    print()
print("====================================")
print("SECURITY ANALYSIS")
print("====================================")

if is_active ==False:
    print("WARNING: Account access is currently disabled.")

else:
    if failed_attempts == 0:
        print("No failed login attempts detected.")

    elif failed_attempts < 5:
        print("LOW SECUITY ALERT!")
        print("Some failed login attempts detected.")

    else:
        print("CRITICAL WARNING!")
        print("Possible brute-force attack detected!")

        if is_active == True and failed_attempts < 5:
            print("No critical login threat detected.")

            print()
            print("============================")
            print("PASSWORD STRENGTH CHECKER")
            print("============================")

            password_legnth = len (password)

            if password_legnth < 8:
                password_strength = "Weak"

            elif password_legnth <= 11:
                password_strength = "Moderate"

            else: 
                password_strength = "Strong"

                print("Password assessment:", password_strength)

                print()

                print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")

if is_active == False:
    print("THREAT LEVEL: ACCOUNT INACTIVE")
    print("RECOMMENDATION:")
    print("Review the account status before restoring access.")

elif failed_attempts >= 5:
    print("THREAT LEVEL: HIGH")
    print("RECOMMENDATION:")
    print("Investigate the login activity and secure")
    print("the account immediately.")

else:
    print("THREAT LEVEL: LOW")
    print("RECOMMENDATION:")
    print("Continue monitoring the account.")

    print()
print("========================================")
print("       END OF SECURITY REPORT")
print("========================================")

        

