ourses=[{'code':'cose2015','titel':'programing','cradit':5,'grade':'A'},
         {'code':'cose2025','titel':'ALGEBRA','cradit':5,'grade':'B'},
         {'code':'cose2016','titel':'LOGIC','cradit':5,'grade':'C'},
         {'code':'cose2031','titel':'STAT','cradit':5,'grade':'D'}
         ]
print(courses[0])
print(courses[0]['code'])
for c in courses:
    print(c['code'])
    print(c['cradit'])
    print(c['grade'])
    print(c['titel'])
tc=0
tgp=0.0
for c in courses:
    gp=0
    g=c['grade']
    cr=c['cradit']
    if g=='A':
        gp=cr*4
    elif g=='B':
        gp=cr*3
    elif g=='C':
        gp=cr*2
    tc=tc+cr
    tgp=tgp+gp

gpa=tgp/tc
print(f"Gpa={gpa}")

