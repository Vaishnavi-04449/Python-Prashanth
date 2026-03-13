def count_log_levels(logs):
    result = {}

    for line in logs:
        level = line.split(':')[0]

        if level in result:
            result[level] += 1
        else:
            result[level] = 1

    return result


logs = ["ERROR: disk full", "INFO: started",
        "ERROR: timeout", "WARN: low memory"]

print(count_log_levels(logs))