#!/usr/bin/env python3

import uvicorn
import EXTREMECHEAP

if __name__ == "__main__":
    config = uvicorn.Config("EXTREMECHEAP:app", port=9123, log_level="info")
    server = uvicorn.Server(config)
    server.run()
