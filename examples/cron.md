# Running on a schedule

```
*/30 * * * * cd /opt/github-client && .venv/bin/python github_client.py >> logs/run.log 2>&1
```
