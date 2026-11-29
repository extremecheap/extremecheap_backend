#!/usr/bin/env bash

# systemctl stop extremecheap.service
source extremecheap_venv/bin/activate
uvicorn EXTREMECHEAP:app --host 0.0.0.0 --port 9123 --reload
