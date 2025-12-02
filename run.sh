#!/bin/bash

# submit spark job
spark-submit connect.py
# start web server
python3 web.py