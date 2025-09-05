import java.util.Scanner;

// Base Employee class
class Employee {
    String empName, empId, address, mailId;
    long mobileNo;

    public void getDetails() {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter Employee Name: ");
        empName = sc.nextLine();
        System.out.print("Enter Employee ID: ");
        empId = sc.nextLine();
        System.out.print("Enter Address: ");
        address = sc.nextLine();
        System.out.print("Enter Mail ID: ");
        mailId = sc.nextLine();
        System.out.print("Enter Mobile Number: ");
        mobileNo = sc.nextLong();
    }

    public void displayDetails() {
        System.out.println("\nEmployee Details:");
        System.out.println("Name: " + empName);
        System.out.println("ID: " + empId);
        System.out.println("Address: " + address);
        System.out.println("Mail ID: " + mailId);
        System.out.println("Mobile No: " + mobileNo);
    }
}

// Programmer class
class Programmer extends Employee {
    double basicPay;

    public void getBasicPay() {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter Basic Pay for Programmer: ");
        basicPay = sc.nextDouble();
    }

    public void calculateSalary() {
        double da = 0.97 * basicPay;
        double hra = 0.10 * basicPay;
        double pf = 0.12 * basicPay;
        double staffClubFund = 0.001 * basicPay;
        double grossSalary = basicPay + da + hra;
        double netSalary = grossSalary - (pf + staffClubFund);

        displayDetails();
        System.out.println("Basic Pay: " + basicPay);
        System.out.println("Gross Salary: " + grossSalary);
        System.out.println("Net Salary: " + netSalary);
    }
}

// AssistantProfessor class
class AssistantProfessor extends Employee {
    double basicPay;

    public void getBasicPay() {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter Basic Pay for Assistant Professor: ");
        basicPay = sc.nextDouble();
    }

    public void calculateSalary() {
        double da = 0.97 * basicPay;
        double hra = 0.10 * basicPay;
        double pf = 0.12 * basicPay;
        double staffClubFund = 0.001 * basicPay;
        double grossSalary = basicPay + da + hra;
        double netSalary = grossSalary - (pf + staffClubFund);

        displayDetails();
        System.out.println("Basic Pay: " + basicPay);
        System.out.println("Gross Salary: " + grossSalary);
        System.out.println("Net Salary: " + netSalary);
    }
}

// AssociateProfessor class
class AssociateProfessor extends Employee {
    double basicPay;

    public void getBasicPay() {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter Basic Pay for Associate Professor: ");
        basicPay = sc.nextDouble();
    }

    public void calculateSalary() {
        double da = 0.97 * basicPay;
        double hra = 0.10 * basicPay;
        double pf = 0.12 * basicPay;
        double staffClubFund = 0.001 * basicPay;
        double grossSalary = basicPay + da + hra;
        double netSalary = grossSalary - (pf + staffClubFund);

        displayDetails();
        System.out.println("Basic Pay: " + basicPay);
        System.out.println("Gross Salary: " + grossSalary);
        System.out.println("Net Salary: " + netSalary);
    }
}

// Professor class
class Professor extends Employee {
    double basicPay;

    public void getBasicPay() {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter Basic Pay for Professor: ");
        basicPay = sc.nextDouble();
    }

    public void calculateSalary() {
        double da = 0.97 * basicPay;
        double hra = 0.10 * basicPay;
        double pf = 0.12 * basicPay;
        double staffClubFund = 0.001 * basicPay;
        double grossSalary = basicPay + da + hra;
        double netSalary = grossSalary - (pf + staffClubFund);

        displayDetails();
        System.out.println("Basic Pay: " + basicPay);
        System.out.println("Gross Salary: " + grossSalary);
        System.out.println("Net Salary: " + netSalary);
    }
}

// Main class
public class EmployeeManagement {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Choose Employee Type:");
        System.out.println("1. Programmer");
        System.out.println("2. Assistant Professor");
        System.out.println("3. Associate Professor");
        System.out.println("4. Professor");

        int choice = sc.nextInt();

        switch (choice) {
            case 1:
                Programmer programmer = new Programmer();
                programmer.getDetails();
                programmer.getBasicPay();
                programmer.calculateSalary();
                break;
            case 2:
                AssistantProfessor assistantProfessor = new AssistantProfessor();
                assistantProfessor.getDetails();
                assistantProfessor.getBasicPay();
                assistantProfessor.calculateSalary();
                break;
            case 3:
                AssociateProfessor associateProfessor = new AssociateProfessor();
                associateProfessor.getDetails();
                associateProfessor.getBasicPay();
                associateProfessor.calculateSalary();
                break;
            case 4:
                Professor professor = new Professor();
                professor.getDetails();
                professor.getBasicPay();
                professor.calculateSalary();
                break;
            default:
                System.out.println("Invalid Choice!");
        }
    }
}
