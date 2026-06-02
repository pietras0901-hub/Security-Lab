<?php
session_start();
include('db.php');

// 1. Logowanie - ochrona SQL Injection (Zadanie 1)
if (isset($_POST['login'])) {
    $user = $_POST['username'];
    $pass = $_POST['password'];

    // Używamy prepared statements
    $stmt = $conn->prepare("SELECT * FROM users WHERE username=? AND password=?");
    $stmt->bind_param("ss", $user, $pass);
    $stmt->execute();
    $res = $stmt->get_result();

    if ($res->num_rows > 0) {
        $row = $res->fetch_assoc();
        $_SESSION['user'] = $row['username'];
        $_SESSION['role'] = $row['role']; // Pobieramy rolę z bazy
        $_SESSION['token'] = bin2hex(random_bytes(32)); // Token CSRF (Zadanie 3)
    } else {
        echo "<p style='color:red;'>Błąd logowania!</p>";
    }
}

// 2. Wylogowanie
if (isset($_GET['logout'])) {
    session_destroy();
    header("Location: admin_panel.php");
    exit;
}

// 3. Widok panelu
if (isset($_SESSION['user'])) {
    // Ochrona XSS przy wyświetlaniu (Zadanie 2)
    echo "<h2>Witaj, " . htmlspecialchars($_SESSION['user']) . "</h2>";
    echo "<p>Twoja rola to: <b>" . htmlspecialchars($_SESSION['role']) . "</b></p>";
    echo "<a href='?logout=1'>Wyloguj się</a><hr>";

    // KONTROLA DOSTĘPU: Sprawdzenie roli administratora
    if ($_SESSION['role'] === 'admin') {
        echo "<h3>PANEL ADMINISTRATORA - Zarządzanie użytkownikami</h3>";
        
        // Akcja usuwania (Zabezpieczona CSRF)
        if (isset($_POST['delete_user'])) {
            if (!isset($_POST['token']) || $_POST['token'] !== $_SESSION['token']) {
                die("Błąd: Próba ataku CSRF zablokowana!");
            }
            $u = $_POST['delete_user'];
            echo "<p style='color:orange;'>Symulacja: Usunięto użytkownika <b>".htmlspecialchars($u)."</b></p>";
        }

        echo "<form method='POST'>
                <input name='delete_user' placeholder='Login do usunięcia'>
                <input type='hidden' name='token' value='{$_SESSION['token']}'>
                <button>Usuń konto</button>
              </form>";
    } else {
        echo "<p style='color:red;'>Uwaga: Nie masz uprawnień do panelu administratora.</p>";
    }
} else {
    // Formularz logowania
    echo '<h2>Logowanie do panelu</h2>
          <form method="POST">
            <input name="username" placeholder="login">
            <input name="password" type="password" placeholder="hasło">
            <button name="login">Zaloguj</button>
          </form>';
}
?>