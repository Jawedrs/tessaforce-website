<?php
// TessaForce website form handler: contact, hire-developers and job-application
// forms all POST here. Sends via authenticated SMTP (Hostinger mailbox) so the
// message passes SPF/DKIM and lands in the inbox, not spam. Falls back to PHP's
// built-in mail() if the SMTP credentials file isn't present on the server.
header('Content-Type: application/json; charset=utf-8');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'error' => 'Method not allowed']);
    exit;
}

$ENQUIRY_TO = 'enquiry@tessaforce.com';
$HR_TO = 'hr@tessaforce.com';
$SITE_DOMAIN = 'tessaforce.com';
// SMTP always authenticates as whichever mailbox _mail-secrets.php names;
// only the "To:" header and envelope recipient change per form kind below.

function field($name, $max = 5000) {
    $v = isset($_POST[$name]) ? trim((string) $_POST[$name]) : '';
    $v = str_replace(["\r", "\n"], ' ', $v);
    return mb_substr($v, 0, $max);
}

// Honeypot: a hidden field real visitors never fill in.
if (field('company_site') !== '') {
    echo json_encode(['success' => true]);
    exit;
}

$kind  = field('form_kind', 60);
$name  = field('name', 200);
$email = field('email', 200);

// Job applications (careers.html and every job-*.html page) go to HR, not
// the sales inbox. Everything else -- contact, hire-developers, the
// WordPress fix/upgrade review form -- is a business enquiry.
$TO = ($kind === 'Job application') ? $HR_TO : $ENQUIRY_TO;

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

$subject = '[TessaForce site] ' . ($kind !== '' ? $kind : 'New enquiry') . ' from ' . $name;

// ---- build the attachment (if any) ----
$hasFile = isset($_FILES['cv']) && $_FILES['cv']['error'] === UPLOAD_ERR_OK;
$attachment = null; // ['filename' => .., 'base64' => ..]

if ($hasFile) {
    $file = $_FILES['cv'];
    $maxBytes = 8 * 1024 * 1024; // 8MB
    $ext = strtolower(pathinfo($file['name'], PATHINFO_EXTENSION));
    $okExt = in_array($ext, ['pdf', 'doc', 'docx'], true);

    if ($file['size'] > $maxBytes || !$okExt) {
        http_response_code(422);
        echo json_encode(['success' => false, 'error' => 'CV must be a PDF or Word file under 8MB.']);
        exit;
    }

    $attachment = [
        'filename' => preg_replace('/[^A-Za-z0-9._-]/', '_', $file['name']),
        'base64'   => chunk_split(base64_encode(file_get_contents($file['tmp_name']))),
    ];
}

// ---- build the raw RFC 5322 message ----
function buildMessage($to, $fromAddr, $replyName, $replyEmail, $subject, $body, $attachment) {
    $boundary = 'tf_' . md5((string) microtime());
    $date = date('r');
    $msgId = '<' . md5(uniqid('', true)) . '@tessaforce.com>';

    $headers = "Date: $date\r\n";
    $headers .= "Message-ID: $msgId\r\n";
    $headers .= "From: TessaForce Website <$fromAddr>\r\n";
    $headers .= "To: <$to>\r\n";
    $headers .= 'Reply-To: ' . str_replace(["\r", "\n"], '', "$replyName <$replyEmail>") . "\r\n";
    $headers .= "Subject: $subject\r\n";
    $headers .= "MIME-Version: 1.0\r\n";

    if ($attachment) {
        $headers .= "Content-Type: multipart/mixed; boundary=\"$boundary\"\r\n\r\n";
        $msg  = "--$boundary\r\n";
        $msg .= "Content-Type: text/plain; charset=UTF-8\r\n";
        $msg .= "Content-Transfer-Encoding: 7bit\r\n\r\n";
        $msg .= $body . "\r\n";
        $msg .= "--$boundary\r\n";
        $msg .= "Content-Type: application/octet-stream; name=\"{$attachment['filename']}\"\r\n";
        $msg .= "Content-Transfer-Encoding: base64\r\n";
        $msg .= "Content-Disposition: attachment; filename=\"{$attachment['filename']}\"\r\n\r\n";
        $msg .= $attachment['base64'] . "\r\n";
        $msg .= "--$boundary--\r\n";
    } else {
        $headers .= "Content-Type: text/plain; charset=UTF-8\r\n\r\n";
        $msg = $body . "\r\n";
    }
    return $headers . $msg;
}

$raw = buildMessage($TO, $TO, $name, $email, $subject, $body, $attachment);
$raw = preg_replace('/\r\n|\r|\n/', "\r\n", $raw); // normalize to CRLF throughout, as SMTP expects

// ---- try SMTP first (if credentials are present on the server) ----
function smtpRead($conn) {
    $data = '';
    while ($line = fgets($conn, 515)) {
        $data .= $line;
        if (isset($line[3]) && $line[3] === ' ') break; // last line of a (possibly multi-line) reply
    }
    return $data;
}
function smtpSend($conn, $cmd) {
    fwrite($conn, $cmd . "\r\n");
    return smtpRead($conn);
}

