from sqlalchemy import Table,Column,ForeignKey,String,Integer,Float
from sqlalchemy.orm import mapped_column,Mapped,relationship
from database import Base,engine


class User(Base):
    __tablename__='user'
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    name:Mapped[str]=mapped_column(String)
    pwd:Mapped[str]=mapped_column(String)
    bank=relationship('Bank',back_populates='user',uselist=True,cascade='all, delete-orphan')
    #for one to one relationship set uselist=false(only when for one entry here is one entry on other table)

    def __init__(self,name,pwd):
        self.name=name
        self.pwd=pwd

    def __repr__(self):
        output=''
        if self.id is not None:
            output=output+f'ID : {self.id}\n'
        if self.name is not None:
            output=output+f'Name : {self.name}\n'
        if self.pwd is not None:
            output=output+f'password : {self.pwd}\n'
        return output
    
class Bank(Base):
    __tablename__='bank'
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    uid:Mapped[int]=mapped_column(Integer,ForeignKey('user.id'))
    balance:Mapped[float]=mapped_column(Float,default=0)
    user=relationship('User',back_populates='bank')

    def __init__(self,uid=None,balance=0):
        self.uid=uid
        self.balance=balance
    
    def __repr__(self):
        output=''
        if self.id is not None:
            output=output+f'ID : {self.id}\n'
        if self.uid is not None:
            output=output+f'UID : {self.uid}\n'
        if self.balance is not None:
            output=output+f'Balance : {self.balance}\n'
        return output


enrollment=Table('enrollment',Base.metadata,
                    Column('sid',ForeignKey('students.id'),primary_key=True),
                    Column('cid',ForeignKey('courses.id'),primary_key=True))
#the Table() is only used when you create a table that only connects two table 
#and you dont treat any row as object
#2 primary key make them a composite key that mean a same pair cant be put in the table


class Student(Base):
    __tablename__='students'
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    name:Mapped[str]=mapped_column(String)
    courses=relationship('Course',secondary='enrollment',back_populates='students')
    #in back_populates='students' students is used as in courses there is a relation named students
    
    def __repr__(self):
        output=''
        if self.id is not None:
            output=output+f'ID : {self.id}\n'
        if self.name is not None:
            output=output+f'Name : {self.name}\n'
        return output


class Course(Base):
    __tablename__='courses'
    id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    title:Mapped[str]=mapped_column(String)
    students=relationship('Student',secondary='enrollment',back_populates='courses')

    def __repr__(self):
        output=''
        if self.id is not None:
            output=output+f'ID : {self.id}\n'
        if self.title is not None:
            output=output+f'Title : {self.title}\n'
        return output


Base.metadata.create_all(engine)