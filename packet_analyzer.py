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

    for node_file_path, node_ip_address in node_configurations:
        print("Processing", node_file_path)

        # Phase 1: filter raw capture into Node*_filtered.txt
        filtered_file_path = filter(node_file_path)
        print("Filtered file created:", filtered_file_path)

        # Phase 2: uncomment once packet_parser.py is finished
        # parsed_packets = parse(filtered_file_path)

        # Phase 3: uncomment once compute_metrics.py is finished
        # computed_metrics = compute(parsed_packets, node_ip_address)
        # print("Results of processing", node_file_path)
        # print(computed_metrics)

        print()


if __name__ == "__main__":
    main()