cat << 'EOF' > test.py
from pymavlink import mavutil
m = mavutil.mavlink_connection('/dev/ttyAMA0', baud=921600)
print('Waiting...')
m.wait_heartbeat()
print('Connected! System:', m.target_system)
EOF
