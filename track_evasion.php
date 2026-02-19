<?php
// track_evasion.php
header('Content-Type: application/json');

// Get JSON input
$input = json_decode(file_get_contents('php://input'), true);

if ($input && isset($input['action'])) {
    $log_file = 'evasion_log.txt';
    $timestamp = date('Y-m-d H:i:s');
    $log_entry = "[$timestamp] Action: {$input['action']}\n";
    
    // Log the evasion
    file_put_contents($log_file, $log_entry, FILE_APPEND);
    
    echo json_encode(['success' => true, 'message' => 'Logged successfully']);
} else {
    echo json_encode(['success' => false, 'message' => 'Invalid data']);
}
?>