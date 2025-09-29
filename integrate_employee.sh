#!/bin/bash 
#on met en premier le lieu ou se trouve l'executeur 

#run system integration step
python system_integration.py

#run create user data pacakge 
python create_package.json.py 

#copy package file into Houdini 
cp packages/company_vars.json /Users/andreal/Library/Preferences/houdini/20.5/packages

echo "All steps done"


# chmod +x ./integrate_employee.sh