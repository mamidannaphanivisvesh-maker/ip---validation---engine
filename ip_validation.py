import ipaddress

a = input("enter:")
try:
    
     ip = ipaddress.ip_address(a)

     print(ip.version)

except ValueError:

     print("Error invalid ip address")     
