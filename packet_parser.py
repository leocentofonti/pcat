##!/bin/python
import os

# NOTE: Your version must read the filtered packets from a file


def parse(input_file_path):
    output_folder_name = "parsed_packets"
    os.makedirs(output_folder_name, exist_ok=True)

    base_file_name = os.path.basename(input_file_path)
    filtered_file_name = base_file_name.replace("_filtered.txt", "_parsed.csv")
    output_file_path = os.path.join(output_folder_name, filtered_file_name)

    print(input_file_path)
    with open(output_file_path, "w") as parsed_file:
        parsed_file.write("number,time,source,destination,protocol,length,echo_type,linked_type,linked_packet\n")
        with open(input_file_path, "r") as file:
            for line in file:
                fields = line.split()

                if len(fields) < 15 or fields[6] != "Echo":
                    continue

                number = fields[0]
                time = fields[1]
                source = fields[2]
                destination = fields[3]
                protocol = fields[4]
                length = fields[5]
                echo_type = fields[8]                    # request or reply
                linked_type = fields[12].strip("(")      # "(reply" -> "reply"
                linked_packet = fields[14].strip(")")    # "442)" -> "442"

                parsed_file.write(",".join([number, time, source, destination,
                                            protocol, length, echo_type,
                                            linked_type, linked_packet]) + "\n")
                
    return output_file_path

def parse_echo_details(filtered_file_path):
    packets = []

    with open(filtered_file_path, 'r') as filtered_file:
        for line in filtered_file:
            fields = line.split()
            if len(fields) < 12 or fields[4:5] != ["ICMP"]:
                continue
            if fields[6:8] != ["Echo", "(ping)"]:
                continue

            packets.append({
                "time": float(fields[1]),
                "source": fields[2],
                "destination": fields[3],
                "type": fields[8],
                "id": fields[9].split('=')[1].rstrip(','),
                "sequence": fields[10].split('=')[1].split('/')[0],
                "ttl": int(fields[11].split('=')[1]),
            })

    return packets

if __name__ == "__main__":
    node_files = ["pcat/filtered_packets/Node1_filtered.txt", "pcat/filtered_packets/Node2_filtered.txt", "pcat/filtered_packets/Node3_filtered.txt", "pcat/filtered_packets/Node4_filtered.txt"]
    for node_file in node_files:
        parse(node_file)