CREATE DATABASE EmployeeDB;

USE EmployeeDB;

CREATE TABLE Departments
(
    DepartmentID INT PRIMARY KEY AUTO_INCREMENT,
    DepartmentName VARCHAR(50) NOT NULL UNIQUE,
    Location VARCHAR(50)
);

CREATE TABLE Employees
(
    EmployeeID INT PRIMARY KEY AUTO_INCREMENT,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Email VARCHAR(100) UNIQUE,
    Salary DECIMAL(10,2) CHECK (Salary > 0),
    HireDate DATE DEFAULT (CURRENT_DATE),
    Gender CHAR(1) CHECK (Gender IN ('M','F')),
    DepartmentID INT,

    CONSTRAINT FK_Department
    FOREIGN KEY (DepartmentID)
    REFERENCES Departments(DepartmentID)
);


CREATE TABLE Projects
(
    ProjectID INT PRIMARY KEY AUTO_INCREMENT,
    ProjectName VARCHAR(100) NOT NULL,
    Budget DECIMAL(12,2)
);

##Many-to-Many Relationship
CREATE TABLE Employee_Project
(
    EmployeeID INT,
    ProjectID INT,

    PRIMARY KEY(EmployeeID, ProjectID),

    FOREIGN KEY(EmployeeID)
    REFERENCES Employees(EmployeeID),

    FOREIGN KEY(ProjectID)
    REFERENCES Projects(ProjectID)
);

## insert data

INSERT INTO Departments
(DepartmentName, Location)
VALUES
('IT','Mumbai'),
('HR','Delhi'),
('Finance','Pune'),
('Sales','Bangalore'),
('Marketing','Chennai');


INSERT INTO Employees
(FirstName, LastName, Email, Salary, Gender, DepartmentID)
VALUES
('Rahul','Sharma','rahul@gmail.com',70000,'M',1),
('Priya','Patel','priya@gmail.com',65000,'F',1),
('Amit','Verma','amit@gmail.com',50000,'M',2),
('Neha','Gupta','neha@gmail.com',80000,'F',3),
('Rohit','Singh','rohit@gmail.com',60000,'M',1),
('Pooja','Shah','pooja@gmail.com',55000,'F',4),
('Karan','Joshi','karan@gmail.com',72000,'M',3),
('Sneha','Mehta','sneha@gmail.com',62000,'F',5),
('Vikram','Nair','vikram@gmail.com',90000,'M',1),
('Anita','Kulkarni','anita@gmail.com',58000,'F',2);


INSERT INTO Projects
(ProjectName, Budget)
VALUES
('ERP System',1000000),
('Mobile App',500000),
('Banking Portal',1200000),
('CRM System',800000),
('AI Platform',1500000);


#Employee Project Mapping

INSERT INTO Employee_Project
VALUES
(1,1),
(1,2),
(2,2),
(3,3),
(4,1),
(5,4),
(6,5),
(7,3),
(8,2),
(9,5),
(10,4);