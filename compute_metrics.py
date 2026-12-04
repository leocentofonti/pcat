##!/bin/python


def compute(data: list[str]):
    print("called compute function in compute_metrics.py")
    # simple example: compute count, mean, min, max
    return {
        "count": len(data),
        "mean": round(sum(data) / len(data), 2),
        "min": min(data),
        "max": max(data),
    }

def compute(input_file_path, dict):
    index = 0
    with open(input_file_path, "r") as parsed_csv:
        for line in parsed_csv:
            if index == 0:
                index += 1
                continue
            line = line.strip().split(",")
            if line[6] == "request":
                dict["request sent"] += 1
                dict["reply recieved"] += 1
                dict["request bytes sent"] += int(line[5])
                dict["reply data recieved"] += int(line[5])
            else:
                dict["reply sent"] += 1
                dict["request recieved"] += 1
                dict["reply data sent"] += int(line[5])
                dict["request bytes recieved"] += int(line[5])
    return dict


if __name__ == "__main__":
    dict = {
        "request sent": 0,
        "request recieved": 0,
        "request bytes sent": 0,
        "request bytes recieved": 0,
        "reply sent": 0,
        "reply recieved": 0,
        "reply data sent": 0,
        "reply data recieved": 0
    }
    node_files = ["pcat/parsed_packets/Node1_parsed.csv", "pcat/parsed_packets/Node2_parsed.csv", "pcat/parsed_packets/Node3_parsed.csv", "pcat/parsed_packets/Node4_parsed.csv"]
    for node_file in node_files:
        compute(node_file, dict)
    print(dict)
    # print("running test code")
    # test_data = range(10)
    # print(f"{test_data=}")
    # print(f"{compute(test_data)=}")
    # # Verify method still works
    # assert compute(test_data) == {"count": 10, "mean": 4.5, "min": 0, "max": 9}
