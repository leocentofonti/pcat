##!/bin/python
from collections import defaultdict, deque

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

def count_echo_packets(parsed_file_path, node_ip):
    counts = {
        "Requests Sent": 0,
        "Requests Received": 0,
        "Replies Sent": 0,
        "Replies Received": 0,
        "Request Bytes Sent": 0,
        "Request Bytes Received": 0,
        "Request Data Sent": 0,
        "Request Data Received": 0,
    }

    with open(parsed_file_path, 'r') as parsed_file:
        next(parsed_file) # header skip
        for line in parsed_file:
            fields = line.strip().split(',')
            source = fields[2]
            destination = fields[3]
            echo_type = fields[6]

            if echo_type == "request":
                frame_bytes = int(fields[5])
                payload_bytes = frame_bytes - 42 
                if source == node_ip:
                    counts["Requests Sent"] += 1
                    counts["Request Bytes Sent"] += frame_bytes
                    counts["Request Data Sent"] += payload_bytes
                elif destination == node_ip:
                    counts["Requests Received"] += 1
                    counts["Request Bytes Received"] += frame_bytes
                    counts["Request Data Received"] += payload_bytes
            elif echo_type == "reply":
                if source == node_ip:
                    counts["Replies Sent"] += 1
                elif destination == node_ip:
                    counts["Replies Received"] += 1

    return counts

def compute_timing_and_hops(packets, node_ip, size_metrics):
    pending = defaultdict(deque)
    round_trip_times = []
    reply_delays = []
    hop_counts = []

    for packet in packets:
        source = packet["source"]
        destination = packet["destination"]
        identifier = packet["id"]
        sequence = packet["sequence"]

        if packet["type"] == "request":
            key = (source, destination, identifier, sequence)
            pending[key].append(packet["time"])
        elif packet["type"] == "reply":
            key = (destination, source, identifier, sequence)
            if not pending[key]:
                continue
            request_time = pending[key].popleft()
            elapsed = packet["time"] - request_time

            if destination == node_ip:
                round_trip_times.append(elapsed)
                hop_counts.append(128 - packet["ttl"] + 1)
            elif source == node_ip:
                reply_delays.append(elapsed)

    total_rtt_ms = sum(round_trip_times) * 1000
    avg_rtt = total_rtt_ms / len(round_trip_times) if round_trip_times else 0
    avg_delay = sum(reply_delays) * 1_000_000 / len(reply_delays) if reply_delays else 0
    avg_hops = sum(hop_counts) / len(hop_counts) if hop_counts else 0

    throughput = 0
    goodput = 0
    if total_rtt_ms:
        throughput = size_metrics["Request Bytes Sent"] / total_rtt_ms
        goodput = size_metrics["Request Data Sent"] / total_rtt_ms

    return {
        "Average RTT (ms)": round(avg_rtt, 2),
        "Request Throughput (kB/sec)": round(throughput, 1),
        "Request Goodput (kB/sec)": round(goodput, 1),
        "Average Reply Delay (us)": round(avg_delay, 2),
        "Average Request Hop Count": round(avg_hops, 2),
    }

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
