
emails = ["aysel@gmail.com", "MURAD@Mail.ru", "leyla-gmail.com", "elvin@div.edu.az", "nigar@GMAIL.com"]
def get_domain(email):
     if "@" not in email:
        return None 
     return email.lower().split("@")[1]
domains = set ()
invalid_email=[]
for email in emails:
    domain = get_domain(email)

    if domain is None:
        invalid_email.append(email)
    else:
        domains.add(domain)
print("Domains:", domains)
print("Invalid emails:", invalid_email)