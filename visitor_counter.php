<?php
// visitor_counter.php
session_start();

// Counter file
$counter_file = 'visitor_count.txt';

// Initialize counter
if (!file_exists($counter_file)) {
    file_put_contents($counter_file, '0');
}

// Read current count
$count = (int)file_get_contents($counter_file);

// Increment if new visitor (using session to prevent double counting)
if (!isset($_SESSION['visited'])) {
    $_SESSION['visited'] = true;
    $count++;
    file_put_contents($counter_file, $count);
}

// Valentine's messages array
$messages = [
    "Love is in the air! 💕",
    "Roses are red, violets are blue... 💐",
    "You make my heart flutter! 🦋",
    "Be my Valentine? ❤️",
    "Spread love everywhere you go! 🌹",
    "Happy Valentine's Day! 🎉"
];

$random_message = $messages[array_rand($messages)];

// Display visitor info
echo "<div class='visitor-counter'>";
echo "✨ Visitors so far: <strong>$count</strong> ✨";
echo "</div>";

echo "<div class='valentine-message'>";
echo "💌 $random_message";
echo "</div>";
?>