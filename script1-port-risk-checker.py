risky_ports = [21, 22, 23, 25, 69, 110, 135, 137, 138, 139, 143, 161, 389, 445, 1433, 1521, 3306, 3389]

ports_inputs= [8080, 636, 21,23,110,3306]

count=0
def check_port_risk(ports):
    global count
    for port in ports:
        if port in risky_ports:
            count+=1
    if count > 0:
        return "High Risk"
    else:
        return "Low Risk"

print(check_port_risk(ports_inputs))  # Output: High Risk
print(count)