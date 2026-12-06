#!/bin/bash


echo "Employee Load Started for Date : ${date}"

az login --identity

az storage blob upload \
    --account-name ethans1134etl \
    --container-name output \
    --name processed_employees.csv \
    --file /home/azureuser/etl-project/output/processed_employees.csv \
    --overwrite \
    --auth-mode login

echo "Employee Load Completed for Date : ${date}"

exit 0
