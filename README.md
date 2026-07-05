# Log Report

## Overview

This task requires parsing an Apache-style access log and generating a JSON summary report containing key request statistics.

## Input

The input log file is available at:

- `/app/access.log`

## Output

Generate the following output file:

- `/app/report.json`

The JSON object must contain exactly these fields:

- `total_requests` (integer)
- `unique_ips` (integer)
- `top_path` (string)

## Verification

The verifier checks that:

- `/app/report.json` is created.
- The output is valid JSON.
- The JSON contains exactly the required fields.
- Each field has the correct data type.
- The computed statistics match the expected values for the provided Apache access log.

## Validation

The task was validated locally using Harbor:

- Oracle agent completed successfully (**Reward = 1.0**).
- NOP agent failed as expected (**Reward = 0.0**).
- An intentionally modified oracle (incorrect `total_requests`) was rejected by the verifier (**Reward = 0.0**), confirming that incorrect solutions do not pass validation.

## How to Run

```bash
harbor run -p . --agent oracle
harbor run -p . --agent nop
```

Expected results:

- Oracle → Reward **1.0**
- NOP → Reward **0.0**
