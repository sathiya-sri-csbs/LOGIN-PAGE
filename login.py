class UserExistingError(Exception):
    pass

class UserPasswordSterngthError(Exception):
    pass

class User:
    user_name = set()
    
    def __init__(self,username,password,email,number):
       self.u_username =username
       self.u_password = password
       self.u_email = email
       self.u_number = number
       self.addUser()
       self.passwordValidate()
       print("Account created...")
       
    def addUser(self):
        if self.u_username in User.user_name:
            raise UserExistingError("User already exsist...try with different username")
        else:
            User.user_name(self.u_username)
            
    
    def passwordValidate(self):
        uc=lc=num=sc=0
        for i in self.u_password:
            if i.isupper():
                uc = uc + 1
            elif i.islower():
                lc = lc + 1
            elif i.digit():
                num = num + 1
            else:
                sc = sc + 1
           
        if len(self.u_password)<8 or uc == 0 or lc == 0 or num == 0 or sc == 0:
            raise UserPasswordSterngthError("Your password not strong")
        
          
def main():
    try:           
        username = input("Enter your username: ")
        password = input("Enter your password: ")
        email = input("Enter your email: ")
        number = input("Enter your mobile number:")
        
        u = User(username,password,email,number)
    except UserPasswordSterngthError as e:
        print(e)
    except UserExistingError as e:
        print(e)
    except Exception as e:
        print("Something wrong....")
        
        
main()
