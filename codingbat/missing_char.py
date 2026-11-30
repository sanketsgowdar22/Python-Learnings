def missing_char(str,n):
    str.replace(str[n],"")
    return (str[:n]+str[n+1:])
        
print(missing_char("Sanket",0))
print(missing_char("Sanket",3))
