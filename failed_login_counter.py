failed_logins={}
with open('login.txt') as f:
    for line in f:
        parts=line.split()

        if(len(parts)>=5 and parts[2]=="FAIL"):
            ip=parts[4].split("=")[1]
            if ip in failed_logins:
                failed_logins[ip]+=1
            else:
                failed_logins[ip]=1
sorted_ips=sorted(
    failed_logins.items(),
    key=lambda item: item[1],
    reverse=True
)
for ip,count in sorted_ips:
    if count>=5:
        print(ip,":",count," failed logins")
