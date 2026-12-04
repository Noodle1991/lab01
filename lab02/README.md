ПДФ Lab2_фотожабы.pdf содержит Фотофиксацию выполнения лабораторной  


![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?logo=ubuntu&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)
![AppSec](https://img.shields.io/badge/Course-AppSec-D51A1A)



# Лабораторная работа 2 Linux

## done by Noodle1991

---------------------------------


История терминала:


```
 1535  sudo systemctl enable --now wazuh-indexer
 1536  sudo journalctl -u wazuh-indexer -n 30 --no-pager
 1537  whoami
 1538  pwd
 1539  hostnamectl
 1540  sudo apt update
 1541  sudo apt install -y   git gh gnupg nano tree plocate acl   file procps psmisc python3 python3-pip   python3-venv openssh-client
 1542  gh auth login --hostname github.com --git-protocol https --web
 1543  gh auth status
 1544  who | wc -l
 1545  id
 1546  whoami
 1547  hostnamectl
 1548  tree ~
 1549  ls -a ~
 1550  ls -l ~
 1551  tree -L 2 ~
 1552  lsblk
 1553  lsblk -f
 1554  df -T
 1555  df -T /
 1556  cd ~
 1557  ls -l
 1558  cd sast7/
 1559  ls -l
 1560  cd krew/
 1561  ls -l
 1562  cd ../..
 1563  locate go.mod
 1564  locate READEME.md
 1565  locate README.md
 1566  GITHUB_USER=$(gh api user --jq '.login')
 1567  cd ~
 1568  gh repo clone "$GITHUB_USER/lab01"
 1569  cd ~/lab01
 1570  git switch master
 1571  git pull origin master
 1572  ls -l
 1573  gh repo clone "$GITHUB_USER/lab01"
 1574  cd ~/lab01
 1575  git pull origin master
 1576  which vi
 1577  locate hello.py
 1578  sudo updatedb
 1579  locate hello
 1580  touch screen
 1581  find ~ -name screen
 1582  locate screen
 1583  cd ..
 1584  locate screen
 1585  sudo updatedb
 1586  locate screen
 1587  find ~ -name screen
 1588  cd ~/lab01/lab02
 1589  cd lab01/
 1590  mkdir lab02
 1591  cd lab02/
 1592  python3 -m venv .venv
 1593  source .venv/bin/activate
 1594  pip install pygame
 1595  pip freeze > requirements.txt
 1596  nano .gitignore
 1597  nano exmpl_hello.py
 1598  python exmpl_hello.py
 1599  nano pygamesteel.py
 1600  python pygamesteel.py
 1601  jobs
 1602  kill %1
 1603  jobs
 1604  pgrep -af '[p]ython.*pygamesteel.py'
 1605  kill 7170
 1606  jobs
 1607  kill -9 7170
 1608  jobs
 1609  cp pygamesteel.py pygamesteel_fixed.py
 1610  nano pygamesteel_fixed.py
 1611  python pygamesteel_fixed.py
 1612  jobs
 1613  diff -u pygamesteel.py pygamesteel_fixed.py
 1614  cd ~/lab01
 1615  git branch --show-current
 1616  git status
 1617  git add lab02/
 1618  git diff --cached --stat
 1619  git commit -S -m "Lab02: fix pygame application"
 1620  git push origin master
 1621  git status
 1622  export GPG_TTY=$(tty)
 1623  gpg --full-generate-key
 1624  gpg --list-secret-keys --keyid-format=long
 1625  GPG_KEY=$(gpg --list-secret-keys --with-colons | awk -F: '$1=="fpr"{print $10; exit}')
 1626  echo "$GPG_KEY"
 1627  git config --global user.signingkey "$GPG_KEY"
 1628  git config --global gpg.format openpgp
 1629  git config --global gpg.program "$(which gpg)"
 1630  git config --global commit.gpgsign true
 1631  gpg --armor --export "$GPG_KEY"
 1632  cd ~/lab01
 1633  git commit -S -m "Lab02: fix pygame application"
 1634  git push origin master
 1635  git log --show-signature -1
 1636  git status
 1637  cd ~
 1638  groups
 1639  getent passwd smallman
 1640  sudo useradd -m smallman
 1641  sudo userdel -rf smallman
 1642  sudo useradd -m smallman
 1643  sudo passwd smallman
 1644  sudo usermod -c 'Hach Hachov Hacherovich,239,45-67,499-239-45-33' smallman
 1645  getent passwd smallman
 1646  id smallman
 1647  getent group readgroup
 1648  getent group 1500
 1649  sudo groupadd -g 1500 readgroup
 1650  sudo usermod -aG readgroup smallman
 1651  id smallman
 1652  chmod 666 screen
 1653  cd lab01/lab02/
 1654  chmod 666 screen
 1655  ls -l
 1656  cd ..
 1657  chmod 666 screen
 1658  ls -l screen
 1659  cd "/var/tmp/lab02-$USER"
 1660  cd ..
 1661  echo "Hello appsec world" > screen
 1662  ls -l screen
 1663  sudo chgrp readgroup screen
 1664  chmod 640 screen
 1665  ls -l screen
 1666  getfacl screen
 1667  sudo -u smallman cat screen
 1668  sudo -u smallman sh -c 'echo "test" >> screen'
 1669  sudo -u smallman id
 1670  sudo -u smallman test -r screen && echo "Read allowed"
 1671  sudo -u smallman test -w screen || echo "Write denied"
 1672  touch nmapres.txt
 1673  chmod 600 nmapres.txt
 1674  setfacl -m u:smallman:rw nmapres.txt
 1675  setfacl -m g:readgroup:r nmapres.txt
 1676  getfacl nmapres.txt
 1677  ls -l nmapres.txt
 1678  sudo -u smallman sh -c 'echo "ACL test" >> nmapres.txt'
 1679  sudo -u smallman cat nmapres.txt
 1680  truncate -s 0 nmapres.txt
 1681  cp nmapres.txt ~/lab01/
 1682  cd ~/lab01
 1683  ls -l nmapres.txt
 1684  git add nmapres.txt
 1685  git commit -S -m "Lab02: add nmapres.txt"
 1686  git push origin master
 1687  getent group
 1688  getent group | wc -l
 1689  groups
 1690  groups smallman
 1691  ls -la /
 1692  cd ~/lab01
 1693  find . -type f -exec ls -ld {} \;
 1694  find . -type d -exec ls -ld {} \;
 1695  find .   \( -name .git -o -name .venv \) -prune   -o -exec ls -ld {} \;
 1696  find . ! -user "$(whoami)" -ls
 1697  cd "/var/tmp/lab02-$USER"
 1698  nano test_privesc.sh
 1699  chmod +x test_privesc.sh
 1700  sudo chown root:root test_privesc.sh
 1701  sudo chmod u+s test_privesc.sh
 1702  ls -l test_privesc.sh
 1703  sudo -u smallman ./test_privesc.sh
 1704  cp /usr/bin/id ./id_suid
 1705  sudo chown root:root ./id_suid
 1706  sudo chmod u+s ./id_suid
 1707  ls -l id_suid
 1708  sudo -u smallman ./id_suid
 1709  rm ./id_suid
 1710  sudo chmod u-s test_privesc.sh
 1711  cd "/var/tmp/lab02-$USER"
 1712  mkdir shared
 1713  sudo chown root:readgroup shared
 1714  sudo chmod 1770 shared
 1715  ls -ld shared
 1716  sudo usermod -aG readgroup "$USER"
 1717  groups
 1718  id
 1719  cd "/var/tmp/lab02-$USER/shared"
 1720  touch myfile.txt
 1721  cd "/var/tmp/lab02-$USER/shared"
 1722  touch myfile.txt
 1723  sudo -u smallman touch smallmanfile.txt
 1724  ls -l
 1725  rm -f smallmanfile.txt
 1726  sudo -u smallman rm -f myfile.txt
 1727  rm myfile.txt
 1728  sudo -u smallman rm smallmanfile.txt
 1729  ls -la
 1730  sudo chmod 770 .
 1731  touch myfile.txt
 1732  sudo -u smallman touch smallmanfile.txt
 1733  rm smallmanfile.txt
 1734  sudo -u smallman rm myfile.txt
 1735  ls -la
 1736  sudo chmod 1770 .
 1737  ls -ld .
 1738  cd ~/lab01
 1739  chmod 775 .
 1740  rm -f myfile.txt
 1741  ls -ld .
 1742  sudo usermod -aG readgroup noodle
 1743  sudo usermod -aG readgroup smallman
 1744  sudo find / -type f -perm -4000 2>/dev/null
 1745  sudo find / -type f -perm -4000 -exec ls -l {} \; 2>/dev/null
 1746  ls -l /usr/bin/passwd
 1747  ls -l /usr/bin/su
 1748  ls -l /usr/bin/sudo
 1749  ls -l /usr/bin/passwd
 1750  ls -l /usr/bin/su
 1751  ls -l /usr/bin/sudo
 1752  ps
 1753  ps -a
 1754  ps x
 1755  ps -ef
 1756  pstree
 1757  ps -eo pid,ppid,user,tty,comm | awk '$4 == "?"'
 1758  cd ~/lab01/lab02
 1759  nano README.md
 1760  history
```
