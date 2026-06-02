<?php
include('db.php');

if (isset($_POST['login'])) {
    $user = $_POST['username'];
    $pass = $_POST['password'];

    //  Tworzymy szablon zapytania z pytajnikami zamiast zmiennych 
    $stmt = $conn->prepare("SELECT * FROM users WHERE username=? AND password=?");
    
    // Łączymy zmienne użytkownika z pytajnikami. "ss" oznacza dwa ciągi znaków (string)
    $stmt->bind_param("ss", $user, $pass);
    
    // Wysyłamy dane i wykonujemy zapytanie
    $stmt->execute();
    $result = $stmt->get_result();

    if ($result->num_rows > 0) {
        echo "<h2 style='color:green'>Zalogowano bezpiecznie!</h2>";
    } else {
        echo "<h2 style='color:red'>Błędny login lub hasło</h2>";
    }
    
    $stmt->close();
}
?>

<form method="POST">
    <input name="username" placeholder="login">
    <input name="password" placeholder="hasło" type="password">
    <button name="login">Zaloguj</button>
</form>