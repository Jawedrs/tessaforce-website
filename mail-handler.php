<?php
// TessaForce website form handler: contact, hire-developers and job-application
// forms all POST here. No external services or dependencies — uses PHP's
// built-in mail() function. Lives at the site root (same place as index.html).
header('Content-Type: application/json; charset=utf-8');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'error' => 'Method not allowed']);
    exit;
}

$TO = 'enquiry@tessaforce.com';
$SITE_DOMAIN = 'tessaforce.com';

function field($name, $max = 5000) {
    $v = isset($_POST[$name]) ? trim((string) $_POST[$name]) : '';
    // Strip header-injection attempts (CR/LF).
    $v = str_replace(["\r", "\n"], ' ', $v);
    return mb_substr($v, 0, $max);
}

// Honeypot: a hidden field real visitors never fill in. If a bot fills it,
// pretend success and send nothing.
if (field('company_site') !== '') {
    echo json_encode(['success' => true]);
    exit;
}

$kind  = field('form_kind', 60);
$name  = field('name', 200);
$email = field('email', 200);

if ($name === '' || $email === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    http_response_code(422);
    echo json_encode(['success' => false, 'error' => 'Please provide a valid name and email address.']);
    exit;
}

$labels = [
    'company' => 'Company', 'phone' => 'Phone', 'role' => 'Role', 'model' => 'Engagement',
    'count' => 'Number of developers', 'start' => 'Start date', 'service' => 'What they need',
    'budget' => 'Estimated budget', 'message' => 'Message', 'profile_url' => 'LinkedIn / portfolio',
];
$skip = ['name', 'email', 'form_kind', 'company_site', 'cv'];

$lines = [];
foreach ($_POST as $key => $raw) {
    if (in_array($key, $skip, true)) continue;
    $val = field($key, 5000);
    if ($val === '') continue;
    $label = $labels[$key] ?? ucfirst(str_replace('_', ' ', $key));
    $lines[] = "$label: $val";
}

$body = 'New ' . ($kind !== '' ? $kind : 'website') . " submission from tessaforce.com\n\n"
      . "Name: $name\nEmail: $email\n" . implode("\n", $lines) . "\n";

$subject  = '[TessaForce site] ' . ($kind !== '' ? $kind : 'New enquiry') . ' from ' . $name;
$boundary = md5((string) microtime());

$headers  = "From: TessaForce Website <website@$SITE_DOMAIN>\r\n";
$headers .= 'Reply-To: ' . str_replace(["\r", "\n"], '', "$name <$email>") . "\r\n";
$headers .= "MIME-Version: 1.0\r\n";

$hasFile = isset($_FILES['cv']) && $_FILES['cv']['error'] === UPLOAD_ERR_OK;

if ($hasFile) {
    $file    = $_FILES['cv'];
    $maxBytes = 8 * 1024 * 1024; // 8MB
    $ext     = strtolower(pathinfo($file['name'], PATHINFO_EXTENSION));
    $okExt   = in_array($ext, ['pdf', 'doc', 'docx'], true);

    if ($file['size'] > $maxBytes || !$okExt) {
        http_response_code(422);
        echo json_encode(['success' => false, 'error' => 'CV must be a PDF or Word file under 8MB.']);
        exit;
    }

    $fileContent   = file_get_contents($file['tmp_name']);
    $fileEncoded   = chunk_split(base64_encode($fileContent));
    $safeFilename  = preg_replace('/[^A-Za-z0-9._-]/', '_', $file['name']);

    $headers .= "Content-Type: multipart/mixed; boundary=\"$boundary\"\r\n";

    $message  = "--$boundary\r\n";
    $message .= "Content-Type: text/plain; charset=UTF-8\r\n";
    $message .= "Content-Transfer-Encoding: 7bit\r\n\r\n";
    $message .= $body . "\r\n";
    $message .= "--$boundary\r\n";
    $message .= "Content-Type: application/octet-stream; name=\"$safeFilename\"\r\n";
    $message .= "Content-Transfer-Encoding: base64\r\n";
    $message .= "Content-Disposition: attachment; filename=\"$safeFilename\"\r\n\r\n";
    $message .= $fileEncoded . "\r\n";
    $message .= "--$boundary--";
} else {
    $headers .= "Content-Type: text/plain; charset=UTF-8\r\n";
    $message  = $body;
}

$sent = @mail($TO, $subject, $message, $headers);

if ($sent) {
    echo json_encode(['success' => true]);
} else {
    http_response_code(500);
    echo json_encode(['success' => false, 'error' => 'Could not send right now.']);
}
