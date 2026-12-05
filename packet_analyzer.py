#!/bin/python

from filter_packets import *
from packet_parser import *
from compute_metrics import *


def main():
    node_configurations = [
        ("Node1.txt", "192.168.100.1"),
        ("Node2.txt", "192.168.100.2"),
        ("Node3.txt", "192.168.200.1"),
        ("Node4.txt", "192.168.200.2"),
    ]
    rows = ["Node,Category,Metric,Value\n"]

    for node_file_path, node_ip_address in node_configurations:
        print("Processing", node_file_path)

        # Phase 1: filter raw capture into Node*_filtered.txt
        filtered_file_path = filter(node_file_path)
        print("Filtered file created:", filtered_file_path)

        parsed_file_path = parse(filtered_file_path)
        print("Parsed file created: ", parsed_file_path)

        counts = count_echo_packets(parsed_file_path, node_ip_address)
        print(counts)
        
        packets = parse_echo_details(filtered_file_path)
        timing_and_hops = compute_timing_and_hops(packets, node_ip_address, counts)
        print(timing_and_hops)

        node_number = len(rows) // 13 + 1

        for metric, value in counts.items():
            rows.append(f"{node_number},Size,{metric},{value}\n")

        for metric, value in timing_and_hops.items():
            category = "Time"
            if metric == "Average Request Hop Count":
                category = "Distance"
            rows.append(f"{node_number},{category},{metric},{value}\n")

        # Phase 2: uncomment once packet_parser.py is finished
        # parsed_packets = parse(filtered_file_path)

        # Phase 3: uncomment once compute_metrics.py is finished
        # computed_metrics = compute(parsed_packets, node_ip_address)
        # print("Results of processing", node_file_path)
        # print(computed_metrics)

        print()

    with open("project_2_results.csv", 'w') as results_file:
        results_file.writelines(rows)


if __name__ == "__main__":
    main()