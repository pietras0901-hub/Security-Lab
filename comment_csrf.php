<?php
// start sesji musi być na samym początku, żeby token działał 
session_start();
include('db.php');

// 1. Generowanie tokena CSRF, jeśli jeszcze nie istnieje w sesji 
if (empty($_SESSION['token'])) {
    $_SESSION['token'] = bin2hex(random_bytes(32));
}

// 2. Obsługa wysyłania formularza
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // sprawdzam czy token przesłany w POST jest taki sam jak ten w sesji 
    if (!isset($_POST['token']) || !hash_equals($_SESSION['token'], $_POST['token'])) {
        // jeśli tokeny się różnią (np. atak z evil.html), blokujemy akcję 
        die("Wykryto atak CSRF - żądanie odrzucone.");
    }

    // jeśli token jest poprawny, zapisujemy komentarz do bazy
    $user = $_POST['username'];
    $msg = $_POST['message'];
    
    // używamy prostego zapytania zgodnie z instrukcją zadania 3 
    mysqli_query($conn, "INSERT INTO comments (username, message) VALUES ('$user', '$msg')");
    echo "<p style='color: green;'>Komentarz dodany bezpiecznie (token poprawny)!</p>";
}

// 3. Wyświetlanie komentarzy 
$result = mysqli_query($conn, "SELECT * FROM comments ORDER BY id DESC");
while ($row = mysqli_fetch_assoc($result)) {
    // zabezpieczenie XSS z poprzedniego zadania 
    $u = htmlspecialchars($row['username']);
    $m = htmlspecialchars($row['message']);
    echo "<p><b>$u</b>: $m</p>";
}
?>

<hr>
<h3>Dodaj komentarz</h3>
<form method="POST">
    <input name="username" placeholder="Twoje imię" required>
    <textarea name="message" placeholder="Twoja wiadomość..." required></textarea>
    
    <input type="hidden" name="token" value="<?php echo $_SESSION['token']; ?>">
    
    <button type="submit">Wyślij komentarz</button>
</form>