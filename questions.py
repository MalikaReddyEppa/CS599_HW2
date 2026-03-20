"""
CS 599 - Homework Assignment #2
Question Bank: 35 Multiple-Choice Questions on Computer Networks
"""

QUESTIONS = [
    {
        "id": 1,
        "question": "Which layer of the OSI model is responsible for end-to-end communication and error recovery?",
        "options": {"A": "Network", "B": "Data Link", "C": "Transport", "D": "Session"},
        "answer": "C"
    },
    {
        "id": 2,
        "question": "What is the default port number for HTTPS?",
        "options": {"A": "80", "B": "21", "C": "8080", "D": "443"},
        "answer": "D"
    },
    {
        "id": 3,
        "question": "Which protocol is used to resolve domain names to IP addresses?",
        "options": {"A": "DHCP", "B": "DNS", "C": "ARP", "D": "SNMP"},
        "answer": "B"
    },
    {
        "id": 4,
        "question": "In TCP, what is the purpose of the three-way handshake?",
        "options": {"A": "Data encryption", "B": "Connection establishment", "C": "Error correction", "D": "Routing"},
        "answer": "B"
    },
    {
        "id": 5,
        "question": "Which device operates at Layer 3 of the OSI model?",
        "options": {"A": "Hub", "B": "Switch", "C": "Router", "D": "Repeater"},
        "answer": "C"
    },
    {
        "id": 6,
        "question": "What is the maximum data rate of IEEE 802.11ac (Wi-Fi 5)?",
        "options": {"A": "54 Mbps", "B": "600 Mbps", "C": "6.93 Gbps", "D": "1 Gbps"},
        "answer": "C"
    },
    {
        "id": 7,
        "question": "Which protocol provides connectionless, unreliable data delivery?",
        "options": {"A": "TCP", "B": "UDP", "C": "SCTP", "D": "TLS"},
        "answer": "B"
    },
    {
        "id": 8,
        "question": "What does ARP stand for?",
        "options": {"A": "Automatic Routing Protocol", "B": "Address Resolution Protocol", "C": "Advanced Relay Protocol", "D": "Application Resource Protocol"},
        "answer": "B"
    },
    {
        "id": 9,
        "question": "Which of the following is a private IP address?",
        "options": {"A": "8.8.8.8", "B": "172.217.14.206", "C": "192.168.1.1", "D": "52.84.125.10"},
        "answer": "C"
    },
    {
        "id": 10,
        "question": "What is the subnet mask for a /24 network?",
        "options": {"A": "255.255.0.0", "B": "255.255.255.0", "C": "255.0.0.0", "D": "255.255.255.128"},
        "answer": "B"
    },
    {
        "id": 11,
        "question": "Which routing protocol uses the Dijkstra algorithm?",
        "options": {"A": "RIP", "B": "BGP", "C": "OSPF", "D": "EIGRP"},
        "answer": "C"
    },
    {
        "id": 12,
        "question": "What is the maximum segment size of an Ethernet frame (excluding preamble)?",
        "options": {"A": "576 bytes", "B": "1024 bytes", "C": "1518 bytes", "D": "2048 bytes"},
        "answer": "C"
    },
    {
        "id": 13,
        "question": "Which protocol is used for secure file transfer?",
        "options": {"A": "FTP", "B": "TFTP", "C": "SFTP", "D": "HTTP"},
        "answer": "C"
    },
    {
        "id": 14,
        "question": "In which layer does the SSL/TLS protocol primarily operate?",
        "options": {"A": "Network", "B": "Transport/Session (between Transport and Application)", "C": "Data Link", "D": "Physical"},
        "answer": "B"
    },
    {
        "id": 15,
        "question": "What type of address is FF:FF:FF:FF:FF:FF?",
        "options": {"A": "Unicast", "B": "Multicast", "C": "Broadcast", "D": "Anycast"},
        "answer": "C"
    },
    {
        "id": 16,
        "question": "Which protocol is used to automatically assign IP addresses to devices on a network?",
        "options": {"A": "DNS", "B": "DHCP", "C": "ARP", "D": "NAT"},
        "answer": "B"
    },
    {
        "id": 17,
        "question": "What is the primary purpose of NAT?",
        "options": {"A": "Encrypt traffic", "B": "Translate private IP addresses to public IP addresses", "C": "Route packets", "D": "Filter packets"},
        "answer": "B"
    },
    {
        "id": 18,
        "question": "How many usable host addresses are in a /28 subnet?",
        "options": {"A": "16", "B": "14", "C": "30", "D": "12"},
        "answer": "B"
    },
    {
        "id": 19,
        "question": "Which transport layer protocol does DNS primarily use?",
        "options": {"A": "TCP only", "B": "UDP (primarily)", "C": "ICMP", "D": "SCTP"},
        "answer": "B"
    },
    {
        "id": 20,
        "question": "What does CIDR stand for?",
        "options": {"A": "Classful Internet Domain Routing", "B": "Classless Inter-Domain Routing", "C": "Common Internet Data Relay", "D": "Central IP Distribution Registry"},
        "answer": "B"
    },
    {
        "id": 21,
        "question": "Which IEEE standard defines VLANs?",
        "options": {"A": "802.11", "B": "802.3", "C": "802.1Q", "D": "802.15"},
        "answer": "C"
    },
    {
        "id": 22,
        "question": "What is the purpose of ICMP?",
        "options": {"A": "File transfer", "B": "Address resolution", "C": "Error reporting and diagnostics", "D": "Email delivery"},
        "answer": "C"
    },
    {
        "id": 23,
        "question": "Which topology has a single point of failure at the central node?",
        "options": {"A": "Mesh", "B": "Ring", "C": "Bus", "D": "Star"},
        "answer": "D"
    },
    {
        "id": 24,
        "question": "What is the well-known port number for SMTP?",
        "options": {"A": "110", "B": "143", "C": "25", "D": "53"},
        "answer": "C"
    },
    {
        "id": 25,
        "question": "Which protocol is used for network management and monitoring?",
        "options": {"A": "SMTP", "B": "SNMP", "C": "STP", "D": "OSPF"},
        "answer": "B"
    },
    {
        "id": 26,
        "question": "In a Class B IP address, how many bits are used for the network portion?",
        "options": {"A": "8", "B": "16", "C": "24", "D": "32"},
        "answer": "B"
    },
    {
        "id": 27,
        "question": "What is the function of a firewall?",
        "options": {"A": "Amplify network signals", "B": "Assign IP addresses", "C": "Filter network traffic based on rules", "D": "Translate domain names"},
        "answer": "C"
    },
    {
        "id": 28,
        "question": "Which multiplexing technique divides bandwidth into frequency bands?",
        "options": {"A": "TDM", "B": "FDM", "C": "WDM", "D": "CDM"},
        "answer": "B"
    },
    {
        "id": 29,
        "question": "What does BGP stand for?",
        "options": {"A": "Basic Gateway Protocol", "B": "Border Gateway Protocol", "C": "Broadband General Protocol", "D": "Binary Graph Protocol"},
        "answer": "B"
    },
    {
        "id": 30,
        "question": "Which layer of the TCP/IP model combines the OSI Session, Presentation, and Application layers?",
        "options": {"A": "Internet", "B": "Transport", "C": "Network Access", "D": "Application"},
        "answer": "D"
    },
    {
        "id": 31,
        "question": "What is the purpose of the TTL field in an IP packet?",
        "options": {"A": "Encrypt the payload", "B": "Identify the protocol", "C": "Prevent packets from looping indefinitely", "D": "Specify the destination port"},
        "answer": "C"
    },
    {
        "id": 32,
        "question": "Which cable type is most resistant to electromagnetic interference?",
        "options": {"A": "UTP", "B": "STP", "C": "Coaxial", "D": "Fiber optic"},
        "answer": "D"
    },
    {
        "id": 33,
        "question": "What is the primary difference between a hub and a switch?",
        "options": {"A": "Hubs are faster", "B": "Switches forward frames based on MAC addresses", "C": "Hubs use IP addresses", "D": "Switches operate at Layer 3"},
        "answer": "B"
    },
    {
        "id": 34,
        "question": "Which HTTP status code indicates 'Not Found'?",
        "options": {"A": "200", "B": "301", "C": "500", "D": "404"},
        "answer": "D"
    },
    {
        "id": 35,
        "question": "What is the loopback IP address in IPv4?",
        "options": {"A": "0.0.0.0", "B": "255.255.255.255", "C": "192.168.0.1", "D": "127.0.0.1"},
        "answer": "D"
    },
]

