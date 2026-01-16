<?php
$sname= "localhost";
$uname= "root";  
$password = "";
$db_name = "open_book";

$conn = mysqli_connect("localhost", "root", "", "open_book");

if (!$conn) {
    die("Connection failed: " . mysqli_connect_error()); 
}
?>
