
html_file = open("employee_management.html", "w")

html_file.write("""
<!DOCTYPE html>
<html>
<head>
<title>Employee Management System</title>

<style>
body {
    background-color: pink;
    font-family: Arial;
    text-align: center;
}

h1 {
    background-color: purple;
    color: white;
    padding: 15px;
}

.menu {
    width: 350px;
    margin: auto;
    background: white;
    padding: 20px;
    border-radius: 10px;
}

button {
    width: 280px;
    padding: 10px;
    margin: 5px;
    background: green;
    color: white;
    border: none;
    font-size: 16px;
    cursor: pointer;
}

button:hover {
    background: darkgreen;
}

input {
    width: 220px;
    padding: 8px;
    margin: 5px;
}

#demo {
    margin-top: 20px;
}
</style>

<script>

var employees = [];
                
var admins = {
    "pavi": "1234",
    "veera": "abcd",
    "sravani": "pass123"
};

function admin_Login() {
    document.getElementById("demo").innerHTML =
    "<h3>Admin Login</h3>" +
    "Username:<br><input type='text' id='username'><br><br>" +
    "Password:<br><input type='password' id='password'><br><br>" +
    "<button onclick='login()'>Login</button>";
}

function login() {
    var username = document.getElementById("username").value;
    var password = document.getElementById("password").value;

    if (admins[username] === password) {
        alert("Login Successful!");
    }
    else {
        alert("Invalid Username or Password!");
    }
}

function employeeRegister() {
    document.getElementById("demo").innerHTML =
    "<h3>Employee Registration</h3>" +
    "Employee ID:<br><input type='number' id='id'><br><br>" +
    "Employee Name:<br><input type='text' id='name'><br><br>" +
    "<button onclick='register()'>Register</button>";
}

function register() {

    var id = document.getElementById("id").value;
    var name = document.getElementById("name").value;

    employees.push({
        id: id,
        name: name,
        attendance: "0%",
        salary: 0,
        leaves: 0,
        performance: ""
    });

    alert("Employee Registered Successfully");
}

function attendanceForm() {
    document.getElementById("demo").innerHTML =
    "<h3>Attendance Management</h3>" +
    "Employee ID:<br><input type='number' id='aid'><br><br>" +
    "Present Days:<br><input type='number' id='present'><br><br>" +
    "Total Days:<br><input type='number' id='total'><br><br>" +
    "<button onclick='attendance()'>Calculate</button>";
}

function attendance() {

    var id = document.getElementById("aid").value;
    var present = Number(document.getElementById("present").value);
    var total = Number(document.getElementById("total").value);

    if(total == 0){
        alert("Total days cannot be zero");
        return;
    }

    var percent = (present / total) * 100;

    for(var i=0;i<employees.length;i++){
        if(employees[i].id == id){
            employees[i].attendance = percent.toFixed(2) + "%";
        }
    }

    alert("Attendance Calculated");
}

function salaryForm() {
    document.getElementById("demo").innerHTML =
    "<h3>Salary Calculation</h3>" +
    "Employee ID:<br><input type='number' id='sid'><br><br>" +
    "Salary:<br><input type='number' id='salary'><br><br>" +
    "<button onclick='salary()'>Update</button>";
}

function salary() {

    var id = document.getElementById("sid").value;
    var sal = document.getElementById("salary").value;

    for(var i=0;i<employees.length;i++){
        if(employees[i].id == id){
            employees[i].salary = sal;
        }
    }

    alert("Salary Updated");
}

function leaveForm() {
    document.getElementById("demo").innerHTML =
    "<h3>Leave Management</h3>" +
    "Employee ID:<br><input type='number' id='lid'><br><br>" +
    "Leaves Taken:<br><input type='number' id='leave'><br><br>" +
    "<button onclick='leaves()'>Submit</button>";
}

function leaves() {

    var id = document.getElementById("lid").value;
    var leave = document.getElementById("leave").value;

    for(var i=0;i<employees.length;i++){
        if(employees[i].id == id){
            employees[i].leaves = leave;
        }
    }

    alert("Leave Updated");
}

function performanceForm() {
    document.getElementById("demo").innerHTML =
    "<h3>Performance Tracking</h3>" +
    "Employee ID:<br><input type='number' id='pid'><br><br>" +
    "Performance:<br><input type='text' id='perf'><br><br>" +
    "<button onclick='performance()'>Update</button>";
}

function performance() {

    var id = document.getElementById("pid").value;
    var perf = document.getElementById("perf").value;

    for(var i=0;i<employees.length;i++){
        if(employees[i].id == id){
            employees[i].performance = perf;
        }
    }

    alert("Performance Updated");
}

function reportForm() {

    var output = "<h2>Employee Report</h2>";

    if(employees.length == 0){
        output += "No Employee Records";
    }
    else{

        output += "<table border='1' align='center' cellpadding='10'>";
        output += "<tr>";
        output += "<th>ID</th>";
        output += "<th>Name</th>";
        output += "<th>Attendance</th>";
        output += "<th>Salary</th>";
        output += "<th>Leaves</th>";
        output += "<th>Performance</th>";
        output += "</tr>";

        for(var i=0;i<employees.length;i++){

            output += "<tr>";
            output += "<td>" + employees[i].id + "</td>";
            output += "<td>" + employees[i].name + "</td>";
            output += "<td>" + employees[i].attendance + "</td>";
            output += "<td>" + employees[i].salary + "</td>";
            output += "<td>" + employees[i].leaves + "</td>";
            output += "<td>" + employees[i].performance + "</td>";
            output += "</tr>";
        }

        output += "</table>";
    }

    document.getElementById("demo").innerHTML = output;
}

function exitSystem() {
    document.getElementById("demo").innerHTML =
    "<h2>Thank You!</h2>";
}

</script>

</head>

<body>

<h1>Employee Management System</h1>

<div class="menu">

<button onclick="admin_Login()">
1. Admin Login
</button><br>

<button onclick="employeeRegister()">
2. Employee Registration
</button><br>

<button onclick="attendanceForm()">
3. Attendance Management
</button><br>

<button onclick="salaryForm()">
4. Salary Calculation
</button><br>

<button onclick="leaveForm()">
5. Leave Management
</button><br>

<button onclick="performanceForm()">
6. Performance Tracking
</button><br>

<button onclick="reportForm()">
7. Report Generation
</button><br>

<button onclick="exitSystem()">
8. Exit
</button>

</div>

<div id="demo"></div>

</body>
</html>
""")

html_file.close()

print("employee_management.html created successfully.")
