#!/bin/bash
tail -Fn0/var/log/auth.log | while read line ; do
    if echo "$ line " | grep -q " Failed password " ; then
       IP=$ (echo "$line" | grep -0E "\b ([ 0-9] {1,3} \.) {3} [0-9] {1,3} \b" \ head -1)
       python3 analyer.py "$IP" 
    fi
done    
