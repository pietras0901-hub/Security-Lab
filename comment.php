<?php
// comment.php - system komentarzy z poprawkami
include('db.php');

// 1. Poprawa zapisu (Prepared Statements z Zadania 1)
if (isset($_POST['message'])) {
    $user_input = $_POST['username'];
    $msg_input = $_POST['message'];

    $stmt = $conn->prepare("INSERT INTO comments (username, message) VALUES (?, ?)");
    $stmt->bind_param("ss", $user_input, $msg_input);
    $stmt->execute();
    $stmt->close();
}

// 2. Pobieranie i bezpieczne wyświetlanie (Zadanie 2)
$result = mysqli_query($conn, "SELECT * FROM comments");
while ($row = mysqli_fetch_assoc($result)) {
    // zabezpieczenie XSS 
    $user = htmlspecialchars($row['username']);
    $msg = htmlspecialchars($row['message']);
    echo "<p><b>$user</b>: $msg</p>";
}
?>

<hr>
<form method="POST">
    <input name="username" placeholder="Imię" required>
    <textarea name="message" placeholder="Komentarz..." required></textarea>
    <button>Wyślij</button>
</form>