# Evidence reporting

Export authorized HTTP status telemetry to a local UTF-8 JSON Lines file. Each line must contain an integer `status` between 100 and 599. Do not include credentials or customer data.

Example format (illustrative, not observed evidence):

```json
{"status":200}
{"status":503}
```

Run `python evidence_report.py telemetry.jsonl`. Exit code 0 means all records parsed; 1 means malformed records were counted; 2 means usage or file-access error. Output is aggregate JSON. Memory for record processing is bounded by the line-size limit and fixed status-code range. Runtime scales with input size; throughput is not benchmarked. No security product or vulnerability can be inferred from status codes alone.

Run `python -m unittest discover -s tests -v` to verify the implementation. Existing offensive modules are not invoked by this workflow.
