#!/bin/bash


echo "Transform Started For Date : ${date}"

python3 ~/etl-project/scripts/transform.py

echo "Transform Completed For Date : ${date}"

echo "Result will be at below locations."

ls -l ~/etl-project/output/

exit 0
