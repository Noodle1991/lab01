ПДФ Lab3_фотожабы.pdf содержит Фотофиксацию выполнения лабораторной  



![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?logo=ubuntu&logoColor=white)
![Nmap](https://img.shields.io/badge/Nmap-214478)
![NSE](https://img.shields.io/badge/NSE-Scripting-green)
![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash)
![XML](https://img.shields.io/badge/Report-XML-orange)
![AppSec](https://img.shields.io/badge/Course-AppSec-D51A1A)


# Лабораторная работа 3 Nmap
## done by Noodle1991

-------------------------



история терминала:

```
 1782  cd ~/lab01/lab03
 1783  nmap localhost
 1784  nmap -sC localhost
 1785  nmap -p- localhost
 1786  sudo nmap -O localhost
 1787  nmap -p 80 localhost
 1788  nmap -p 443 localhost
 1789  nmap -p 8443 localhost
 1790  nmap -p "*" localhost
 1791  nmap -sV -p 22,8080 localhost
 1792  ip -4 addr
 1793  ip -4 route
 1794  IFACE=$(ip route show default | awk 'NR==1 {print $5}')
 1795  echo "$IFACE"
 1796  VM_IP=$(ip -4 -o addr show dev "$IFACE" scope global | awk 'NR==1 {print $4}')
 1797  echo "$VM_IP"
 1798  SUBNET=$(python3 -c "import ipaddress; print(ipaddress.ip_interface('$VM_IP').network)")
 1799  echo "$SUBNET"
 1800  nmap -sn "$SUBNET"
 1801  nmap --packet-trace scanme.nmap.org
 1802  nmap --iflist
 1803  cd ~/lab01/lab03
 1804  nano exmp_targets.txt
 1805  nmap -iL exmp_targets.txt
 1806  sudo nmap -A -iL exmp_targets.txt
 1807  sudo nmap -sA scanme.nmap.org
 1808  nmap -Pn scanme.nmap.org
 1809  cd ~/lab01/lab03
 1810  umask 077
 1811  nmap --script-help "vuln and safe and not external"
 1812  nmap --script "vuln and safe and not external" localhost -vv
 1813  sudo nmap --script "vuln and safe and not external" localhost -vv
 1814  sudo nmap -sV --script "vuln and safe and not external" -oN nmapres_new.txt localhost
 1815  sudo nmap -sV   --script "vuln and safe and not external"   --script-timeout 30s   --stats-every 10s   -oN nmapres_new.txt   127.0.0.1 -vv
 1816  grep "VULNERABLE" nmapres_new.txt
 1817  sudo grep "VULNERABLE" nmapres_new.txt
 1818  grep -Eo 'CVE-[0-9]{4}-[0-9]+' nmapres_new.txt | sort -u
 1819  sudo grep -Eo 'CVE-[0-9]{4}-[0-9]+' nmapres_new.txt | sort -u
 1820  cd ~/lab01/lab03
 1821  ls -l nmapres_new.txt
 1822  sudo chown noodle:noodle nmapres_new.txt
 1823  chmod 600 nmapres_new.txt
 1824  cat nmapres_new.txt
 1825  grep "VULNERABLE" nmapres_new.txt
 1826  grep -Eo 'CVE-[0-9]{4}-[0-9]+' nmapres_new.txt | sort -u
 1827  mkdir -p ~/project/reports
 1828  chmod 700 ~/project/reports
 1829  nmap -sV -p 22,80,443,8080   --script "vuln and safe and not external"   -oN ~/project/reports/nmapres_new.txt   -oX ~/project/reports/nmapres_new.xml   localhost
 1830  sudo nmap -sV -p 22,80,443,8080   --script "vuln and safe and not external"   --script-timeout 30s   --stats-every 10s   -oN ~/project/reports/nmapres_new.txt   -oX ~/project/reports/nmapres_new.xml   127.0.0.1
 1831  sudo chown noodle:noodle ~/project/reports/nmapres_new.*
 1832  chmod 600 ~/project/reports/nmapres_new.*
 1833  xsltproc -o ~/project/reports/nmapres_new.html   /usr/share/nmap/nmap.xsl   ~/project/reports/nmapres_new.xml
 1834  xdg-open ~/project/reports/nmapres_new.html
 1835  tree ~/project
 1836  tree -a ~/lab01/lab03
 1837  tree -h ~/project/reports
 1838  ip addr
 1839  ip -br addr
 1840  ip route
 1841  echo "$VM_IP"
 1842  echo "$SUBNET"
 1843  nmap -sn "$SUBNET"
 1844  sudo nmap -O -sV -p 22,23 localhost
 1845  cat /etc/os-release
 1846  uname -r
 1847  systemctl status ssh --no-pager
 1848  sudo ss -ltnp | grep -E ':22 |:23 '
 1849  cp nmapres_new.txt nmapres.txt
 1850  ls -lh nmapres*.txt
 1851  sha256sum nmapres.txt nmapres_new.txt
 1852  diff nmapres.txt nmapres_new.txt
 1853  cd ~/lab01/lab03
 1854  setfacl -b nmapres.txt nmapres_new.txt
 1855  chmod 600 nmapres.txt nmapres_new.txt
 1856  ls -la nmapres*.txt
 1857  sudo -u smallman cat "$PWD/nmapres.txt"
 1858  setfacl -m g:readgroup:r nmapres.txt
 1859  getfacl nmapres.txt
 1860  namei -l "$PWD/nmapres.txt"
 1861  setfacl -m g:readgroup:x /home/noodle
 1862  setfacl -m g:readgroup:x /home/noodle/lab01
 1863  setfacl -m g:readgroup:x /home/noodle/lab01/lab03
 1864  getfacl /home/noodle
 1865  getfacl /home/noodle/lab01
 1866  getfacl /home/noodle/lab01/lab03
 1867  id smallman
 1868  sudo -u smallman cat "$PWD/nmapres.txt"
 1869  sudo -u smallman test -w "$PWD/nmapres.txt" || echo "Write denied"
 1870  ls -la nmapres*.txt
 1871  getfacl nmapres.txt
 1872  cd ~/lab01
 1873  nano .gitignore
 1874  git rm --cached --ignore-unmatch --   nmapres.txt   nmapres_new.txt   lab03/nmapres.txt   lab03/nmapres_new.txt
 1875  git check-ignore -v lab03/nmapres.txt
 1876  git check-ignore -v lab03/nmapres_new.txt
 1877  git status --ignored --short lab03/
 1878  git add .gitignore
 1879  git diff --cached --stat
 1880  git commit -S -m "chore: ignore nmap scan results"
 1881  git push origin master
 1882  git ls-files | grep nmapres
 1883  cd ~/lab01/lab03
 1884  nano README.md
 1885  history
```