function sendViaSmtp($cfg, $to, $raw) {
    $errno = 0; $errstr = '';
    $conn = @stream_socket_client(
        "ssl://{$cfg['host']}:{$cfg['port']}", $errno, $errstr, 15,
        STREAM_CLIENT_CONNECT, stream_context_create(['ssl' => ['verify_peer' => true, 'verify_peer_name' => true]])
    );
    if (!$conn) return false;
    stream_set_timeout($conn, 15);

    $greet = smtpRead($conn);
    if (strpos($greet, '220') !== 0) { fclose($conn); return false; }

    if (strpos(smtpSend($conn, 'EHLO ' . $cfg['ehlo']), '250') === false) { fclose($conn); return false; }
    if (strpos(smtpSend($conn, 'AUTH LOGIN'), '334') === false) { fclose($conn); return false; }
    if (strpos(smtpSend($conn, base64_encode($cfg['user'])), '334') === false) { fclose($conn); return false; }
    if (strpos(smtpSend($conn, base64_encode($cfg['pass'])), '235') === false) { fclose($conn); return false; }
    if (strpos(smtpSend($conn, 'MAIL FROM:<' . $cfg['user'] . '>'), '250') === false) { fclose($conn); return false; }
    if (strpos(smtpSend($conn, 'RCPT TO:<' . $to . '>'), '25') === false) { fclose($conn); return false; }
    if (strpos(smtpSend($conn, 'DATA'), '354') === false) { fclose($conn); return false; }

    // Dot-stuff lines that start with a period, per RFC 5321.
    $stuffed = preg_replace('/\n\./', "\n..", "\n" . $raw);
    $stuffed = substr($stuffed, 1);
    $resp = smtpSend($conn, $stuffed . "\r\n.");
    $ok = strpos($resp, '250') === 0 || strpos($resp, "\r\n250") !== false;

    smtpSend($conn, 'QUIT');
    fclose($conn);
    return $ok;
}

$sent = false;
$cfgFile = __DIR__ . '/_mail-secrets.php';
if (is_readable($cfgFile)) {
    $cfg = include $cfgFile;
    if (is_array($cfg) && !empty($cfg['user']) && !empty($cfg['pass'])) {
        $cfg['ehlo'] = $SITE_DOMAIN;
        $sent = sendViaSmtp($cfg, $TO, $raw);
    }
}

if (!$sent) {
    // Fall back to local mail() so the form still works even if SMTP creds
    // are missing or the SMTP attempt failed, just with weaker deliverability.
    $parts = explode("\r\n\r\n", $raw, 2);
    $headerLines = explode("\r\n", $parts[0]);
    $fallbackHeaders = '';
    foreach ($headerLines as $hl) {
        if (stripos($hl, 'Subject:') === 0 || stripos($hl, 'To:') === 0) continue;
        $fallbackHeaders .= $hl . "\r\n";
    }
    $sent = @mail($TO, $subject, $parts[1] ?? $body, $fallbackHeaders);
}

// ---- confirmation email back to the submitter (job applications and ----
// ---- contact-form enquiries) ----
// Best-effort: the submitter's confirmation never affects whether we report
// success for the main submission above.
if ($sent && ($kind === 'Job application' || $kind === 'Contact enquiry')) {
    if ($kind === 'Job application') {
        $role = field('role', 200);
        $roleLine = $role !== '' ? " for $role" : '';
        $confirmBody = "Hi $name,\n\n"
            . "Thanks for applying$roleLine at TessaForce. We've received your application and CV, "
            . "and will review it and reach out if it looks like a match.\n\n"
            . "If you have any questions in the meantime, just reply to this email.\n\n"
            . "— TessaForce\n";
        $confirmSubject = 'We have received your application — TessaForce';
    } else {
        $confirmBody = "Hi $name,\n\n"
            . "Thanks for reaching out to TessaForce. We've received your message and will get back "
            . "to you shortly.\n\n"
            . "If you have any questions in the meantime, just reply to this email.\n\n"
            . "— TessaForce\n";
        $confirmSubject = 'We have received your message — TessaForce';
    }
    $confirmRaw = buildMessage($email, $TO, 'TessaForce', $TO, $confirmSubject, $confirmBody, null);
    $confirmRaw = preg_replace('/\r\n|\r|\n/', "\r\n", $confirmRaw);

    if (is_readable($cfgFile)) {
        $cfg = include $cfgFile;
        if (is_array($cfg) && !empty($cfg['user']) && !empty($cfg['pass'])) {
            $cfg['ehlo'] = $SITE_DOMAIN;
            @sendViaSmtp($cfg, $email, $confirmRaw);
        }
    } else {
        $parts = explode("\r\n\r\n", $confirmRaw, 2);
        $headerLines = explode("\r\n", $parts[0]);
        $fallbackHeaders = '';
        foreach ($headerLines as $hl) {
            if (stripos($hl, 'Subject:') === 0 || stripos($hl, 'To:') === 0) continue;
            $fallbackHeaders .= $hl . "\r\n";
        }
        @mail($email, $confirmSubject, $parts[1] ?? $confirmBody, $fallbackHeaders);
    }
}

if ($sent) {
    echo json_encode(['success' => true]);
} else {
    http_response_code(500);
    echo json_encode(['success' => false, 'error' => 'Could not send right now.']);
}
