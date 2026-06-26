from model import *
from database import *
from sqlalchemy import select
session=sessionlocal()


user1=User(name='sk',pwd='sk')
bank1=Bank(balance=1000)
bank4=Bank(balance=3000)
bank6=Bank(balance=1000)
user1.bank.extend([bank1,bank4,bank6]) #for multiple values
#user1.bank=[bank1,bank4] when you want to reset the list and add new data
#user1.bank=bank1 if uselist is flase use this
session.add(user1)
session.commit()

user2=User(name='matta',pwd='123')
session.add(user2)
session.flush()#saved but can be reverted by roolback transaction is still open
bank2=Bank(uid=user2.id,balance=5000)
bank5=Bank(uid=user2.id)
session.add_all([bank2,bank5])
session.commit()#saves and end the transaction completely cant be reverted using roolback
#session.add_all([user2,bank2]) can be used to add multiple entries at same time.

user3=User(name='kot',pwd='111')
session.add(user3)
session.flush()
bank3=Bank(uid=user3.id)
user3.bank.append(bank3)
session.commit()


users=session.query(User,Bank).join(Bank).all()
for user in users:
    print(user)

user=session.query(User).filter(User.name=="sk").first()
print(user.bank)

users=session.scalars(select(User)).all()
print(users)

bank=session.scalars(select(Bank)).all()
print(bank)

user1=session.scalars(select(User)).first()
session.delete(user1)
session.commit()
bank=session.query(Bank).all()
print(bank)


student1=Student(name='matta')
student2=Student(name='kot')

course1=Course(title='Computer')
course2=Course(title='AI')

student1.courses.append(course1)
student1.courses.append(course2)

student2.courses.append(course2)

session.add_all([student1,student2])
session.commit()

enroll=session.execute(select(enrollment)).all()
print(enroll)

student3=Student(name='sk')
course3=session.query(Course).filter(Course.title=='IOT').first()
if course3 is None:
    course3=Course(title='IOT')
else:
    pass
student3.courses.append(course3)
session.add(student3)
session.commit()

students=session.scalars(select(Student)).all()
print(students)

courses=session.scalars(select(Course)).all()
print(courses)

enroll=session.execute(select(enrollment)).all()
print(enroll)

student1=session.scalars(select(Student).filter(Student.id==1)).first()
session.delete(student1)
session.commit()


students=session.scalars(select(Student)).all()
print(students)

courses=session.scalars(select(Course)).all()
print(courses)

enroll=session.execute(select(enrollment)).all()
print(enroll)