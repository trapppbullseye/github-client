#!/usr/bin/env python3
"""Python client for GitHub REST API"""
import argparse
def main():
 p=argparse.ArgumentParser(description="Python client for GitHub REST API")
 p.add_argument("--version",action="store_true")
 args=p.parse_args()
 if args.version:print("github-client v0.1.0");return
 print(f"[12:01] github-client ready")
if __name__=="__main__":main()