# Few-shot examples (separate from the 35 test questions to avoid data leakage)
FEW_SHOT_EXAMPLES = [
    {
        "question": "What does HTTP stand for?",
        "options": {"A": "HyperText Transfer Protocol", "B": "High Transfer Text Protocol",
                    "C": "HyperText Transmission Process", "D": "Hybrid Transfer Protocol"},
        "answer": "A"
    },
    {
        "question": "What port does FTP use for data transfer?",
        "options": {"A": "21", "B": "20", "C": "23", "D": "25"},
        "answer": "B"
    },
    {
        "question": "What is the default subnet mask for a Class C network?",
        "options": {"A": "255.0.0.0", "B": "255.255.0.0", "C": "255.255.255.0", "D": "255.255.255.128"},
        "answer": "C"
    },
    {
        "question": "How many usable hosts can a /29 subnet support?",
        "options": {"A": "8", "B": "6", "C": "4", "D": "2"},
        "answer": "B"
    },
    {
        "question": "Which routing protocol uses hop count as its metric?",
        "options": {"A": "OSPF", "B": "BGP", "C": "RIP", "D": "IS-IS"},
        "answer": "C"
    },
    {
        "question": "What is the size of an IPv4 address in bits?",
        "options": {"A": "16", "B": "32", "C": "64", "D": "128"},
        "answer": "B"
    },
    {
        "question": "Which layer of the OSI model handles data encryption?",
        "options": {"A": "Application", "B": "Presentation", "C": "Session", "D": "Transport"},
        "answer": "B"
    },
    {
        "question": "What does MAC stand for in networking?",
        "options": {"A": "Machine Access Control", "B": "Media Access Control",
                    "C": "Memory Address Code", "D": "Multiple Access Channel"},
        "answer": "B"
    },
    {
        "question": "Which protocol is used to send email?",
        "options": {"A": "POP3", "B": "IMAP", "C": "SMTP", "D": "FTP"},
        "answer": "C"
    },
    {
        "question": "What is the default port for Telnet?",
        "options": {"A": "21", "B": "22", "C": "23", "D": "25"},
        "answer": "C"
    },
]


if __name__ == "__main__":
    print(f"Total test questions: {len(QUESTIONS)}")
    print(f"Total few-shot examples: {len(FEW_SHOT_EXAMPLES)}")
    for q in QUESTIONS:
        print(f"  Q{q['id']}: {q['question'][:60]}... -> {q['answer']}")
