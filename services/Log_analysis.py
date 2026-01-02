def analyze_log(file_bytes:bytes):
    MAX_SIZE = 2 *1024 * 1024

    if len(file_bytes) > MAX_SIZE:
        raise ValueError('File size exceeds 2MB')
    
    lines = file_bytes.decode('utf-8').splitlines()

    log_count={
        "INFO":0,
        "WARNING":0,
        "ERROR":0
    }

    for line in lines:
        line = line.upper()
        if 'INFO' in line:
            log_count['INFO'] += 1
        elif 'WARNING' in line:
            log_count['WARNING'] += 1
        elif 'ERROR' in line:
            log_count['ERROR'] += 1
    
    log_count['total_lines'] = len(lines)
    return log_count
