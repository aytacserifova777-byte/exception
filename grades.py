scores = {"Aysel": "95", "Murad": "72", "Leyla": "səksən", "Elvin": "48", "Nigar": "63"}
def get_grade(score):
    try:
        score = int(score)
    except ValueError:
        return "Yanlış bal"
    
    if score >= 91:
         return"A"
    elif score >= 81:
         return"B"
    elif score >= 71:
         return"C"
    else:
         return"F"
grades={}
for name, score in scores.items():
       grades[name] = get_grade(score)
print("qiymetler :", grades)
      
name = input("Tələbənin adını daxil edin: ")
if name in grades:
      print(name, grades[name])
else:
     print("Tələbə tapılmadı")

           
  
