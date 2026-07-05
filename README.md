# Log Report

## Overview

This task requires parsing an Apache access log and generating a JSON summary report.

## Input

The input log file is provided at `/app/access.log`.

## Output

Generate `/app/report.json` containing exactly:

- total_requests (integer)
- unique_ips (integer)
- top_path (string)

## Verification

The verifier checks that:

- `/app/report.json` exists.
- The JSON contains exactly the required fields.
- Each field has the correct data type.
- The computed values match the expected values for the provided log.
