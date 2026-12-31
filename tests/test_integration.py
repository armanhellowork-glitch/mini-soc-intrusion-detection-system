from collector import process_failed_login

test_event = {
    "IpAddress": "192.168.1.150",
    "TargetUserName": "testuser"
}

process_failed_login(test_event)