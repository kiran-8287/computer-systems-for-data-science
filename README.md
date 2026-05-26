# DS2040 – Computer Systems for Data Science

## Course Info

| | |
| --- | --- |
| **Course Name** | Computer Systems for Data Science |
| **Course Id** | DS2040 |
| **Course Period** | Spring 2026 |
| **Instructor** | Dr. Abhinandan S P |
| **Description** | Computer systems play a crucial role in modern computing applications that involve massive data management, processing, and model training. They are vital for data-driven systems such as high-performance databases, large-scale machine learning pipelines, distributed filesystems, and network application architectures. This introductory course explores the fundamental abstractions of computer systems—spanning processor architectures, memory hierarchies, virtual memory management, linking/loading, compilers, secondary storage, and computer networks—emphasizing their interactions, systems-level optimization, and practical implications for data science workloads. |

---

## Guide to Repo

Below is the list of the weeks and the corresponding topics (along with hands-on lab exercises):

| Week | Topic | Practical Lab / Focus |
| --- | --- | --- |
| **Week 1** | Course Introduction & Linux Systems Environment Setup | WSL/Ubuntu Setup, System CLI Monitoring (CPU/RAM/Storage) |
| **Week 2** | Computer Architecture vs. Organization & Classes of Computers | CPU and hardware organization principles |
| **Week 3** | Memory Hierarchy & Cache Memory Fundamentals | Cache performance, latency, and hit/miss dynamics |
| **Week 4** | Cache Design: Direct-Mapped Caches & Calculations | **Lab 2**: Cache Memory Simulation (Python) |
| **Week 5** | Virtual Memory & Shared Pages | **Lab 3**: Paging Stub & Address Translation (Python) |
| **Week 6** | Page Replacement Algorithms | **Lab 4**: Page Replacement Simulations (Python) |
| **Week 7** | Secondary Storage: Hard Disk Latency & I/O Calculations | Disk Scheduling Simulation (FCFS, SCAN, C-SCAN) |
| **Week 8** | File Systems: Directories, Partitions, & Volume Mounting | Logical storage layout and metadata consistency |
| **Week 9** | Information Representation: Bytes, Word Size, & Endianness | **Lab 5**: Floating-Point & Integer Binary Representation (Python) |
| **Week 10** | Machine Code & Instruction Set Architecture (ISA) | Understanding compiled code execution and hardware interface |
| **Week 11** | SimpleRisc Instruction Set Architecture & Specifications | Hands-on assembly code analysis and execution |
| **Week 12** | Linkers & Loaders: Symbols, Relocation, Static vs. Shared Libraries | **Lab 6**: Linking, Loading, and Custom C Libraries (`ar`, `nm`, `ldd`) |
| **Week 13** | Compilers vs. Interpreters: Translation Phases & Parsers | **Lab 7**: B-Tree Lab in C |
| **Week 14** | Computer Networking: Nuts & Bolts of Internet, Edge & Core | Packet vs. Circuit switching, ISP structure, Protocol layers |
| **Week 15** | Application Layer: HTTP, SMTP, DNS, & Socket Programming | **Lab 8 & 9**: Socket programming, Echo client/server, ML serving, UDP Chat |
| **Week 16** | Transport Layer: Reliable Data Transfer, TCP Congestion Control, & UDP | Understanding multiplexing, flow control, and connection states |

---

## Programming Focus

- **Systems-Level Programming in C**: Hands-on experience with compilation, static/shared libraries, symbol resolution, and custom memory structures (like B-Trees).
- **Python Systems Simulations**: Prototyping hardware components (e.g., caches, pagers, page replacement algorithms, and disk schedulers) and network applications (sockets, UDP chats, and basic ML inference clients/servers).
- **Performance Optimization**: Analyzing algorithmic bottlenecks due to hardware constraints (cache misses, virtual memory paging overhead, disk access latencies, and network packet loss).

---

## References

### Primary Textbook
- **Computer Systems: A Programmer's Perspective (CS:APP)**  
  Randal E. Bryant and David R. O'Hallaron  
  Pearson, Third Edition, 2016

### Secondary Reference Books
- **Operating System Concepts**  
  Abraham Silberschatz, Peter Baer Galvin, Greg Gagne  
  Wiley, Tenth Edition, 2018
- **Computer Networking: A Top-Down Approach**  
  James F. Kurose, Keith W. Ross  
  Pearson, Eighth/Ninth Edition, 2020/2025
- **Compilers: Principles, Techniques, and Tools**  
  Alfred V. Aho, Monica S. Lam, Ravi Sethi, Jeffrey D. Ullman  
  Pearson Addison-Wesley, Second Edition, 2007
- **Computer Organization and Design: The Hardware/Software Interface**  
  David A. Patterson, John L. Hennessy  
  Morgan Kaufmann, Fourth Edition, 2011
- **SimpleRisc ISA Specification Reference Manual**  
  IIT Delhi
