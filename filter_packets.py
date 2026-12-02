#!/bin/python
import os

# Works (maybe) stores filter ICMP Echo Request and Reply packlets to a file and returns the output file path
#When running this spawns a filtered_packets folder and put the filtered .txt files in that directory
def filter(input_file_path):
    print("called filter function in filter_packets.py")
    output_folder_name = "filtered_packets"
    os.makedirs(output_folder_name, exist_ok=True)

    base_file_name = os.path.basename(input_file_path)
    filtered_file_name = base_file_name.replace(".txt", "_filtered.txt")
    output_file_path = os.path.join(output_folder_name, filtered_file_name)

    packet_blocks = []
    current_packet_block = []

    with open(input_file_path, "r") as input_file:
        for line in input_file:
            if line.strip().startswith("No."):
                if len(current_packet_block) > 0:
                    packet_blocks.append(current_packet_block)

                current_packet_block = [line]
            else:
                if len(current_packet_block) > 0:
                    current_packet_block.append(line)

        if len(current_packet_block) > 0:
            packet_blocks.append(current_packet_block)

    with open(output_file_path, "w") as output_file:
        for packet_block in packet_blocks:
            summary_line = ""
            
            for block_line in packet_block[1:]:
                if block_line.strip() != "":
                    summary_line = block_line
                    break

            summary_columns = summary_line.split()
            if len(summary_columns) < 7:
                continue

            protocol_name = summary_columns[4]
            packet_information = " ".join(summary_columns[6:])

            is_echo_request = packet_information.startswith("Echo (ping) request")
            is_echo_reply = packet_information.startswith("Echo (ping) reply")

            if protocol_name == "ICMP" and (is_echo_request or is_echo_reply):
                for block_line in packet_block:
                    output_file.write(block_line)
                if not packet_block[-1].endswith("\n"):
                    output_file.write("\n")

    return output_file_path


if __name__ == "__main__":
    print("running test code")
    node_files = ["Node1.txt", "Node2.txt", "Node3.txt", "Node4.txt"]
    for node_file in node_files:
        filtered_output_file_path = filter(node_file)
        print("Filtered file created:", filtered_output_file_path)