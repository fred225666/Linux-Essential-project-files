#! /bin/bash
# This script is designed to find hosts with mySQL installed

nmap -sT 192.168.23.128/24 -p 3306 >/dev/null -oG mySQLscan

cat mySQLscan | grep open > mySQLscan2

cat mySQLscan2
