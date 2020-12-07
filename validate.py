from validate_email import validate_email

def passcheck(passwd, parent_variable):
    if passwd == '':
        parent_variable.set('Enter Password (Required)')
        return False
    if len(passwd) < 10:
        parent_variable.set('Password is too short (atleast 10 charas)')
        return False
    if not any(i.isdigit() for i in passwd) or not any(i.isalpha() for i in passwd):
        parent_variable.set('Password must be alphanumeric')
        return False
    parent_variable.set('Password')
    return True

# def emailcheck(email, parent_variable):
    # if validate_email(email):
    #     print(validate_email(email, verify = True))
    #     if validate_email(email, verify = True):
    #         parent_variable.set('Email')
    #         return True
    #     else:
    #         parent_variable.set('Email does not exist')
    #         return False
    #     return True
    # parent_variable.set('Email must be in proper form')
    # return False
    # return True


def emailcheck(email, parent_variable):
    if validate_email(email):
        return True
    parent_variable.set('Email must be in proper form')
    return False

    

def webcheck(web, parent_variable):
    if web == '':
        parent_variable.set('Enter website (Required)')
        return False
    parent_variable.set('Website')
    return True




