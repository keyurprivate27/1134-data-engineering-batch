#!/bin/bash


echo "Started Extract Process which will download files from Azure Blob Storage."

az login --identity

az storage blob download \
    --account-name ethans1134etl \
    --container-name input \
    --name employee.csv \
    --file ~/etl-project/input/employee.csv \
    --auth-mode login

echo "File Extract / Download Completed Successfully."
ls -l ~/etl-project/input/

exit 0
