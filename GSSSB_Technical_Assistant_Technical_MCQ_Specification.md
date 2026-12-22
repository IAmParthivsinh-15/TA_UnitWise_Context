# GSSSB Technical Assistant Class-3 — Technical MCQ Bank Master Specification

**Scope:** Part-B technical portion only: 120 technical questions / 120 marks, covering the official technical syllabus and expanded Unit 1–13 architecture. This file excludes Part-A aptitude, reasoning, constitution, language and general current-affairs preparation. Current ICT affairs are included only where they are part of Unit 13 or directly relevant to a technical syllabus topic.

**Purpose:** Use this as the source-of-truth specification for building a large, rigorous, non-repetitive technical question bank. Questions must test understanding, application, discrimination between similar concepts, procedural reasoning and factual recall—not merely memorisation of isolated definitions. This is a question-bank generation specification, not the finished MCQ bank.

## What the finished MCQ bank must contain

For each unit, create a minimum of **300 genuinely distinct MCQs** after the corresponding notes are completed. Cover every official syllabus phrase and every module/topic in the architecture below. Use four options (A–D) and exactly one best answer unless a question is explicitly labelled as a different format. Include a separate answer-and-explanation section so the learner can attempt the questions without seeing answers immediately.

Every question must carry: unique question ID; unit/module/topic tag; learning objective; difficulty (Foundation / Standard / Advanced / Challenge); question format; correct answer; concise but sufficient explanation; and source/reference where the answer is date-sensitive or externally verifiable. Explain why the correct answer is right and, for challenging distractors, why the closest alternative is wrong.

Question formats should include direct conceptual questions, application/scenario questions, output/trace questions, code and SQL reasoning, comparison questions, statement-based questions, assertion-reason, match-the-following, sequence/chronology, diagram interpretation, numerical/problem-solving and integrated cross-topic questions. Use only formats suitable for an objective written examination.

## MoSCoW prioritisation rules

Apply MoSCoW to question-bank coverage and generation order:

- **MUST HAVE:** Questions covering every official Part-B topic; minimum 300 unique questions per unit; balanced representation of core definitions, principles, processes, comparisons and applications; correct answers and explanations; topic tags; difficulty labels; and duplicate/ambiguity checks. Unit 13 must test relevant global, Indian and Gujarat ICT developments with dated, verified facts.
- **SHOULD HAVE:** Additional scenario-based and statement-based questions; integrated questions linking related units; code/SQL/algorithm/network/security troubleshooting; plausible misconception-based distractors; and a full syllabus-to-question coverage matrix.
- **COULD HAVE:** Timed mini-tests, mixed-unit mock tests, adaptive sets, flashcard exports, alternate question sets and selected Class-2 bridge questions clearly labelled as enrichment.
- **WON’T HAVE (in this edition):** Part-A questions; unrelated certification trivia; questions dependent on obscure vendor-specific details; speculative future-event questions framed as facts; ambiguous multi-correct questions in a single-answer bank; and duplicate paraphrases used to inflate counts. “Won’t” does not exclude any MUST-HAVE official technical topic.

## Minimum question blueprint per unit

Use the following as a starting distribution for each 300-question unit, adjusting to the actual breadth while preserving topic coverage:

| Question family | Target count |
|---|---:|
| Conceptual and definition-based | 90 |
| Application and scenario-based | 60 |
| Comparison and distinction | 60 |
| Statement-based / assertion-reason / match-the-following | 45 |
| Chronology, standards, people, institutions and factual recall | 30 |
| Integrated questions combining related topics | 15 |
| **Total** | **300** |

For programming, algorithms, databases and networks, reserve a meaningful portion for tracing, interpreting outputs, queries, complexity and practical scenarios. For Unit 13, increase the share of chronology, organisations, standards, policies and dated developments while retaining conceptual and application questions.

## Non-repetition and quality-control rules

1. Maintain a question ledger with unique ID, unit, module, topic, tested concept/fact, cognitive skill, format, difficulty and source.
2. Do not count paraphrased stems, reordered options, changed names/numbers or superficial scenario substitutions as new questions.
3. Compare both stems and tested learning objectives to detect near-duplicates.
4. Ensure exactly one defensible correct answer for single-answer MCQs; define assumptions where needed.
5. Use plausible distractors based on common confusions, adjacent concepts or realistic errors—not absurd choices.
6. Avoid overusing “all of the above” and “none of the above”.
7. Balance correct-answer positions across A–D and avoid visible patterns.
8. Independently verify calculations, code traces, SQL outputs, algorithm complexity and protocol facts.
9. For current affairs, state the relevant date/year and last-verified date; use primary sources and retire or update stale questions.
10. Do not convert announced future events into completed-event questions. Separate confirmed facts, scheduled events and forecasts.
11. Run a coverage matrix: every official phrase and every expanded module/topic must be tested at least once; foundational/high-value topics should receive multiple distinct forms of assessment.
12. Provide a final audit of total count, unique count, duplicates removed, topic coverage, difficulty distribution and answer-position distribution.

## Required question-bank structure

1. Unit title and scope.
2. Topic-wise question sets, with questions numbered continuously within the unit.
3. Each question followed by four options A–D.
4. Answers withheld until a separate answer-key section.
5. Answer key with correct option and explanation, including why the strongest distractor is wrong when useful.
6. Unit-wise score sheet / coverage map.
7. Sources and last-verified dates for current-affairs and other changeable facts.

---

# PART 1 — OFFICIAL PART-B SYLLABUS (ENGLISH; LINE-NORMALISED TRANSCRIPTION)

The following preserves the English Part-B wording and order from the supplied PDF. Line breaks and bullets have been normalised for Markdown readability.

## PART: B — 120 MARKS

**(1) Questions and Its Applications related to Technical Qualification (120 Questions, 120 Marks)**

### 1. Programming and Data Structures
- Programming Concepts - Fundamentals, Control Structures, Functions and Modular Programming, Arrays and Strings, Object-Oriented Programming Concepts, Exception Handling, Programming Best Practices
- Data Structures - Recursion, Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs
- Searching, Sorting & Hashing Algorithms
- Time & Space Complexity (Big-O Notation)
- Basic Dynamic Programming (concept only)
- Basic Design Patterns (Singleton, Factory – awareness)

### 2. Software Engineering
- Software Engineering Fundamentals, SDLC and Process Models, Software Requirements – Techniques, Types, SRS, Software Architecture Design, Project Management, Software Quality Assurance, Testing, Configuration and Version Management, Maintenance, Emerging Practices like DevOps, CI/CD, etc.
- UML Diagrams (Use Case, Class, Sequence)
- Agile Scrum Basics
- Git & GitHub Workflow
- Secure SDLC (SSDLC)

### 3. Application Development
- Web Technologies – Fundamentals, Front-end and Back-end Development, API Development and Integration
- UI/UX design.
- Cloud and Modern Application Development - Cloud-based Application Hosting (Basics), Microservices, Docker and Containerization (Concepts), Serverless Computing, etc.
- Mobile Platforms i.e Flutter/React Native
- REST vs GraphQL (overview)
- Authentication using JWT/OAuth (basic concepts)
- Progressive Web Apps (PWA)

### 4. Databases
- Database Fundamentals – DBMS, RDBMS, Types of Databases (Relational and NoSQL), SQL and SQL vs NoSQL.
- Database Design- Schema Design, Data Modelling, Relationships, and Normalization.
- Relational Database Concepts – Tables, Keys, Constraints, Indexes, and Integrity.
- Structured Query Language (SQL) – DDL, DML, DCL, TCL, Queries, Joins, Views, and SQL Functions.
- Database Programming – Stored Procedures, Functions, Triggers, Cursors, and Transactions.
- Database Administration – Database Security, Backup and Recovery, Performance Optimization, and Database Management.
- ACID Properties, CAP Theorem (basic awareness), Database Indexing Strategies, Query Optimization Basics

### 5. Hardware and Software Licenses
- Software Licensing Basics - Types of Software Licenses, End User License Agreement (EULA) – Basic Concept
- Open-Source Software - Basic Concepts of GNU GPL, MIT, and Apache Licenses
- Hardware - Warranty and AMC (Basic Concepts)
- Hardware Lifecycle, BIOS & UEFI

### 6. Computer Networks
- Fundamentals of Computer Networks – Types, Topologies, Network Components and Devices like NIC, Switch, Routers, Hub, Modem, Wi-Fi, Gateway, Repeater, Bridge, Firewall
- Network Transmission - Wired and Wireless Communication, Transmission Media: Twisted Pair, Coaxial Cable, Optical Fiber, Bandwidth and Data Transmission
- IP Addressing and Internet Basics
- Network Models and Protocols – OSI Model and Common Protocols, DNS, DHCP, NAT, VLAN, IPv6, QoS (basic)
- Internet and Web Services - Internet, Intranet, and Extranet, Web Browsers and Web Servers, Email Services, VPN (Introduction)
- Emerging Networking Technologies (Overview) - Internet of Things (IoT), 5G Networks, Software Defined Networking (SDN) – Introduction, Network Virtualization (Basic Concepts)
- Cellular Technologies- 3G, 4G, GSM, CDMA networks, 5G. Common Network Standards
- Wireless Communication Standards

### 7. Data Analytics
- Data Analytics Basics - Types of Data (Structured, Semi-Structured, Unstructured), Data Analytics Lifecycle, Applications of Data Analytics in e-Governance
- Data Analysis Fundamentals - Descriptive Analytics, Diagnostic Analytics, Predictive Analytics (Basic Concept), Prescriptive Analytics (Basic Concept), Basic Statistical Measures
- Data Warehousing & OLAP - Data Warehouse, OLTP vs. OLAP, Data Cubes, Star, Snowflake and Fact Constellation schemas models
- Data Mining – Basics, Techniques
- Introduction to Business Intelligence – Concepts, Decision Support Systems, MIS
- Big Data and Analytics – Big Data Characteristics (5Vs), Data Lakes, Data Analytics, Data Warehousing, and Applications.
- ETL vs ELT, Data Visualization, Data Governance (basic)

### 8. Data Centre
- Data/ Network Storage and Management - Storage Concepts, Storage Technologies (DAS, NAS, SAN), Data Backup and Recovery, Data Lifecycle Management
- High Availability and Disaster Recovery - High Availability (HA) and Fault Tolerance, Business Continuity Planning (BCP), Disaster Recovery (DR), Recovery Point Objective (RPO), Recovery Time Objective (RTO)
- Virtualization - Concepts of Virtualization, Server, Storage, and Network Virtualization, Virtual Machines and Hypervisors, Benefits of Virtualization
- Cloud Computing – Fundamentals, Cloud Service Models: IaaS, PaaS, SaaS, Cloud Deployment Models: Public, Private, Hybrid, and Multi-cloud, Benefits and Challenges of Cloud Computing
- Government Community Cloud - MeghRaj (GI Cloud)
- Data Sovereignty
- Cloud Platforms and Technologies (Awareness) - Amazon Web Services (AWS), Microsoft Azure, Google Cloud Platform (GCP), OpenStack, VMware
- Emerging Trends - Edge Computing, Green Data Centres, AI in Data Centre Operations (Overview), Software-Defined Data Centre (SDDC) – Introduction
- Types of Network Storage
- Government Community Cloud (GCC) and Its Services

### 9. Cyber Security, Network Security
- Cyber Security Fundamentals – Information Security Principles (CIA), Cyber Threats, Vulnerabilities, Risks, and Security Concepts.
- Cyber Threats and Attacks – Malware, Ransomware, Phishing, Social Engineering, Botnets, DDoS, and Password Attacks.
- Data and Network Security – Encryption, Hashing, IAM/IDAM, Authentication, Authorization, MFA/2FA, Access Control, Firewalls, IDS/IPS, VPN, Endpoint Security, Wi-Fi Security, and Zero Trust Security.
- Security Operations and Incident Management – SOC, SIEM, Incident Response, Digital Forensics, Vulnerability Assessment, Penetration Testing (VAPT), and Ethical Hacking (Basics).
- Cyber Security Governance – CERT-In, NIC-CERT, NCCC, NCIIPC, Cyber Swachhta Kendra (CSK), I4C, Cyber Surakshit Bharat, and National Cyber Security Frameworks.
- Cyber Laws and Compliance – Information Technology Act, 2000, Digital Personal Data Protection (DPDP) Act, National Cyber Security Policy, and International Cyber Security Frameworks.
- Cyber Security Best Practices – Identity and Access Management (IAM), Password Management, Email and Internet Security, Secure Remote Access, Mobile Security, Cyber Hygiene, and Security Awareness. KPI, Digital Certificates.
- Data Centre Security - Identity and Access Management (IAM), Encryption (Basic Concepts), Network Security Fundamentals, Zero Trust Architecture (Overview), Monitoring, Logging, and Auditing, OWASP Top 10, Secure Coding Practices, PKI Architecture Digital Certificates (expand), Security Awareness Lifecycle

### 10. e-Governance
- e-Governance Fundamentals - Concept, Objectives, and Benefits of e-Governance, Principles of Good Governance, Digital Transformation in Government, Digital India Programme, e-Governance Service Delivery Framework
- e-Governance Models – G2G, G2C, G2B, G2E, B2C
- Digital Government Platforms and Interoperability - APIs and API Gateway (Basic Concepts), Electronic Data Interchange (EDI), System Interoperability, Data Exchange and Integration, Collaborative Digital Platforms (Overview)
- Online Service Delivery and Grievance Redressal Systems
- IT Governance and Service Management - IT Governance Principles, IT/ITeS Policies in Government, COBIT 2019 (Overview)
- Smart Governance - Smart Cities and Smart Villages, Digital Public Services, Digital Public Infrastructure (DPI), e-Health, e-Education, e-Employment, and e-Agriculture, Geographic Information System (GIS) Applications, Citizen-Centric Service Delivery
- Digital India and Public Digital Infrastructure - Digital Payments Ecosystem (UPI, AePS, NETC, etc.), Digital Identity (Aadhaar – Overview), DigiLocker, Entity Locker (Overview), eSign, Digital Signatures (Overview), Digital Libraries and Digital Public Infrastructure (DPI)
- Open Government Data (OGD) Platform (Overview)
- Privacy and Data Protection (Basic Concepts), Accessibility and Inclusive Digital Services
- India Enterprise Architecture (IndEA) Metadata & Data Standards (MDDS) Open API Policy, ServicePlus (overview)

### 11. General Awareness of IT/ITeS Initiatives by Gujarat State and Central Governments
- National e-Governance Ecosystem - National e-Governance Plan (NeGP), National e-Governance Division (NeGD), Ministry of Electronics and Information Technology (MeitY) Initiatives
- Digital India and National Digital Initiatives - Mission Mode Projects (MMPs), e-Kranti, UMANG, DigiLocker, Aadhaar, e-Sign, API Setu, BharatNet, Open Network for Digital Commerce (ONDC), MeghRaj (GI Cloud)
- Gujarat: Digital Gujarat Portal, eGram Vishwagram, IFMS, SWAGAT, AnyROR, eOlakh, eSarkar, GSWAN, Gujarat State Data Centre, RoW Gujarat Portal, Jan Seva Kendra, iKhedut
- e-Governance Policies and Programmes - National e-Governance Plan (NeGP), Digital Government Initiatives, Citizen-Centric Digital Services, Digital Inclusion and Service Delivery
- Government IT Policies - Gujarat IT/ITeS Policy (2022–27), Science, Technology and Innovation Policy of Gujarat, National AI Mission and Emerging Technology Initiatives (Overview)
- Government Organizations in IT – MeitY, NIC, NeGD, CERT-In, C-DAC, STPI, DST, DIT, GIL

### 12. Emerging Technologies
- Artificial Intelligence (AI) – Fundamentals, Types of AI, AI Applications, AI Governance, and Responsible AI, AI Agents, Agentic AI, Explainable AI, Responsible AI
- Generative AI – Large Language Models (LLMs), Prompt Engineering, Applications, Limitations, and Responsible Use.
- Machine Learning (ML) – Fundamentals, Learning Techniques, Algorithms, and Applications.
- Blockchain Technology – Distributed Ledger, Smart Contracts, Consensus Mechanisms, Cryptography, and Applications.
- Internet of Things (IoT) – Architecture, Sensors, Communication Protocols, Edge Computing, and Smart Applications.
- High Performance Computing (HPC) and Supercomputing – Concepts, National Supercomputing Mission, and Applications.
- Quantum Computing – Fundamentals, Qubits, Quantum Communication, Quantum Cryptography, National Quantum Mission, and Applications.
- Spatial Computing – GIS, Digital Twins, Augmented Reality (AR), Virtual Reality (VR), Mixed Reality (MR), and Applications.
- Emerging Digital Technologies- Edge Computing, Robotics, 5G/6G, Digital Identity, and Future Technology Trends.
- Federated Learning
- Privacy Enhancing Technologies

### 13. Current Trends and Recent Advancement in the Field of Information and Communication Technology.

---

# PART 2 — EXPANDED MODULE AND TOPIC ARCHITECTURE

Each bullet below is a topic the notes agent must cover. Topic descriptions define minimum scope. The agent may add smaller subtopics where needed, but must not remove an official concept.

# UNIT 1 — PROGRAMMING AND DATA STRUCTURES

**Outcome:** Trace program behaviour; understand core programming constructs and OOP; select data structures; explain common algorithms; reason about time/space complexity; recognise basic dynamic programming and design patterns.

## Module 1.1 — Computing and programming foundations
- **Execution model and language translation [FOUNDATION]:** Source code, compiler, interpreter, assembler, linker, loader, runtime, executable, bytecode and debugging tools; explain the path from source to execution.
- **Programming paradigms [C3-CORE]:** Procedural, object-oriented, functional, declarative, event-driven and logic approaches; compare how each organises data, state and behaviour.
- **Variables, constants, identifiers and scope [C3-CORE]:** Naming, declaration, mutability, lifetime, visibility, local/global/block scope and shadowing.
- **Data types and representation [C3-CORE]:** Primitive/composite types, integer and floating-point values, Boolean, character, strings, enumerations, type conversion, casting, overflow and precision.
- **Operators and expressions [C3-CORE]:** Arithmetic, relational, logical, bitwise, assignment and conditional operators; precedence, associativity and short-circuit evaluation.
- **Input/output and basic program structure [C3-CORE]:** Statements, blocks, functions, entry point, user input, output and basic error handling.
- **Algorithms, pseudocode and flowcharts [C3-ADVANCED]:** Problem definition, input/output, steps, decisions, loops, dry runs and test cases.
- **Memory model [FOUNDATION]:** Stack, heap, static storage, call frames, references, object allocation and lifetime at a conceptual level.

## Module 1.2 — Control structures and flow control
- **Sequence:** Default ordered execution and state change.
- **Selection:** If, if–else, nested conditions and switch/case; branch evaluation and boundary cases.
- **Iteration:** For, while and do-while loops; initialisation, condition, update and termination.
- **Nested loops and tracing:** Iteration counts, counters, accumulators, nested control flow and output prediction.
- **Jump statements:** Break, continue, return and their effect on loops and functions.
- **Defensive control flow:** Guard clauses, validation, unreachable branches and infinite-loop prevention.

## Module 1.3 — Functions and modular programming
- **Function anatomy:** Declaration, definition, invocation, parameters, arguments, return value and void/no-return functions.
- **Parameter passing:** Pass-by-value, pass-by-reference and reference-like object behaviour; mutation and copying.
- **Scope and lifetime:** Local/global/static scope, visibility, lifetime and name shadowing.
- **Recursion as a function technique:** Base case, recursive case, progress, termination and call-stack effect; detailed applications in Module 1.6.
- **Modular programming:** Decomposition into functions, modules, packages and libraries; reuse, testing and maintainability.
- **Cohesion, coupling and interfaces [C3-ADVANCED]:** High cohesion, low coupling, contracts and separation of concerns.

## Module 1.4 — Arrays and strings
- **Array fundamentals:** Indexed storage, index origin, bounds, length, traversal and access.
- **One-dimensional arrays:** Search, insertion, deletion, update, copy, reverse, merge and frequency counting.
- **Multidimensional arrays:** Matrices, row/column access and nested traversal.
- **Array operation costs:** Access, search, insertion and deletion under stated assumptions.
- **Strings:** Representation, immutability/mutability, length, concatenation, comparison, substring, search, split, trim and replacement.
- **Character encoding [C3-ADVANCED]:** ASCII, Unicode, UTF-8 and distinction between bytes, code points and displayed characters.
- **Problem-solving patterns [C3-ADVANCED]:** Two pointers, sliding window, prefix sums and frequency maps as useful extensions.

## Module 1.5 — Object-oriented programming
- **Class and object:** Blueprint, instance, attributes/state, methods/behaviour and object lifecycle.
- **Encapsulation:** Data hiding, access control and invariants.
- **Abstraction:** Exposing essential behaviour; compare with encapsulation.
- **Inheritance:** Base/derived classes, reuse, specialisation and inheritance risks.
- **Polymorphism:** Overloading, overriding, dynamic dispatch and compile-/runtime polymorphism.
- **Composition and aggregation:** “Has-a” versus “is-a”, object ownership and lifecycle.
- **Constructors/destructors:** Initialisation, cleanup and resource management.
- **Interfaces and abstract classes:** Contracts, abstract behaviour and implementation obligations.
- **SOLID principles [C2-BRIDGE]:** Single responsibility, open/closed, Liskov substitution, interface segregation and dependency inversion as design-quality awareness.

## Module 1.6 — Recursion and data-structure foundations
- **Abstract Data Types:** Operations and logical behaviour independent of implementation.
- **Recursion:** Base/recursive cases, direct/indirect recursion, call stack and termination.
- **Recursion dry runs:** Trace small programs; count calls and understand depth/space.
- **Iteration versus recursion:** Readability, stack use, performance and suitability.
- **Data-structure selection:** Match operation pattern, access needs, order, memory and update frequency to the structure.

## Module 1.7 — Linear data structures
- **Arrays versus linked representations:** Contiguous storage compared with node/reference linkage.
- **Singly linked list:** Nodes, head, links, traversal, insertion, deletion and edge cases.
- **Doubly and circular lists:** Previous/next links, circular traversal and trade-offs.
- **Stack:** LIFO, push, pop, peek/top, overflow/underflow; expression processing and call stack.
- **Queue:** FIFO, enqueue, dequeue, front/rear; scheduling and buffering.
- **Circular queue and deque:** Wrap-around indexing and double-ended operations.
- **Priority queue:** Priority-based removal and relation to heaps.
- **Operation comparison:** Time/space comparison for common operations, with implementation assumptions stated.

## Module 1.8 — Trees, BSTs and heaps
- **Tree terminology:** Root, parent, child, sibling, leaf, edge, path, depth, height, subtree and degree.
- **Binary-tree forms:** Full, complete, perfect and skewed trees; representation.
- **Traversals:** Preorder, inorder, postorder and level order with dry runs.
- **Binary Search Tree:** Ordering property, search, insertion, deletion and shape-dependent complexity.
- **Balanced-tree awareness:** AVL and Red-Black tree purpose; rotations only to the depth needed for exam awareness.
- **Binary heap:** Min/max property, complete-tree structure, array representation, insert, delete and heapify.
- **Heap applications:** Priority queue and heap sort.
- **BST versus heap:** Ordering guarantees and appropriate use cases.

## Module 1.9 — Graphs
- **Graph vocabulary:** Vertex, edge, directed/undirected, weighted/unweighted, path, cycle, degree and connected components.
- **Representations:** Adjacency matrix, adjacency list and edge list; storage/query trade-offs.
- **BFS:** Queue-based traversal, visited tracking and unweighted shortest-path intuition.
- **DFS:** Recursive/stack traversal, connectivity and cycle-detection awareness.
- **Shortest paths [C3-ADVANCED]:** Dijkstra for non-negative weights; compare with BFS on unweighted graphs.
- **Minimum spanning tree [C3-ADVANCED]:** Prim and Kruskal purpose and the meaning of an MST.
- **DAG/topological ordering [C2-BRIDGE]:** Dependency graph and ordering tasks.
- **Applications:** Routing, social networks, dependency resolution and network topology.

## Module 1.10 — Searching, sorting, hashing and algorithm analysis
- **Linear and binary search:** Preconditions, dry runs and complexity; binary search requires ordered data/search space.
- **Elementary sorting:** Bubble, selection and insertion sort with pass-by-pass examples.
- **Efficient sorting:** Merge sort, quicksort and heap sort; partition/merge intuition and best/average/worst complexity.
- **Sorting properties:** Stable/unstable, in-place/out-of-place, adaptive/non-adaptive and comparison/non-comparison.
- **Hashing:** Hash function, key, table, bucket, load factor and expected-time intuition.
- **Collision resolution:** Chaining, linear/quadratic probing and double hashing.
- **Complexity analysis:** Input size, operation counting, Big-O, Big-Omega, Big-Theta, best/average/worst case and auxiliary space.
- **Growth rates:** Constant, logarithmic, linear, linearithmic, polynomial and exponential comparisons.
- **Dynamic programming [OFFICIAL — concept only]:** Overlapping subproblems, optimal substructure, memoisation and tabulation with a small example.
- **Design patterns [OFFICIAL — awareness]:** Singleton and Factory intent, basic structure, use cases and drawbacks.

**Useful bridges:** debugging/test cases; secure coding (Unit 9); Git (Unit 2); APIs and data formats (Unit 3); query optimisation (Unit 4).

# UNIT 2 — SOFTWARE ENGINEERING

**Outcome:** Understand software as an engineered lifecycle: requirements, architecture, project control, quality, testing, configuration, maintenance, collaboration and security.

## Module 2.1 — Software engineering foundations
- **Software engineering versus programming:** Software products, systems, stakeholders and lifecycle discipline.
- **Software characteristics:** Complexity, changeability, invisibility, reliability and maintainability.
- **Quality attributes:** Functional suitability, performance, compatibility, usability, reliability, security, maintainability and portability.
- **Software product types:** Generic/custom products and user/customer/developer/operator roles.
- **Software crisis and engineering discipline:** Why ad hoc development fails as system scale, teams and risk increase.

## Module 2.2 — SDLC and process models
- **SDLC phases:** Feasibility, requirements, analysis, design, implementation, testing, deployment and maintenance; deliverables and feedback.
- **Waterfall:** Sequential phases, documentation and change-cost implications.
- **V-model:** Mapping development stages to corresponding testing levels.
- **Iterative and incremental:** Repeated refinement versus staged delivery of capability.
- **Prototyping:** Throwaway/evolutionary prototypes and user-feedback benefits/risks.
- **Spiral:** Risk-driven iterations and risk analysis.
- **Agile approaches:** Adaptation, collaboration, short feedback cycles and incremental value.
- **Model selection:** Requirements stability, uncertainty, risk, regulation, delivery cadence and customer feedback.

## Module 2.3 — Requirements engineering and SRS
- **Requirements fundamentals:** Stakeholder needs, system requirements, constraints, assumptions and acceptance criteria.
- **Elicitation techniques:** Interviews, workshops, observation, questionnaires, document analysis, brainstorming and prototyping.
- **Functional requirements:** Services, behaviours, inputs, outputs and business rules.
- **Non-functional requirements:** Performance, availability, security, usability, scalability, maintainability and compliance.
- **Requirement levels:** Business, user, system and interface requirements.
- **Analysis and prioritisation:** Conflicts, feasibility, dependencies, traceability and validation.
- **SRS structure:** Purpose, scope, definitions, context, functions, quality requirements, interfaces, constraints, assumptions and acceptance criteria.
- **SRS quality:** Correct, complete, consistent, unambiguous, verifiable, traceable and modifiable.
- **Change management:** Change request, impact analysis, approval and version history.

## Module 2.4 — Architecture and design
- **Architecture versus detailed design:** System structure/quality trade-offs versus component/class/algorithm design.
- **Architectural views:** Components, connectors, interfaces, layers, deployment nodes and system boundaries.
- **Styles:** Monolithic, layered, client-server, service-oriented, microservices and event-driven architectures.
- **Design principles:** Abstraction, modularity, separation of concerns, information hiding, cohesion and coupling.
- **Patterns awareness:** Creational, structural and behavioural pattern families; cross-reference Singleton/Factory.
- **Trade-offs:** Performance, availability, scaling, resilience, maintainability, cost and security.
- **Interface/API contracts:** Public behaviour and predictable integration/testing.

## Module 2.5 — Project management
- **Project constraints:** Scope, time, cost, quality, resources, stakeholders, risk and deliverables.
- **Planning:** Work breakdown structure, milestones, dependencies, schedules and resource allocation.
- **Estimation awareness:** Expert judgement, analogy, story points and function points; do not imply estimates are exact.
- **Scheduling:** Gantt charts, network diagrams, critical path and slack.
- **Risk management:** Identify, analyse, prioritise, respond and monitor.
- **Monitoring:** Progress, defect trends, schedule/scope changes and stakeholder reporting.
- **Team coordination:** Role clarity, communication, conflict and knowledge transfer.

## Module 2.6 — SQA and software testing
- **QA versus QC:** Process-oriented prevention versus product-oriented detection.
- **Verification versus validation:** Conformance to specification versus fitness for user need.
- **Test levels:** Unit, integration, system and acceptance testing.
- **Test types:** Functional, regression, smoke, sanity, exploratory, usability, performance, security and compatibility.
- **Test design:** Equivalence partitioning, boundary values, decision tables, state transitions and use-case testing.
- **Test artefacts:** Plan, cases, data, expected results, defect reports, summary and traceability matrix.
- **Defect lifecycle:** Logging, triage, assignment, fix, retest, closure and reopening.
- **Automation/CI:** Test suites, flaky tests, environments and pipeline gates.
- **Quality metrics:** Response time, throughput, availability, reliability and usability.

## Module 2.7 — Configuration, version management and maintenance
- **Configuration management:** Configuration items, baselines, change control, status accounting and audit.
- **Version control:** Repository, commit, branch, tag and history.
- **Build/release management:** Reproducible builds, artefact repositories, release numbering and rollback.
- **Maintenance types:** Corrective, adaptive, perfective and preventive.
- **Legacy and technical debt:** Upgrade risk, accumulated compromise, refactoring and modernisation.
- **Impact analysis/regression:** Why changes require scope review and retesting.

## Module 2.8 — UML diagrams
- **UML purpose:** Modelling notation, not a programming language or process model.
- **Use Case Diagram [OFFICIAL]:** Actors, use cases, system boundary, associations, include and extend.
- **Class Diagram [OFFICIAL]:** Classes, attributes, methods, visibility, relationships, multiplicity, inheritance, aggregation and composition.
- **Sequence Diagram [OFFICIAL]:** Lifelines, messages, activation, synchronous/asynchronous interaction and time order.
- **Diagram selection:** Behavioural scope versus static structure versus time-ordered interaction.

## Module 2.9 — Agile Scrum basics
- **Agile values:** Collaboration, adaptation, feedback and incremental value.
- **Scrum accountabilities:** Product Owner, Scrum Master and Developers; accountability is not merely a job title.
- **Events:** Sprint, Sprint Planning, Daily Scrum, Sprint Review and Sprint Retrospective.
- **Artifacts and commitments:** Product Backlog/Product Goal, Sprint Backlog/Sprint Goal, Increment/Definition of Done.
- **User stories/acceptance criteria:** User value, prioritisation and testability.
- **Metrics:** Velocity as a planning aid, not an individual productivity score; burndown/burnup awareness.

## Module 2.10 — Git, GitHub, DevOps and CI/CD
- **Git fundamentals:** Working tree, staging area, commit, branch, merge, remote, clone, fetch, pull and push.
- **Collaboration:** Feature branch, main/trunk branch, merge conflicts, pull requests and code review.
- **GitHub workflow:** Repository, issues, reviews, pull requests, actions/workflows and releases.
- **DevOps culture:** Shared responsibility across development, operations and security; feedback and automation.
- **Continuous Integration:** Frequent integration plus automated build/test checks.
- **Continuous Delivery versus Deployment:** Deployable release with approval versus automatic production deployment.
- **CI/CD pipeline:** Source, build, test, security checks, artefact, staging, deployment and monitoring.
- **Infrastructure as Code [C2-BRIDGE]:** Declarative, reproducible infrastructure and drift control.
- **Observability [C2-BRIDGE]:** Logs, metrics and traces across deployment/runtime.

## Module 2.11 — Secure SDLC
- **Security by design:** Security/privacy requirements from inception through retirement.
- **Threat modelling:** Assets, trust boundaries, threats, attack surfaces and mitigations; STRIDE awareness.
- **Secure requirements/design:** Access control, encryption, privacy, auditability, validation and secure defaults.
- **Secure coding/review:** Input handling, output encoding, secrets, dependencies and peer review.
- **Security testing:** SAST, DAST, SCA, vulnerability scanning and authorised penetration testing.
- **Supply-chain security [C2-BRIDGE]:** SBOM, provenance, signed artefacts and trusted builds.
- **Patch and incident feedback:** Disclosure, remediation, release and lessons learned.

**Standards to know:** ISO/IEC 12207 (software lifecycle), ISO/IEC/IEEE 29148 (requirements), ISO/IEC 25010 (quality model), OMG UML, Scrum Guide, ISO/IEC 27001 family, ISO/IEC 27034, NIST CSF 2.0 and OWASP Top 10. Verify editions/current status when preparing notes.

# UNIT 3 — APPLICATION DEVELOPMENT

**Outcome:** Understand modern web/mobile application architecture, front-end/back-end separation, APIs, UI/UX, authentication, cloud hosting, containers, serverless and PWA.

## Module 3.1 — Web and Internet application foundations
- **Internet versus Web:** Network of networks versus web resources/services built on Internet protocols.
- **Client-server model:** Browser/client, web server, application server, database, cache and external services.
- **HTTP/HTTPS:** Request/response, methods, status codes, headers, body, statelessness and TLS role.
- **URL and DNS journey:** URL components, domain resolution, IP connection and resource retrieval.
- **Cookies, sessions and browser storage:** Cookies, server sessions, local/session storage and security/privacy trade-offs.
- **Browser runtime:** HTML parsing, DOM, CSSOM, JavaScript execution, rendering and browser APIs.

## Module 3.2 — Front-end development
- **HTML:** Semantic structure, forms, metadata, links, images, tables and accessible content.
- **CSS:** Selectors, cascade, specificity, inheritance, box model, positioning, Flexbox and Grid.
- **Responsive design:** Viewport, breakpoints, fluid layout, mobile-first design and device adaptation.
- **JavaScript:** Types, variables, functions, arrays, objects, scope, closures, events and asynchronous programming.
- **DOM/events:** Tree manipulation, listeners, event bubbling/capturing and propagation.
- **Component frameworks:** Components, props, state, rendering and routing; React/Angular/Vue as examples, not presumed mandatory.
- **State/data fetching:** UI state versus server state, loading/error states, caching and asynchronous API calls.
- **Build tooling [C2-BRIDGE]:** Bundlers, transpilers, package managers and environment configuration.

## Module 3.3 — Back-end development
- **Server-side responsibilities:** Business logic, validation, access control, persistence, orchestration and response generation.
- **Server/runtime structure:** Routing, middleware, controller/service/repository patterns and request lifecycle.
- **Common back-end ecosystems:** Java/Spring, JavaScript/Node.js, Python/Django/FastAPI, .NET and PHP/Laravel at awareness level.
- **Middleware:** Logging, authentication, validation, error handling and response processing.
- **Async/event processing [C2-BRIDGE]:** Queues, workers, webhooks and background jobs.
- **Caching/performance [C2-BRIDGE]:** Browser, CDN, application and data caching; invalidation and stale data.

## Module 3.4 — API development and integration
- **API contract:** Endpoint, operation, input, output, status, errors and versioning.
- **REST:** Resources, HTTP methods, statelessness, idempotency and resource identifiers.
- **GraphQL:** Schema, query, mutation, resolver and client-selected fields; compare with REST fairly.
- **API quality:** Validation, pagination, filtering, error format, rate limits, compatibility and security.
- **OpenAPI/Swagger:** Machine-readable API descriptions and documentation.
- **API Gateway:** Routing, authentication, throttling, policy and observability.
- **Integration styles:** Synchronous calls, asynchronous messaging, webhooks and batch/file exchange.
- **Data formats:** JSON, XML, form data, binary payload and schema validation.
- **API testing:** Functional, contract, integration, load and security testing.

## Module 3.5 — Authentication, authorisation and application security
- **Identity terms:** Identification, authentication, authorisation, accounting and audit.
- **Password/session authentication:** Password hashing, session IDs, expiry, revocation and secure cookies.
- **JWT [OFFICIAL]:** Header, payload, signature, claims, expiry, issuer, audience and validation; signing is not the same as encryption.
- **OAuth 2.0 [OFFICIAL]:** Delegated authorisation, client, authorisation server, resource server, scope and access token; do not call OAuth alone an authentication protocol.
- **OpenID Connect [C3-ADVANCED]:** Identity layer on OAuth 2.0 and ID token purpose.
- **Authentication versus authorisation:** Verify identity versus decide permissions.
- **Application risks:** Injection, XSS, CSRF, broken access control, insecure error handling and dependency risks.
- **TLS and certificates:** Secure transport, certificate validation and trust chain.
- **Federated identity/SSO [C2-BRIDGE]:** SAML, OIDC and cross-domain identity.

## Module 3.6 — UI/UX design
- **UI versus UX:** Visual/interaction interface versus complete user journey and experience.
- **User research:** Interviews, observation, personas, journeys and task analysis.
- **Information architecture:** Content hierarchy, navigation and findability.
- **Interaction design:** Feedback, affordance, consistency, error prevention and user control.
- **Wireframes/prototypes/testing:** Low/high fidelity and task-based usability evaluation.
- **Accessibility:** Keyboard operation, screen readers, contrast, captions and WCAG principles.
- **Design systems [C2-BRIDGE]:** Reusable components, tokens and consistent patterns.

## Module 3.7 — Cloud hosting and modern application development
- **Cloud-hosted apps:** Compute, storage, network, managed services, regions, availability zones and environments.
- **Deployment choices:** VM, container, platform service and managed hosting.
- **Monolith versus microservices:** Service boundaries, independent deployment and distributed-systems trade-offs.
- **Microservice communication:** APIs, messaging, discovery, gateway and service-to-service security.
- **Docker/containerisation [OFFICIAL]:** Image, container, registry, Dockerfile, layers, volumes, ports and isolation.
- **Container versus VM:** Shared host kernel versus guest OS, overhead and isolation.
- **Serverless [OFFICIAL]:** Event-triggered functions, managed execution, scaling, statelessness and cold-start trade-offs.
- **Reliability [C2-BRIDGE]:** Health checks, retries, timeouts, circuit breakers, logs, metrics and traces.

## Module 3.8 — Mobile platforms: Flutter and React Native
- **Mobile app types:** Native, hybrid, cross-platform and web-based.
- **Flutter:** Dart, widgets, rendering, layout, state, navigation and packages.
- **React Native:** Component model, JS/TypeScript, native integration and architecture awareness.
- **Flutter versus React Native:** Language, rendering, ecosystem, native access, UI consistency and trade-offs.
- **Mobile lifecycle/permissions:** Foreground/background, local storage, notifications, permissions and secure handling.
- **Mobile API integration:** Requests, offline state, local cache and token security.

## Module 3.9 — Progressive Web Apps
- **PWA concept:** Installable web application with app-like capabilities.
- **Service workers:** Lifecycle, background script, fetch interception and offline capability.
- **Web app manifest:** Name, icon, start URL and display metadata.
- **Caching/offline-first:** Cache strategies, stale content and update behaviour.
- **Push/background sync [C2-BRIDGE]:** Capability, permission and privacy considerations.
- **PWA limitations/security:** HTTPS requirement, browser/platform differences and permission/storage constraints.

**Standards to know:** W3C/WHATWG web specifications, HTTP semantics, TLS, OAuth 2.0/OIDC, OpenAPI, JSON and WCAG 2.2. Standards and versions must be checked at note-generation time.

# UNIT 4 — DATABASES

**Outcome:** Understand DBMS/RDBMS and NoSQL, model and normalise data, write/read SQL, understand programming objects/transactions, and explain administration, security, backup and optimisation.

## Module 4.1 — Database foundations
- **Data/information/database:** Raw data, processed information, database and database system.
- **DBMS purpose:** Definition, storage, retrieval, update, security, concurrency, integrity and recovery.
- **Three-schema architecture:** External, conceptual and internal levels; logical/physical data independence.
- **Users and DBA:** End user, designer, developer, administrator and application roles.
- **File system versus DBMS:** Redundancy, consistency, concurrency, sharing, integrity and recovery.
- **Deployment models:** Centralised, client-server, distributed, embedded and cloud databases.

## Module 4.2 — Database types and data models
- **Relational model:** Table/relation, row/tuple, column/attribute, domain and schema.
- **NoSQL families:** Key-value, document, wide-column and graph; purpose and data shape.
- **SQL versus NoSQL:** Schema, query model, consistency, relationships, scaling and workload fit.
- **Hierarchical/network models [C2-BRIDGE]:** Historical data-model awareness.
- **Time-series/object-relational awareness [C2-BRIDGE]:** Specialised database examples where relevant.
- **Distributed databases:** Partitioning, replication, consistency and availability.

## Module 4.3 — Database design and modelling
- **Requirement-to-schema:** Translate business needs into entities, attributes, relationships and constraints.
- **ER model:** Entity, attribute, relationship, cardinality, participation and weak entity.
- **Relationship types:** One-to-one, one-to-many, many-to-many and relational implementation.
- **Conceptual/logical/physical design:** Different levels of schema detail.
- **ER-to-relational mapping:** Tables, keys and junction tables.
- **Integrity:** Entity, referential, domain and user-defined integrity.

## Module 4.4 — Keys, constraints and normalisation
- **Keys:** Super, candidate, primary, alternate, foreign and composite.
- **Constraints:** NOT NULL, UNIQUE, PRIMARY KEY, FOREIGN KEY, CHECK and DEFAULT; mention SQL-dialect variation.
- **Functional dependencies:** Determinant, full/partial/transitive dependency.
- **1NF:** Atomic values and removal of repeating groups.
- **2NF:** Remove partial dependency on composite candidate keys.
- **3NF:** Remove transitive dependency of non-key attributes.
- **BCNF [C3-ADVANCED]:** Stronger determinant condition.
- **Denormalisation:** Deliberate redundancy for performance, with consistency trade-offs.

## Module 4.5 — SQL language and commands
- **SQL fundamentals:** Declarative querying and relational data manipulation.
- **DDL:** CREATE, ALTER, DROP, TRUNCATE; schema/data effects and dialect-specific transaction behaviour.
- **DML:** INSERT, UPDATE, DELETE.
- **DQL/querying:** SELECT, projection, filtering, sorting, grouping and aggregation; SELECT is commonly labelled DQL pedagogically, not a universal formal ISO category.
- **DCL:** GRANT, REVOKE and privileges.
- **TCL:** COMMIT, ROLLBACK and SAVEPOINT; vendor differences.
- **Filters/sort:** WHERE, AND/OR/NOT, LIKE, IN, BETWEEN, IS NULL and ORDER BY.
- **Aggregates:** COUNT, SUM, AVG, MIN, MAX, GROUP BY and HAVING.
- **Subqueries:** Scalar, correlated and multi-row.
- **Set operations:** UNION, UNION ALL, INTERSECT, EXCEPT/MINUS depending on dialect.

## Module 4.6 — Joins, views and functions
- **Inner join:** Matching row combinations and join predicates.
- **Outer joins:** LEFT, RIGHT and FULL; unmatched rows and NULLs.
- **Cross/self join:** Cartesian combination and joining a table to itself.
- **Join result reasoning:** Duplicate rows, NULL handling and predicate placement.
- **Views:** Virtual table abstraction, security and update limitations.
- **SQL functions:** String, numeric, date/time, conversion, conditional and aggregate functions.
- **Window functions [C2-BRIDGE]:** OVER, PARTITION BY, ranking and analytic calculations.

## Module 4.7 — Database programming and transactions
- **Stored procedures:** Parameters, execution and reusable database-side logic.
- **User-defined functions:** Return values and procedure/function differences, subject to vendor rules.
- **Triggers:** Event-driven execution on insert/update/delete.
- **Cursors:** Row-by-row processing and why set-based SQL is often preferred.
- **Transactions:** Logical unit of work, boundaries and rollback.
- **Concurrency/isolation:** Locks, isolation levels, dirty read, non-repeatable read, phantom and lost update.
- **Deadlocks:** Circular wait, detection, prevention and recovery.

## Module 4.8 — ACID, CAP and distributed database concepts
- **Atomicity:** All-or-nothing transaction.
- **Consistency:** Preserve valid states and constraints.
- **Isolation:** Control interaction among concurrent transactions.
- **Durability:** Persist committed changes.
- **CAP theorem [OFFICIAL — basic]:** Consistency, availability and partition tolerance; explain the trade-off during a network partition, not an oversimplified “always choose two” slogan.
- **Replication and sharding:** Copies versus partitioned data, with their benefits/risks.
- **Eventual consistency [C2-BRIDGE]:** Convergence over time and its use cases.

## Module 4.9 — Database administration and optimisation
- **DBA lifecycle:** Provisioning, configuration, accounts, patching, monitoring, capacity and retirement.
- **Database security:** Authentication, roles, least privilege, encryption, auditing, masking and injection prevention.
- **Backup types:** Full, incremental, differential, logical, physical and snapshot.
- **Recovery:** Restore, point-in-time recovery, log replay and restore testing.
- **Indexes:** Purpose, storage overhead and write cost.
- **Index structures:** B-tree/B+ tree and hash indexes; clustered/non-clustered terminology varies by DBMS.
- **Query optimisation:** Parse, plan, execution plan, scan, join algorithm, statistics and cardinality.
- **Performance diagnosis:** Slow queries, missing indexes, locks, connections, cache and capacity.
- **Monitoring:** Latency, throughput, sessions, cache/buffer ratios, replication lag and growth.

**Standards:** ISO/IEC 9075 (SQL family), ODBC/JDBC connectivity, ER modelling, ACID and CAP. SQL syntax/behaviour must state the dialect where relevant.

# UNIT 5 — HARDWARE AND SOFTWARE LICENSES

**Outcome:** Understand software usage permissions and obligations, common licence families, hardware support contracts, lifecycle management and firmware boot concepts.

## Module 5.1 — Software licensing and intellectual-property foundations
- **Software ownership versus licence:** Copyright ownership versus permission to install, use, modify, copy or redistribute software.
- **Proprietary and open-source software:** Source availability, licence freedoms, restrictions, redistribution and support models.
- **Freeware, shareware, trialware and public domain:** Distinguish price, trial restrictions, copyright status and licence conditions; free of charge does not mean open source.
- **Commercial/subscription/perpetual licences:** Payment models, term, renewals, usage scope and entitlements.
- **EULA [OFFICIAL]:** End User License Agreement, acceptance, allowed use, restrictions, updates, warranty disclaimers and liability clauses at a basic educational level.
- **Copyright, patent and trademark [C3-ADVANCED]:** Different forms of intellectual-property protection relevant to software and technology.
- **Licence compliance:** Audit, attribution, notices, redistribution conditions, seat limits and third-party component obligations; not legal advice.

## Module 5.2 — Open-source licensing: GPL, MIT and Apache
- **Open-source principles:** Rights to use, inspect, modify and redistribute under licence terms.
- **Copyleft:** Reciprocal licensing and strong/weak copyleft awareness.
- **GNU GPL [OFFICIAL]:** Free-software approach, redistribution duties and corresponding-source obligations in relevant distribution settings.
- **MIT License [OFFICIAL]:** Permissive use and notice/disclaimer requirements.
- **Apache License 2.0 [OFFICIAL]:** Permissive reuse, notices, patent grant and termination concepts.
- **GPL versus MIT versus Apache:** Copyleft/permissive approach, obligations, attribution and patent terms.
- **Licence compatibility:** Why combining dependencies can create obligations and needs review.
- **SBOM/SPDX [C2-BRIDGE]:** Software Bill of Materials and SPDX identifiers as tools for component/licence visibility.

## Module 5.3 — Enterprise, cloud and EULA licensing
- **User/device/concurrent licences:** How rights are measured and controlled.
- **Volume/enterprise agreements:** Centralised software entitlements and compliance.
- **SaaS/cloud terms:** Subscription, usage limits, renewal, availability and data handling.
- **Licence management:** Inventory, procurement, audit, renewal and entitlement records.

## Module 5.4 — Hardware warranty and AMC
- **Warranty [OFFICIAL]:** Vendor assurance, term, covered defects, exclusions, repair/replacement and conditions.
- **AMC [OFFICIAL]:** Annual Maintenance Contract, preventive/corrective maintenance, service scope and renewal.
- **Warranty versus AMC:** Source of coverage, period, charge, scope and responsibility.
- **SLA [C3-ADVANCED]:** Response/resolution time, uptime, escalation and service credits.
- **Asset inventory:** Serial numbers, configuration, ownership, asset tags and maintenance record.

## Module 5.5 — Hardware lifecycle, BIOS and UEFI
- **Hardware lifecycle [OFFICIAL]:** Procurement, deployment, operation, maintenance, upgrade, end-of-support, decommissioning and secure disposal.
- **Firmware:** Embedded software controlling hardware initialisation and operation.
- **BIOS [OFFICIAL]:** Legacy Basic Input/Output System, POST, boot order and configuration.
- **UEFI [OFFICIAL]:** Unified Extensible Firmware Interface, boot manager, GPT support, firmware services and Secure Boot awareness.
- **BIOS versus UEFI:** Boot architecture, partitioning, interface, security and modern platform support.
- **Boot sequence:** Power-on, firmware initialisation, boot-device selection, bootloader and OS handoff.
- **TPM/Secure Boot [C2-BRIDGE]:** Hardware root of trust, measured boot and firmware-level protection.

# UNIT 6 — COMPUTER NETWORKS

**Outcome:** Explain how networked systems communicate; identify devices, layers, addressing, protocols, media and modern telecom/network developments.

## Module 6.1 — Network foundations, classifications and topologies
- **Network purpose/components:** Endpoints, links, interfaces, protocols, services and shared resources.
- **Network types [OFFICIAL]:** PAN, LAN, WLAN, CAN, MAN and WAN by scope and use.
- **Topologies [OFFICIAL]:** Bus, star, ring, mesh, tree and hybrid; physical versus logical topology.
- **Switching/communication [C3-ADVANCED]:** Circuit and packet switching; unicast, multicast and broadcast.
- **Performance measures:** Bandwidth, throughput, latency, jitter, loss and availability.

## Module 6.2 — Network devices
- **NIC [OFFICIAL]:** Network Interface Card, MAC address and endpoint attachment.
- **Hub [OFFICIAL]:** Repeater-based multiport forwarding and traditional shared collision domain.
- **Switch [OFFICIAL]:** Frame forwarding, MAC learning, ports and broadcast domains.
- **Router [OFFICIAL]:** Inter-network packet forwarding, routing table and IP boundary.
- **Modem [OFFICIAL]:** Modulation/demodulation and access-network role.
- **Repeater and bridge [OFFICIAL]:** Signal regeneration and Layer-2 segment connection.
- **Gateway [OFFICIAL]:** Protocol/service boundary; distinguish default gateway from generic gateway.
- **Firewall [OFFICIAL]:** Traffic policy enforcement; detailed security in Unit 9.
- **Wi-Fi access point [OFFICIAL]:** Wireless association and LAN bridging.
- **Device comparison:** Compare hub, switch, router, bridge, repeater, access point, modem, gateway and firewall by role/layer.

## Module 6.3 — Transmission media and data communication
- **Wired/wireless communication:** Guided versus unguided media, interference, mobility and reliability.
- **Twisted pair [OFFICIAL]:** UTP/STP, pairs, Ethernet use, categories and distance/performance considerations.
- **Coaxial cable [OFFICIAL]:** Conductor, dielectric, shielding and applications.
- **Optical fibre [OFFICIAL]:** Core/cladding, light transmission, single/multimode, attenuation and EMI immunity.
- **Wireless media:** Radio, microwave, infrared and satellite.
- **Transmission modes [C3-ADVANCED]:** Simplex, half-duplex, full-duplex; serial/parallel awareness.
- **Signal and bandwidth concepts:** Frequency, amplitude, wavelength, bit rate and channel capacity.
- **Error detection [C2-BRIDGE]:** Parity, checksum, CRC, retransmission and forward-error correction.

## Module 6.4 — OSI and TCP/IP models
- **Layering and encapsulation:** Why layers exist; encapsulation/decapsulation.
- **OSI seven layers [OFFICIAL]:** Physical, Data Link, Network, Transport, Session, Presentation and Application; purpose and examples.
- **TCP/IP model:** Link, Internet, Transport and Application layers; alternative naming.
- **OSI versus TCP/IP:** Layer mapping, history and protocol placement.
- **Protocol data units:** Bits, frames, packets/datagrams and segments.
- **Addressing:** MAC, IP, port and application identifiers.

## Module 6.5 — IP addressing and Internet basics
- **IPv4:** 32-bit address, dotted-decimal notation, network/host portions and public/private addressing.
- **Subnetting/CIDR [C3-ADVANCED]:** Prefix length, mask, network address, host range and simple subnet calculations.
- **Special IPv4 ranges:** Loopback, private, link-local, multicast and broadcast.
- **IPv6 [OFFICIAL]:** 128-bit notation, hexadecimal compression, address types and motivation.
- **IPv4 versus IPv6:** Address size, notation, configuration and header-level differences.
- **NAT/PAT:** Address and port translation in common networks.
- **Internet architecture:** ISP, backbone, peering, routing and autonomous-system concepts.

## Module 6.6 — Protocols and network services
- **TCP:** Connection-oriented transport, sequencing, reliability, flow and congestion control.
- **UDP:** Connectionless datagrams, low overhead and application-managed reliability.
- **TCP versus UDP:** Reliability, ordering, overhead, latency and use cases.
- **DNS [OFFICIAL]:** Resolver, recursive/authoritative servers, records and caching.
- **DHCP [OFFICIAL]:** Dynamic address assignment, leases and DORA sequence.
- **NAT [OFFICIAL]:** Address translation and common deployment patterns.
- **VLAN [OFFICIAL]:** Logical Layer-2 segmentation, access/trunk concepts and broadcast separation.
- **QoS [OFFICIAL — basic]:** Classification, prioritisation, delay, jitter and packet loss.
- **Application protocols:** HTTP/HTTPS, FTP/SFTP, SMTP, POP3, IMAP, SSH, SNMP and NTP by purpose/layer.
- **Well-known ports [C3-ADVANCED]:** Memorise only high-yield ports from IANA or authoritative vendor sources; keep the list dated.

## Module 6.7 — Internet and web services
- **Internet/intranet/extranet [OFFICIAL]:** Access, audience and organisational use.
- **Web browser [OFFICIAL]:** Rendering engine, JavaScript engine, cache, cookies, extensions and sandbox.
- **Web server [OFFICIAL]:** Static/dynamic content, request handling, reverse proxy and hosting.
- **Email [OFFICIAL]:** SMTP, POP3, IMAP, client/server flow and MX-record awareness.
- **VPN [OFFICIAL — introduction]:** Encrypted tunnel, remote/site-to-site access and endpoint-security limits.
- **CDN/proxy [C2-BRIDGE]:** Edge caching, forward proxy and reverse proxy.

## Module 6.8 — Cellular technologies and wireless standards
- **Cellular architecture:** Cells, base stations, core network, handover, SIM/eSIM and spectrum.
- **GSM [OFFICIAL]:** 2G family, SIM identity and circuit-switched voice/data evolution.
- **CDMA [OFFICIAL]:** Code-division multiple access and comparison with GSM-era access methods.
- **3G [OFFICIAL]:** Mobile broadband evolution and IMT-2000 context.
- **4G/LTE [OFFICIAL]:** Packet-switched broadband and all-IP service direction.
- **5G [OFFICIAL]:** 5G NR, enhanced mobile broadband, massive machine-type communications and ultra-reliable low-latency use cases.
- **Wi-Fi/IEEE 802.11 [OFFICIAL]:** Standards family, bands and generations; verify latest released standards at note generation.
- **Bluetooth/BLE/NFC/RFID [C3-ADVANCED]:** Short-range connectivity and identification use cases.
- **Wireless security:** WPA2/WPA3 awareness and cross-reference to Unit 9.

## Module 6.9 — Emerging networking: IoT, SDN, virtualisation and 6G
- **IoT networking [OFFICIAL]:** Devices, gateways, protocols and constrained connectivity; cross-reference Unit 12.
- **SDN [OFFICIAL]:** Separation of control/data planes, controller and programmability.
- **NFV [C3-ADVANCED]:** Software-based network functions on general-purpose infrastructure.
- **Network virtualisation [OFFICIAL]:** Virtual switches, overlays, VLANs and logical segmentation.
- **5G core/network slicing [C2-BRIDGE]:** Service-based architecture and logically separated network slices.
- **6G/IMT-2030 [C2-BRIDGE]:** Evolving ITU framework and research/standardisation; do not describe future standards as deployed products.
- **Satellite/non-terrestrial networks [C2-BRIDGE]:** Satellite broadband and terrestrial integration.

**Standards bodies:** ITU/ITU-R, 3GPP, IEEE 802, IETF, ETSI and Wi-Fi Alliance have distinct mandates. Do not treat all as equivalent standards authorities.

# UNIT 7 — DATA ANALYTICS

**Outcome:** Classify and prepare data, select analytics approaches, understand statistics, warehouses, OLAP, mining, BI/DSS/MIS, Big Data and governance.

## Module 7.1 — Data foundations and lifecycle
- **Data/information/knowledge:** Raw observations, processed information and decision-support insight.
- **Structured data [OFFICIAL]:** Fixed-schema rows/columns such as relational tables.
- **Semi-structured data [OFFICIAL]:** Flexible organisation using tags/keys/metadata, e.g. JSON/XML/logs.
- **Unstructured data [OFFICIAL]:** Text, images, audio, video and documents.
- **Data-quality dimensions:** Accuracy, completeness, consistency, timeliness, validity, uniqueness and relevance.
- **Metadata/lineage:** Data about data, origin, transformations and traceability.
- **Data lifecycle:** Collection, ingestion, storage, preparation, analysis, sharing, retention, archival and deletion.

## Module 7.2 — Analytics lifecycle
- **Problem definition:** Convert a policy/service question into an analytical objective and measurable outcome.
- **Data acquisition:** Surveys, transactions, sensors, public datasets, logs and APIs.
- **Cleaning/preparation:** Missing values, duplicates, outliers, type correction and standardisation.
- **Exploration:** Profiling, summaries, distribution and visual inspection.
- **Modelling/analysis:** Select method based on data and question.
- **Evaluation/communication:** Findings, uncertainty, limitations and stakeholder communication.
- **Deployment/monitoring:** Operational use, drift and data-quality checks.

## Module 7.3 — Analytics categories and basic statistics
- **Descriptive analytics [OFFICIAL]:** What happened — summaries, dashboards and historical reports.
- **Diagnostic analytics [OFFICIAL]:** Why it happened — segmentation, drill-down and relationships.
- **Predictive analytics [OFFICIAL — basic]:** Estimate likely outcomes; prediction is not certainty.
- **Prescriptive analytics [OFFICIAL — basic]:** Recommend actions using objectives, constraints and predictions.
- **Mean/median/mode:** Central tendency and sensitivity to outliers.
- **Range/variance/standard deviation:** Spread and variability with simple calculations.
- **Percentiles/quartiles [C3-ADVANCED]:** Relative position and distribution.
- **Correlation versus causation:** Association, confounding and causal caution.
- **Sampling/bias [C2-BRIDGE]:** Population, sample, sampling and selection bias.

## Module 7.4 — Data warehousing and OLAP
- **Data warehouse [OFFICIAL]:** Integrated historical data for reporting and analysis.
- **Operational DB versus warehouse:** Workload, update pattern, history, schema and optimisation goal.
- **OLTP [OFFICIAL]:** Transactional workloads, short reads/writes and concurrency.
- **OLAP [OFFICIAL]:** Analytical queries, aggregation and multidimensional analysis.
- **Data cube [OFFICIAL]:** Dimensions, measures and aggregation.
- **OLAP operations [C3-ADVANCED]:** Roll-up, drill-down, slice, dice and pivot.
- **ETL versus ELT [OFFICIAL]:** Extract-transform-load versus extract-load-transform; transformation location and cloud context.
- **Staging/marts:** Staging area, enterprise warehouse and subject-oriented data mart.

## Module 7.5 — Warehouse schema models
- **Fact/dimension tables:** Measures, attributes, grain and keys.
- **Star schema [OFFICIAL]:** Fact table connected to denormalised dimensions.
- **Snowflake schema [OFFICIAL]:** Normalised dimension hierarchy and trade-offs.
- **Fact constellation [OFFICIAL]:** Multiple fact tables sharing dimensions.
- **Schema comparison:** Joins, redundancy, usability, storage and query performance.
- **Slowly Changing Dimensions [C2-BRIDGE]:** Retaining historical dimension values.

## Module 7.6 — Data mining
- **Data mining purpose:** Discover patterns, relationships and structures.
- **Classification:** Assign records to predefined labels.
- **Clustering:** Group similar records without predefined labels.
- **Association rules:** Co-occurrence; support, confidence and lift.
- **Regression:** Estimate numeric outcomes; distinguish from classification.
- **Anomaly detection:** Identify unusual records for fraud/security/quality analysis.
- **Text mining/sentiment [C2-BRIDGE]:** Pattern extraction from text.
- **Ethics/privacy:** Bias, re-identification, purpose limitation and inappropriate inference.

## Module 7.7 — BI, DSS and MIS
- **Business Intelligence [OFFICIAL]:** Integrate, analyse and present data for decisions.
- **MIS [OFFICIAL]:** Structured management/operational reports.
- **DSS [OFFICIAL]:** Interactive support for semi-structured decisions.
- **BI versus MIS versus DSS:** Purpose, users, data, output and decision complexity.
- **Dashboards/KPIs:** Indicators, thresholds, filters, drill-down and misleading metrics.
- **Data-driven governance:** Evidence-based service planning and evaluation.

## Module 7.8 — Big Data, lakes, visualisation and governance
- **5Vs [OFFICIAL]:** Volume, velocity, variety, veracity and value; acknowledge alternative V-lists.
- **Distributed processing [C3-ADVANCED]:** Partitioning, parallelism, batch and stream processing.
- **Data lake [OFFICIAL]:** Raw/varied data storage and the need for cataloguing/governance.
- **Lake versus warehouse:** Structure, processing, users and workload.
- **Lakehouse [C2-BRIDGE]:** Combining lake flexibility with warehouse management/transaction features.
- **Visualisation [OFFICIAL]:** Chart selection, labels, scales, dashboards and misleading representation.
- **Data governance [OFFICIAL — basic]:** Ownership, stewardship, quality, definitions, access, privacy, retention and accountability.
- **Open data/e-Governance:** Public data, reuse and privacy safeguards; cross-reference Unit 10.

# UNIT 8 — DATA CENTRE

**Outcome:** Understand compute/storage/network facilities, resiliency, backup, virtualisation, cloud models, government cloud, sovereignty and operational trends.

## Module 8.1 — Data-centre fundamentals and facility architecture
- **Purpose:** Central facilities for compute, storage, network, applications and digital services.
- **Facility components:** Racks, servers, storage, switches, cabling, power, cooling, fire suppression and physical security.
- **Server types/roles:** Rack, tower, blade; web, application, database, file and virtualisation hosts.
- **Power infrastructure:** Utility, UPS, generators, PDUs and redundancy.
- **Cooling/environment:** HVAC, hot/cold aisles, airflow, temperature and humidity.
- **Availability classifications [C2-BRIDGE]:** Redundancy/tier concepts; verify current standard and do not overstate tier requirements.
- **Physical security:** Access zones, visitor controls, CCTV, environmental alerts and operating procedures.

## Module 8.2 — Storage concepts and storage technologies
- **Storage hierarchy:** Cache, RAM, SSD, HDD, optical and archival media by speed/cost/capacity/volatility.
- **DAS [OFFICIAL]:** Direct-Attached Storage and host-local access.
- **NAS [OFFICIAL]:** Network-Attached Storage and file-level sharing.
- **SAN [OFFICIAL]:** Storage Area Network and block-level access.
- **DAS/NAS/SAN comparison:** Access model, connectivity, scale, use case, cost and administration.
- **Network storage types [OFFICIAL]:** File, block and object storage; common use cases.
- **RAID [C3-ADVANCED]:** Striping, mirroring, parity and common levels; redundancy is not backup.
- **Storage protocols [C2-BRIDGE]:** Fibre Channel, iSCSI, NFS, SMB and NVMe-oF at purpose level.

## Module 8.3 — Backup, recovery and lifecycle
- **Backup versus replication:** Separate recovery copy versus continuously propagated copy; replication may also propagate corruption/deletion.
- **Backup types:** Full, incremental, differential, snapshot and application-consistent.
- **Backup strategy:** 3-2-1 concept, offsite/immutable copies, retention and restore testing.
- **Recovery:** Restore, point-in-time recovery and data-integrity validation.
- **Data lifecycle [OFFICIAL]:** Creation, active use, retention, archival, legal hold and secure deletion.
- **Storage performance:** IOPS, latency, throughput, capacity and workload profile.

## Module 8.4 — High availability, fault tolerance and continuity
- **HA [OFFICIAL]:** Minimise downtime through redundancy, failover and monitoring.
- **Fault tolerance [OFFICIAL]:** Continue operation despite component failure; distinguish from recovery after outage.
- **Redundancy/failover:** Active-active, active-passive, clusters and single points of failure.
- **BCP [OFFICIAL]:** Keep critical business functions operating during disruption.
- **DR [OFFICIAL]:** Restore IT systems/data after major disruption.
- **RPO [OFFICIAL]:** Maximum tolerable data-loss window.
- **RTO [OFFICIAL]:** Target time to restore service.
- **RPO versus RTO:** Data-loss tolerance versus downtime tolerance; use numerical scenarios.
- **BIA/DR testing [C3-ADVANCED]:** Business impact analysis, recovery tier, tabletop and failover tests.

## Module 8.5 — Virtualisation and hypervisors
- **Virtualisation [OFFICIAL]:** Abstract physical resources into logical compute/storage/network resources.
- **Server virtualisation:** Multiple VMs share physical hardware.
- **VM anatomy:** Guest OS, vCPU, memory, virtual disk, virtual NIC, image and snapshot.
- **Type 1/Type 2 hypervisors:** Bare-metal versus hosted hypervisor architecture.
- **Resource virtualisation:** CPU, memory, I/O, overcommitment and allocation.
- **Storage virtualisation:** Logical pools, volumes and provisioning.
- **Network virtualisation:** Virtual switches, NICs, VLANs and overlays.
- **Benefits/limitations:** Consolidation, isolation, portability, utilisation, cost and performance overhead.
- **VM versus container [C3-ADVANCED]:** Guest OS versus process isolation on shared host kernel.

## Module 8.6 — Cloud computing
- **Cloud fundamentals:** On-demand shared configurable resources, elasticity, measured service and network access.
- **IaaS:** Provider infrastructure; customer manages OS and application.
- **PaaS:** Provider-managed runtime/platform.
- **SaaS:** Complete software service to users.
- **Public cloud:** Provider-operated shared infrastructure with tenant separation.
- **Private cloud:** Dedicated organisation cloud; may be on-prem or hosted.
- **Hybrid cloud:** Integrated private/on-prem and public cloud environment.
- **Multi-cloud:** More than one provider; not synonymous with hybrid.
- **Shared responsibility:** Security duties shift with service model.
- **Benefits/challenges:** Elasticity and agility versus lock-in, compliance, security, latency, outage and cost governance.

## Module 8.7 — Government cloud, MeghRaj and data sovereignty
- **GCC [OFFICIAL]:** Shared government-focused cloud infrastructure/services and common controls.
- **MeghRaj/GI Cloud [OFFICIAL]:** Government of India cloud initiative to accelerate e-Governance hosting and shared infrastructure; verify current service catalogue/status.
- **Government cloud delivery:** Hosting, networks, identity, security, backup, monitoring and service governance.
- **Data sovereignty [OFFICIAL]:** Relationship between data, jurisdiction, location, control and legal access.
- **Data residency versus sovereignty:** Physical location versus wider legal/jurisdictional control.
- **Assurance [C2-BRIDGE]:** Accreditation, audit, encryption, incident response and shared responsibility.

## Module 8.8 — Cloud platforms and infrastructure technologies
- **AWS awareness:** Compute, storage, networking, identity and managed services by purpose.
- **Azure awareness:** Virtual machines, app hosting, storage, networking, identity and management.
- **GCP awareness:** Compute, object storage, networking, data and AI services.
- **OpenStack:** Open-source cloud infrastructure; compute/storage/network service roles.
- **VMware:** Enterprise virtualisation/software-defined infrastructure; verify current product branding and ownership.
- **Provider comparison:** Service models, ecosystem, governance, portability, lock-in and price model.
- **Cloud-native operations [C2-BRIDGE]:** Orchestration, autoscaling, infrastructure automation and policy.

## Module 8.9 — Emerging data-centre trends
- **Edge computing [OFFICIAL]:** Processing near users/data sources to reduce latency, bandwidth and central dependency.
- **Green data centres [OFFICIAL]:** Energy, renewable power, cooling, water and utilisation efficiency.
- **PUE/WUE [C3-ADVANCED]:** Power Usage Effectiveness and Water Usage Effectiveness; explain formula boundaries correctly.
- **AI in operations [OFFICIAL — overview]:** Predictive maintenance, anomaly detection, workload/cooling/power optimisation.
- **AI infrastructure [C2-BRIDGE]:** Accelerators, HBM, high-speed interconnect, power and cooling density.
- **SDDC [OFFICIAL]:** Software-based control/abstraction of compute, storage and networking.
- **Monitoring:** Metrics/logs/alerts; Prometheus/Grafana as examples only if correctly scoped.
- **Containers/orchestration [C2-BRIDGE]:** Kubernetes, scheduling and resilience awareness.
- **Sustainability debate:** Electricity, water, cooling, grid capacity and lifecycle impact of AI workloads.

# UNIT 9 — CYBER SECURITY AND NETWORK SECURITY

**Outcome:** Identify security objectives, risks and attack patterns; distinguish controls; understand operations and incident response; recognise Indian institutions, laws and international frameworks; reason defensively about secure systems.

## Module 9.1 — Security foundations and risk
- **Cybersecurity versus information security:** Assets, systems, identities, information and security objectives.
- **CIA triad [OFFICIAL]:** Confidentiality, integrity and availability with practical examples.
- **Additional properties:** Authenticity, accountability, non-repudiation, privacy and resilience.
- **Asset/threat/vulnerability/risk [OFFICIAL]:** Distinguish the concepts and how an exploitable weakness creates risk.
- **Risk assessment:** Likelihood, impact, inherent/residual risk, treatment and acceptance.
- **Security controls:** Administrative, technical, physical; preventive, detective, corrective and deterrent.
- **Defence in depth:** Layered safeguards and why one control cannot eliminate risk.

## Module 9.2 — Cyber threats and attacks
- **Malware [OFFICIAL]:** Virus, worm, Trojan, spyware, rootkit and bot malware.
- **Ransomware [OFFICIAL]:** Disruption, encryption/extortion and defensive preparation; no operational attacker instructions.
- **Phishing [OFFICIAL]:** Deceptive messages, fake sites and credential theft; spear phishing and whaling awareness.
- **Social engineering [OFFICIAL]:** Pretexting, impersonation, baiting, urgency and manipulation.
- **Botnets [OFFICIAL]:** Compromised devices under coordinated control.
- **DDoS [OFFICIAL]:** Distributed resource/traffic exhaustion and defensive mitigation.
- **Password attacks [OFFICIAL]:** Brute force, dictionary, credential stuffing and password spraying; defensive controls.
- **Insider threats [C3-ADVANCED]:** Malicious, negligent and compromised insiders.
- **Supply-chain attacks [C3-ADVANCED]:** Dependencies, vendor/update channels and build pipeline exposure.
- **AI-enabled threats [C2-BRIDGE]:** Deepfake impersonation, phishing automation and synthetic disinformation.

## Module 9.3 — Cryptography, hashing and PKI
- **Cryptography fundamentals:** Plaintext, ciphertext, key, algorithm, encryption and decryption.
- **Symmetric encryption:** Shared key, efficiency and key-distribution challenge; AES as an example.
- **Asymmetric encryption:** Public/private key pairs, key exchange and digital signatures.
- **Hashing [OFFICIAL]:** One-way digest and integrity; compare with reversible encryption.
- **MAC/HMAC [C3-ADVANCED]:** Message authentication and integrity.
- **Digital signatures:** Signing/verification, integrity, authenticity and non-repudiation caveats.
- **PKI [OFFICIAL]:** CA, RA, certificate, trust chain, revocation and lifecycle.
- **Digital certificates [OFFICIAL]:** Subject, issuer, public key, validity, serial number, extensions and signature.
- **TLS:** Certificate validation and secure-session establishment.
- **Post-quantum cryptography [C2-BRIDGE]:** Why future quantum capability motivates migration to quantum-resistant algorithms.

## Module 9.4 — Identity and access management
- **IAM/IDAM [OFFICIAL]:** Digital identity, credential and entitlement lifecycle.
- **Authentication [OFFICIAL]:** Knowledge, possession and inherence factor categories.
- **Authorisation [OFFICIAL]:** Permission decisions after identity verification.
- **MFA/2FA [OFFICIAL]:** Multiple independent factors; 2FA is a specific form of MFA.
- **Access-control models:** DAC, MAC, RBAC and ABAC.
- **Least privilege/separation of duties:** Minimum required access and conflicting-role safeguards.
- **Privileged Access Management [C2-BRIDGE]:** Control of administrator accounts, secrets and elevated sessions.
- **Federation/SSO [C2-BRIDGE]:** SAML/OIDC and cross-domain identity; cross-reference Unit 3.

## Module 9.5 — Network and endpoint security
- **Firewall [OFFICIAL]:** Stateless/stateful/application-aware filtering and policy enforcement.
- **IDS/IPS [OFFICIAL]:** Alerting/detection versus inline prevention; signature/anomaly approaches.
- **VPN [OFFICIAL]:** Encrypted tunnels, remote/site-to-site use and endpoint trust.
- **Segmentation:** VLANs, subnets and zones to limit lateral movement.
- **Endpoint security [OFFICIAL]:** Anti-malware, EDR, host firewall, patching and device posture.
- **Wi-Fi security [OFFICIAL]:** WPA2/WPA3, authentication, encryption, rogue access points and secure configuration.
- **Zero Trust [OFFICIAL]:** Explicit verification, least privilege, continuous evaluation and assumed breach.
- **Secure remote access:** MFA, device compliance, VPN/ZTNA and logging.
- **Email/web security:** Filtering, attachment/link protection, domain authentication awareness and safe browsing.

## Module 9.6 — SOC, SIEM and security operations
- **SOC [OFFICIAL]:** Monitoring, detection, triage, escalation and response.
- **SIEM [OFFICIAL]:** Log aggregation, correlation, alerts and investigation.
- **Logs/telemetry:** System, network, application, authentication and security events.
- **Detection engineering [C2-BRIDGE]:** Indicators, rules, use cases, false positives and tuning.
- **Security KPIs [OFFICIAL]:** Mean time to detect/respond, patch compliance, incident trends and control effectiveness; explain metric limitations.
- **Threat intelligence:** Indicators, tactics/techniques, context and confidence.
- **Vulnerability management:** Asset discovery, scanning, severity, prioritisation, remediation and retest.

## Module 9.7 — Incident response and digital forensics
- **Event versus incident:** Security event, incident, severity and impact.
- **Incident-response lifecycle [OFFICIAL]:** Preparation, detection/analysis, containment, eradication, recovery and lessons learned.
- **Evidence preservation:** Chain of custody, integrity, time records and evidence handling.
- **Digital forensics [OFFICIAL]:** Acquisition, preservation, examination, analysis and reporting.
- **Vulnerability assessment [OFFICIAL]:** Systematic identification and risk ranking.
- **VAPT [OFFICIAL]:** Authorised testing scope, rules of engagement, validation and reporting.
- **Ethical hacking [OFFICIAL — basic]:** Permission, scope, legal boundaries and responsible disclosure.
- **Continuity/recovery:** Cross-reference Unit 8 BCP/DR/RPO/RTO.

## Module 9.8 — Indian cyber-security governance bodies
- **CERT-In [OFFICIAL]:** National cyber incident-response organisation, advisories and coordination; verify latest directions and mandate.
- **NIC-CERT [OFFICIAL]:** Cybersecurity response/support for NIC and government infrastructure.
- **NCCC [OFFICIAL]:** National cyber situational awareness/coordination role; verify exact current official description.
- **NCIIPC [OFFICIAL]:** Protection of Critical Information Infrastructure.
- **Cyber Swachhta Kendra [OFFICIAL]:** Botnet/malware cleaning and citizen awareness.
- **I4C [OFFICIAL]:** Indian Cyber Crime Coordination Centre and cybercrime coordination/reporting ecosystem.
- **Cyber Surakshit Bharat [OFFICIAL]:** Cybersecurity capacity-building for government officials.
- **National/international frameworks:** NIST CSF, ISO/IEC 27001, CIS Controls and relevant national frameworks; distinguish framework from statute.
- **Critical Information Infrastructure:** Why energy, finance, transport, telecom and government systems need enhanced protection.

## Module 9.9 — Cyber laws, privacy and compliance
- **Information Technology Act, 2000 [OFFICIAL]:** Electronic records/signatures, cyber offences and intermediary-related provisions; verify amendments/current legal position.
- **DPDP Act, 2023 [OFFICIAL]:** Personal data, Data Principal, Data Fiduciary, consent, rights, obligations, safeguards and Data Protection Board.
- **DPDP Rules, 2025 [CURRENT]:** Notification and phased commencement; never assume all provisions applied from notification day.
- **National Cyber Security Policy:** Purpose and broad pillars; verify whether later instruments supplement it.
- **International frameworks:** Distinguish voluntary frameworks, standards, treaties and national laws.
- **Privacy principles:** Purpose limitation, minimisation, transparency, consent, retention, security and accountability.
- **Cross-border data/jurisdiction [C2-BRIDGE]:** Data sovereignty, international cooperation and lawful access.

## Module 9.10 — Data-centre security, OWASP, secure coding and awareness
- **Data-centre access:** Identity, physical access, privileged access and environmental controls.
- **Encryption:** Data at rest, in transit and key management.
- **Network security fundamentals:** Segmentation, firewalling, IDS/IPS and secure administration.
- **Zero Trust Architecture [OFFICIAL — overview]:** Identity/device context, policy enforcement and continuous access evaluation.
- **Monitoring/logging/auditing [OFFICIAL]:** Event records, retention, integrity, accountability and audit trails.
- **OWASP Top 10 [OFFICIAL]:** Awareness of major web application risks; use the latest released edition and retain version context.
- **Secure coding [OFFICIAL]:** Parameterised queries, validation, output encoding, secrets, safe error handling and dependency hygiene.
- **Security awareness lifecycle [OFFICIAL]:** Plan, train, reinforce, measure and improve.
- **Digital certificates and PKI:** Cross-reference Module 9.3.
- **Secure software supply chain [C2-BRIDGE]:** SBOM, signed releases, provenance and dependency review.

# UNIT 10 — E-GOVERNANCE

**Outcome:** Explain how digital systems improve public administration, service delivery, interoperability, citizen access, transparency, accountability and inclusion.

## Module 10.1 — e-Governance foundations and good governance
- **Governance/e-Government/e-Governance:** Distinguish automation of government tasks from broader digitally enabled governance transformation.
- **Objectives and benefits [OFFICIAL]:** Efficiency, transparency, accountability, access, participation, service quality and lower transaction friction.
- **Good-governance principles [OFFICIAL]:** Participation, rule of law, transparency, responsiveness, consensus, equity, effectiveness and accountability.
- **Digital transformation [OFFICIAL]:** Process redesign, service integration, data use and organisational change.
- **Maturity models [C3-ADVANCED]:** Information, interaction, transaction and integrated service stages; identify the source framework before naming it.
- **Service-delivery lifecycle:** Discover, apply, verify, pay, approve, deliver, track, grieve and feedback.

## Module 10.2 — e-Governance models
- **G2C [OFFICIAL]:** Government-to-Citizen certificates, benefits, information and applications.
- **G2B [OFFICIAL]:** Government-to-Business registration, licence, tax and procurement services.
- **G2G [OFFICIAL]:** Inter-departmental data exchange and coordination.
- **G2E [OFFICIAL]:** Government-to-Employee HR, payroll, leave and internal services.
- **B2C [OFFICIAL]:** Business-to-Consumer; distinguish from government interaction models.
- **Model comparison:** Identify participants, direction and example.

## Module 10.3 — Digital platforms and interoperability
- **Digital government architecture:** Portals, service layers, registries, departmental apps, infrastructure and data exchange.
- **APIs/API gateway [OFFICIAL — basic]:** Endpoint, contract, authentication, routing, throttling and integration.
- **EDI [OFFICIAL]:** Structured computer-to-computer exchange of documents.
- **Technical interoperability:** Compatible protocols, interfaces and formats.
- **Semantic interoperability:** Common meaning, metadata, terminology and code sets.
- **Organisational/legal interoperability:** Process alignment, roles, policy and agreements.
- **Data exchange/integration:** API, messaging, file exchange, registries and data-sharing agreement.
- **Collaborative platforms [OFFICIAL — overview]:** Shared workflow, documents and interdepartmental coordination.
- **Open standards/APIs:** Published, governed interfaces for reusable services.

## Module 10.4 — Online service delivery and grievance redressal
- **Citizen portals:** Service catalogue, registration, application workflow, status and digital delivery.
- **Digital identity/verification:** Identity proofing, authentication and eligibility, with privacy safeguards.
- **Payment/receipt:** Fee collection, reconciliation and audit trail.
- **Workflow/case management:** Routing, approvals, service-level timelines and escalation.
- **Grievance redressal [OFFICIAL]:** Registration, acknowledgement, assignment, resolution, appeal and feedback.
- **Service measures:** Turnaround time, backlog, resolution and satisfaction.
- **Assisted channels:** Portal, mobile, kiosk, CSC/Jan Seva Kendra and supported service modes.

## Module 10.5 — IT governance and service management
- **IT governance [OFFICIAL]:** Decision rights, accountability, alignment, value, risk and performance.
- **IT service management [C3-ADVANCED]:** Service catalogue, incident, problem, change, configuration and service-level management.
- **COBIT 2019 [OFFICIAL — overview]:** Enterprise governance/management objectives and alignment of IT with organisational goals.
- **Governance versus management:** Direct/monitor versus plan/build/run/monitor.
- **Government IT/ITeS policy context:** Policy impacts on procurement, inclusion, security, service and infrastructure.

## Module 10.6 — Smart governance and digital public services
- **Smart cities/villages [OFFICIAL]:** ICT-supported urban/rural service coordination and infrastructure.
- **DPI [OFFICIAL]:** Reusable digital building blocks such as identity, payments and data exchange; not merely one app or portal.
- **e-Health [OFFICIAL]:** Digital records, telemedicine, access, interoperability and privacy.
- **e-Education [OFFICIAL]:** Learning platforms, content, assessment and access.
- **e-Employment [OFFICIAL]:** Job matching, employment services and skill records.
- **e-Agriculture [OFFICIAL]:** Farmer advisory, schemes, land/market data and delivery.
- **GIS [OFFICIAL]:** Spatial data, mapping and location-based planning.
- **Citizen-centric design [OFFICIAL]:** Life-event service, simplified forms, multilingual access and burden reduction.

## Module 10.7 — Digital India, payments, identity and digital documents
- **Digital India [OFFICIAL]:** Broad vision/pillars; verify exact current programme structure.
- **UPI [OFFICIAL]:** Interoperable instant payments, transaction flow and ecosystem participants.
- **AePS [OFFICIAL]:** Aadhaar Enabled Payment System and assisted banking; authentication/consent safeguards.
- **NETC [OFFICIAL]:** National Electronic Toll Collection and interoperable tolling.
- **Aadhaar [OFFICIAL — overview]:** Identity/authentication ecosystem; not proof of citizenship.
- **DigiLocker [OFFICIAL]:** Issue, access and verify digital documents/credentials.
- **Entity Locker [OFFICIAL]:** Organisational document repository concept; distinguish from individual DigiLocker.
- **eSign [OFFICIAL]:** Remote electronic signing workflow and identity-backed trust.
- **Digital signatures [OFFICIAL — overview]:** Cryptographic verification; not a scanned handwritten signature.
- **Digital libraries/DPI:** Digital collections and shared infrastructure.

## Module 10.8 — Open data, privacy, accessibility and inclusion
- **OGD [OFFICIAL]:** Public datasets, metadata, discovery and reuse.
- **Open data versus personal data:** Openness does not override privacy/confidentiality or lawful restrictions.
- **Privacy/data protection [OFFICIAL — basic]:** Consent, purpose, minimisation, security, retention and accountability.
- **Accessibility [OFFICIAL]:** Disability-inclusive design, accessible documents/forms and assistive technologies.
- **Digital divide:** Device, access, affordability, connectivity, language, literacy and geography.
- **Inclusive design:** Multilingual, low-bandwidth, assisted and human-supported channels.
- **Anonymisation/pseudonymisation [C2-BRIDGE]:** Re-identification risk and PET connections.

## Module 10.9 — IndEA, MDDS, Open API Policy and ServicePlus
- **Enterprise architecture:** Business, data, application and technology views.
- **IndEA [OFFICIAL]:** Reference architecture to support integrated/interoperable government services; consult official current documents.
- **MDDS [OFFICIAL]:** Metadata and data standards for consistent definitions and exchange.
- **Open API Policy [OFFICIAL]:** Governed release/reuse of public APIs.
- **ServicePlus [OFFICIAL — overview]:** Government service-delivery workflow platform; verify current feature/status.
- **Interoperability case study:** Trace identity, application, data verification, payment, approval and delivery across departments.

# UNIT 11 — GENERAL AWARENESS OF IT/ITES INITIATIVES BY GUJARAT STATE AND CENTRAL GOVERNMENTS

**Outcome:** For every named initiative know its full name, owner/agency, target user, purpose, service, technology role, central/state status and latest verified condition. This unit is fact-intensive and requires official-source refresh.

## Module 11.1 — National e-Governance institutional architecture
- **NeGP [OFFICIAL]:** National e-Governance Plan and its role in expanding public digital services/shared infrastructure.
- **Mission Mode Projects [OFFICIAL]:** Domain-specific e-Governance projects; know sector and function.
- **e-Kranti [OFFICIAL]:** Next-generation e-Governance programme orientation and digital service delivery.
- **NeGD [OFFICIAL]:** National e-Governance Division and programme/platform support role; verify its present organisational placement.
- **MeitY [OFFICIAL]:** Ministry policy/programme role across IT, electronics and digital governance.
- **Centre-state coordination:** Common frameworks, state implementation agencies and service centres.

## Module 11.2 — National digital platforms and initiatives
- **Digital India:** Vision and broad pillars.
- **UMANG:** Unified mobile access to multiple government services.
- **DigiLocker:** Issuance, storage, retrieval and verification of digital documents.
- **Aadhaar:** Identity infrastructure and authentication applications; not citizenship proof.
- **eSign:** Remote electronic signing and identity-backed service.
- **API Setu:** Government API discovery/reuse/integration; check current catalogue.
- **BharatNet:** Rural broadband/backhaul infrastructure.
- **ONDC:** Open Network for Digital Commerce and interoperable network approach; distinguish from a single marketplace.
- **MeghRaj/GI Cloud:** Government cloud initiative and public application hosting.
- **DPI ecosystem:** Identity, payment, data exchange and service-delivery layers.

## Module 11.3 — Gujarat digital governance portals and programmes
- **Digital Gujarat Portal:** Citizen-facing entry point; classify certificate/application/benefit/tracking services from current portal evidence.
- **eGram Vishwagram:** Village connectivity and assisted e-Governance service delivery; verify current programme structure.
- **IFMS:** Expand the exact official name from the department source; do not guess based on acronym.
- **SWAGAT:** State Wide Attention on Grievances by Application of Technology; grievance redressal and escalation role.
- **AnyROR:** Online land-record information; distinguish record viewing from legally completing mutation/transaction.
- **eOlakh:** Verify exact current description, department and role; do not infer from the name.
- **eSarkar:** Verify Gujarat-specific implementation and official workflow/e-office purpose.
- **GSWAN:** Gujarat State Wide Area Network; government connectivity and departmental communication.
- **Gujarat State Data Centre:** Hosting, compute/storage/network/security services and public application support.
- **RoW Gujarat Portal:** Right-of-Way permissions for telecom/fibre/utility infrastructure; verify current process.
- **Jan Seva Kendra:** Assisted citizen service access and delivery.
- **iKhedut:** Gujarat agriculture scheme/application ecosystem and farmer services.
- **Portal comparison table:** Portal → department/owner → user group → service purpose → workflow → official source → as-of date.

## Module 11.4 — Gujarat and national IT/ITeS policies
- **Gujarat IT/ITeS Policy 2022–27:** Objectives, eligible ecosystem, infrastructure, employment/talent, investment incentives and implementation guidelines; check addenda and effective period.
- **Gujarat Science, Technology and Innovation Policy:** Research, innovation, adoption, startup and institutional objectives; use official policy text.
- **IndiaAI Mission [OFFICIAL]:** National AI ecosystem, compute, datasets, indigenous models, skilling, startups and Safe & Trusted AI.
- **Emerging technology initiatives:** AI, quantum, semiconductors, supercomputing, electronics and digital infrastructure schemes.
- **Policy vocabulary:** Distinguish a policy, mission, scheme, programme, portal, regulator, agency and implementing project.

## Module 11.5 — Government IT organisations
- **NIC:** National Informatics Centre; government ICT infrastructure, applications, networks and services.
- **NeGD:** e-Governance programme support and platform coordination.
- **CERT-In:** National cyber incident response and advisories; cross-reference Unit 9.
- **C-DAC:** Centre for Development of Advanced Computing; HPC, advanced computing, language technologies and R&D.
- **STPI:** Software Technology Parks of India; IT/ITeS and technology ecosystem support.
- **DST:** Department of Science and Technology; science/technology policy and research support.
- **DIT:** Verify the intended organisational context; distinguish historic Department of Information Technology nomenclature from present MeitY structure.
- **GIL:** Gujarat Informatics Limited; state IT/e-Governance implementation and facilitation role.
- **Organisation matching:** Policy ministry versus technical institution versus implementation corporation versus regulator/incident-response body.

## Module 11.6 — Government digital infrastructure in practice
- **GSWAN/GSDC:** How connectivity and data-centre hosting support state applications.
- **Common Service Centres/eGram/Jan Seva Kendra:** Assisted delivery for people with limited access/devices/literacy.
- **Identity and credential layer:** Aadhaar, DigiLocker, eSign and authentication.
- **Payments/benefits:** UPI, AePS, digital payment and benefit workflows.
- **Land/agriculture portals:** AnyROR and iKhedut use cases; avoid conflating land records and subsidy applications.
- **Interoperability:** APIs, identifiers, data standards, registries and audit trail.

## Module 11.7 — Fact-sheet method for every named initiative

For every named central/state initiative, record: full official name; acronym; launch/notification or major revision date if verified; ministry/department/agency; central/state/joint classification; target users; primary purpose; core services; technology/infrastructure role; similar initiative distinctions; status as of date; official URL. Keep original launch and later relaunch/redesign dates separate. Never present an approved project as fully operational without evidence.

# UNIT 12 — EMERGING TECHNOLOGIES

**Outcome:** Explain emerging technology foundations, architecture, applications, limits, governance and risks. Distinguish a research demonstration, framework, standard, pilot, product launch and operational deployment.

## Module 12.1 — Artificial intelligence foundations
- **AI definition/scope:** Systems performing perception, reasoning, learning, language and decision-support tasks.
- **AI versus ML/deep learning/GenAI:** Explain nested relationships and avoid treating the terms as synonyms.
- **Types of AI [OFFICIAL]:** Narrow/weak AI; general AI and superintelligence as conceptual ideas, not established deployed categories.
- **Symbolic/statistical AI:** Rule/logic systems versus data-driven learning.
- **AI applications [OFFICIAL]:** Healthcare, agriculture, education, governance, transport, finance, language, accessibility, industry and security.
- **Limitations:** Data dependence, hallucination/error, bias, brittleness, explainability and distribution shift.
- **AI lifecycle:** Data, training, validation, deployment, monitoring, update and retirement.

## Module 12.2 — Machine learning foundations and algorithms
- **ML concepts:** Feature, label, training data, model, loss, inference and generalisation.
- **Supervised learning:** Labelled examples; classification and regression.
- **Unsupervised learning:** Unlabelled data; clustering and dimensionality reduction.
- **Semi-supervised learning:** Limited labelled plus larger unlabelled datasets.
- **Reinforcement learning:** Agent, environment, state, action, reward and policy.
- **Regression:** Linear/logistic regression and task/output distinction.
- **Tree models:** Decision tree, random forest and gradient boosting at concept level.
- **Clustering:** k-means and hierarchical clustering; similarity and cluster choice.
- **Neural networks/deep learning:** Neuron, weights, activation, layers, training and backpropagation intuition.
- **Evaluation:** Train/validation/test, overfitting, underfitting, accuracy, precision, recall, F1 and confusion matrix.
- **Bias-variance/generalisation:** Model complexity and unseen-data behaviour.
- **Responsible ML:** Dataset coverage, leakage, privacy, fairness and drift.

## Module 12.3 — Generative AI, LLMs and prompt engineering
- **GenAI [OFFICIAL]:** Generation of text, image, audio, video, code and structured output.
- **LLM foundations [OFFICIAL]:** Tokens, tokenisation, embeddings, transformer, attention, pre-training, fine-tuning and inference.
- **Transformer [C3-ADVANCED]:** Self-attention, positional information and encoder/decoder variants.
- **Model adaptation:** Pre-training, supervised fine-tuning, instruction tuning and preference alignment.
- **Prompt engineering [OFFICIAL]:** Goal, context, instructions, examples, constraints, output format, decomposition and iteration.
- **RAG [C3-ADVANCED]:** Ingestion, chunking, embeddings, retrieval, context assembly, generation and grounding/citations.
- **Hallucination/factuality:** Unsupported output, stale information, ambiguity and source checking.
- **Multimodal AI:** Text/image/audio/video inputs and outputs.
- **Evaluation:** Accuracy, grounding, robustness, safety, latency, cost and human review.
- **Responsible use [OFFICIAL]:** Privacy, consent, copyright, bias, disclosure, verification and human oversight.

## Module 12.4 — AI agents, agentic AI and explainability
- **AI agents [OFFICIAL]:** Perceive inputs, maintain context/state, select actions and pursue goals.
- **Agentic AI [OFFICIAL]:** Multi-step task execution using planning, tools, memory, feedback and autonomy controls.
- **Agent architecture:** Model, instructions, tools, memory, planner, state, policy and execution environment.
- **Tool use/orchestration:** API/function calling, workflow engine, handoff and multi-agent coordination.
- **Human-in-the-loop:** Approval, escalation, supervision and limiting consequential actions.
- **Agent safety:** Prompt injection, tool misuse, excessive permissions, data leakage, loops and verification.
- **XAI [OFFICIAL]:** Interpretable models, local/global explanations and feature importance; limitations of post-hoc methods.
- **Responsible AI governance:** Accountability, transparency, fairness, robustness, privacy, safety and oversight.
- **Agent interoperability [C2-BRIDGE]:** Evolving context/tool protocols; distinguish community protocols from formal international standards.

## Module 12.5 — Blockchain and distributed ledger technology
- **Blockchain fundamentals:** Distributed ledger, blocks, transactions, hash links and replicated state.
- **Public/private/consortium chains:** Permissionless/permissioned participation.
- **Hashing/Merkle trees:** Integrity and inclusion proofs.
- **Consensus [OFFICIAL]:** Proof of Work, Proof of Stake and permissioned consensus at principle/trade-off level.
- **Smart contracts [OFFICIAL]:** On-chain deterministic program logic, state and limits.
- **Cryptography [OFFICIAL]:** Public/private keys and digital signatures.
- **Applications:** Supply-chain traceability, credentials, asset records and inter-organisational workflows.
- **Limitations:** Scalability, energy, governance, privacy, key loss, immutability and oracles.
- **Blockchain versus database:** Trust model, control, performance, mutability and governance.

## Module 12.6 — IoT and edge computing
- **IoT concept [OFFICIAL]:** Connected physical objects that sense, communicate and may actuate.
- **IoT architecture [OFFICIAL]:** Device/sensor, connectivity, gateway, platform, processing, application and management/security.
- **Sensors and actuators:** Measure physical conditions and trigger actions.
- **Protocols [OFFICIAL]:** MQTT, CoAP, HTTP, BLE, Zigbee, Wi-Fi, LoRaWAN and cellular IoT by use case and constraints.
- **Edge computing [OFFICIAL]:** Processing near device/data source; latency, bandwidth, resilience and privacy implications.
- **Fog computing [C2-BRIDGE]:** Intermediate distributed processing between edge and cloud.
- **Applications [OFFICIAL]:** Smart agriculture/cities/utilities/industry/healthcare/environment/transport.
- **IoT security/lifecycle:** Device identity, firmware updates, secure boot, segmentation, patching and end-of-life.
- **IoT versus M2M:** Machine communication versus broader connected service/data ecosystem.

## Module 12.7 — HPC and supercomputing
- **HPC [OFFICIAL]:** Large-scale parallel computation for demanding workloads.
- **Parallel/distributed computing:** Shared-memory, distributed-memory and hybrid models.
- **CPU versus GPU:** General-purpose processing versus massively parallel acceleration.
- **Clusters/interconnects:** Compute nodes, scheduler, network fabric and shared storage.
- **Performance:** FLOPS, scaling, throughput and energy efficiency.
- **National Supercomputing Mission [OFFICIAL]:** Indian supercomputing capability, R&D ecosystem and applications; verify current systems/institution list.
- **Applications [OFFICIAL]:** Weather/climate, science simulation, biology, materials, engineering and AI.
- **HPC versus cloud compute [C2-BRIDGE]:** Tightly coupled dedicated workloads versus elastic general-purpose resources.

## Module 12.8 — Quantum computing, communication and cryptography
- **Quantum foundations [OFFICIAL]:** Qubit, superposition, entanglement, measurement and interference; never imply quantum systems outperform classical systems on every task.
- **Qubit technologies:** Superconducting, trapped-ion, photonic, neutral-atom and spin-based approaches.
- **Gates/circuits:** Quantum gates, circuits, measurement and probabilistic output.
- **Algorithms:** Shor/Grover conceptually and problem-specific implications.
- **Quantum communication [OFFICIAL]:** Quantum state, channel, entanglement and communication.
- **QKD [C3-ADVANCED]:** Quantum measurement-based key-distribution principle and eavesdropping detection.
- **Quantum cryptography:** Distinguish QKD/quantum communication from classical post-quantum algorithms.
- **National Quantum Mission [OFFICIAL]:** Mission objectives, hubs and use cases; verify current progress.
- **Applications/limits:** Simulation, optimisation, sensing, error correction, noise and scale.
- **Classical versus quantum:** Bits/qubits, gates, measurement, error and use-case differences.

## Module 12.9 — Spatial computing, GIS and digital twins
- **Spatial computing:** Digital systems interacting with spatial/environmental context.
- **GIS [OFFICIAL]:** Coordinates, spatial data, raster/vector, layers and geospatial analysis.
- **Digital twins [OFFICIAL]:** Data-connected digital representation of physical asset/process for monitoring or simulation.
- **AR [OFFICIAL]:** Digital overlays on the real world.
- **VR [OFFICIAL]:** Immersive computer-generated environment.
- **MR [OFFICIAL]:** Interactive blending of digital/physical objects in spatially aware environments.
- **AR/VR/MR comparison:** Immersion, interaction, environment and equipment.
- **Applications:** Industrial maintenance, training, planning, navigation, healthcare and public infrastructure.
- **Digital twin versus simulation:** Live operational data connection versus a model that may not be continuously synchronised.

## Module 12.10 — Robotics, 5G/6G, digital identity, federated learning and PETs
- **Robotics:** Sensors, actuators, controller, end effector, feedback and environment.
- **Robot classifications:** Industrial, service, mobile, collaborative and autonomous robots.
- **Perception/control:** Sensing, localisation, planning and closed-loop operation.
- **5G/6G trends:** Cross-reference Unit 6; explain 5G use cases and evolving IMT-2030/6G framework.
- **Digital identity [OFFICIAL]:** Attributes, credentials, authentication, verifiable credentials and privacy.
- **Federated Learning [OFFICIAL]:** Local training with aggregated model updates; privacy limits and poisoning risk.
- **PETs [OFFICIAL]:** Differential privacy, secure multiparty computation, homomorphic encryption, trusted execution environments and federated methods.
- **Differential privacy:** Controlled noise and privacy/utility trade-off.
- **Secure multiparty computation:** Joint computation without disclosure of raw inputs.
- **Homomorphic encryption:** Computation over encrypted data and performance limits.
- **Synthetic data [C2-BRIDGE]:** Generated data for testing/research and residual bias/privacy risks.
- **Future trend watchlist:** Edge AI, robotics, 6G, identity, AI infrastructure, quantum and privacy/security developments.


# UNIT 13 — CURRENT TRENDS AND RECENT ADVANCEMENTS IN INFORMATION AND COMMUNICATION TECHNOLOGY

**Official syllabus wording (ditto):** “Current Trends and Recent Advancement in the Field of Information and Communication Technology.”

**Coverage window requested:** 1 January 2024–31 December 2026. **Research cut-off in this edition: 23 December 2026.** Events from 24–31 December 2026 have not yet occurred as of the cut-off and must not be presented as completed facts. Refresh this unit after 31 December 2026 and again shortly before the examination.

**Outcome:** Identify, explain, compare and contextualise major ICT developments; connect global standards, international organisations, national missions, Gujarat initiatives, policy decisions, landmark conferences and technology leaders to their technical significance. Questions may test the event, year, host, organisation, standard, acronym, policy, technical feature, outcome, or distinction between a proposal, standard, pilot and operational deployment.

## Module 13.1 — How to study current ICT developments
- **Event classification:** Separate policy announcement, law/rule, standard publication, conference declaration, funding approval, pilot, commercial launch and operational deployment.
- **Date discipline:** Record announcement date, adoption date, publication date, commencement date and implementation date separately.
- **Institution mapping:** Identify the responsible ministry, regulator, standards body, intergovernmental organisation, technical consortium or implementing agency.
- **Technical significance:** Explain what changed technically—architecture, protocol, capability, security control, interoperability, performance or governance.
- **Exam conversion:** For every event create fact prompts for who, what, when, where, why, technical mechanism, beneficiaries, status and likely comparison.
- **Verification hierarchy:** Prefer official gazettes, ministry releases, standards bodies, treaty repositories, regulator publications and primary conference outcome documents; use reputable reporting only as corroboration.
- **Status labels:** Mark each item `proposed`, `consultation`, `adopted`, `published`, `in force`, `pilot`, `rolled out` or `operational` as supported by evidence.

## Module 13.2 — Global AI governance, safety and international cooperation
- **UN system and AI:** Track UN General Assembly and UN-system resolutions, expert panels, global dialogue and capacity-building initiatives concerning safe, secure and trustworthy AI.
- **UN Global Digital Compact:** Understand its digital-cooperation themes, inclusive connectivity, data governance, digital public goods, AI governance and institutional follow-through; distinguish compact commitments from binding treaties.
- **UNESCO AI ethics:** Recommendation on the Ethics of AI, implementation guidance, readiness and impact-assessment work; connect principles to public-sector deployment.
- **OECD AI Principles:** Human-centred values, transparency, robustness, accountability and policy recommendations; track revisions and implementation.
- **G7 Hiroshima AI Process:** International guiding principles and code of conduct for organisations developing advanced AI; distinguish voluntary instruments from domestic law.
- **Council of Europe Framework Convention on AI:** Scope, rights, democracy, rule-of-law and lifecycle risk obligations; track signature, ratification and entry-into-force status from the treaty register.
- **EU AI Act:** Risk-based classification, prohibited practices, high-risk systems, transparency duties, general-purpose AI provisions, phased application and enforcement roles.
- **Bletchley, Seoul and subsequent AI safety processes:** Host, participating countries, declarations, safety institutes, testing/evaluation, frontier-risk cooperation and commitments; do not conflate a summit declaration with legislation.
- **IndiaAI Mission:** Compute capacity, datasets/platforms, application development, future skills, startup financing and safe/trusted AI; know the nodal ministry and implementation architecture.
- **AI Impact Summit 2026:** Track official dates, host, agenda, declaration/outcomes and participating organisations from official summit/MeitY sources; do not infer outcomes from pre-summit announcements.
- **AI safety and evaluation:** Frontier model evaluations, red-teaming, model cards, incident reporting, watermarking/provenance, synthetic content and human oversight.
- **Exam comparisons:** Voluntary principles vs binding law; safety vs security; model evaluation vs certification; AI governance vs data protection.

## Module 13.3 — Generative AI, foundation models and agentic systems: 2024–2026 developments
- **Foundation-model evolution:** Multimodal models, longer context windows, reasoning-oriented systems, smaller efficient models and domain-specific models; assess capability claims critically.
- **Open-weight ecosystems:** Distinguish open-source software, open weights, open data and fully reproducible training; understand licensing and model access.
- **Multimodal AI:** Text, image, audio, video and real-time interaction; applications in translation, accessibility, education, public services and content creation.
- **AI agents:** Tool use, planning, memory, retrieval, browser/computer interaction, multi-agent orchestration and workflow automation.
- **Agent interoperability:** Model Context Protocol (MCP), Agent-to-Agent (A2A) and related emerging ecosystems; distinguish protocol specifications, vendor implementations and formal standards.
- **RAG and knowledge systems:** Retrieval, embeddings, vector databases, hybrid search, reranking, grounding, citations, freshness and access control.
- **Inference infrastructure:** GPUs/accelerators, inference serving, quantisation, batching, caching, routing, energy and latency trade-offs.
- **AI coding and software engineering:** Code generation, testing, review, vulnerability detection, developer productivity and risks of generated code.
- **AI in government:** Language access, document processing, citizen-service assistants, analytics and decision support; emphasise human review, auditability and appeal mechanisms.
- **Risks:** Hallucination, prompt injection, data leakage, model theft, deepfakes, bias, copyright disputes, evaluation gaps and automation bias.
- **Likely questions:** Define agentic AI; distinguish RAG from fine-tuning; distinguish MCP from A2A; identify AI infrastructure components; identify safeguards for public-sector use.

## Module 13.4 — Cybersecurity, privacy and digital trust developments
- **NIST Cybersecurity Framework 2.0:** Govern function and strengthened governance/supply-chain emphasis; compare with earlier CSF structure.
- **NIST post-quantum cryptography standards:** FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA); purpose, algorithm family and migration implications.
- **Post-quantum transition:** Crypto-agility, cryptographic inventory, harvest-now-decrypt-later risk, hybrid deployment and migration planning; distinguish PQC from quantum key distribution.
- **Zero Trust:** Identity/device/context-centric verification, least privilege, continuous evaluation and segmentation; distinguish from a single product or perimeter firewall.
- **Ransomware and supply-chain attacks:** Ransomware-as-a-service, identity compromise, software dependencies, cloud control planes and third-party risk.
- **Passkeys and phishing-resistant authentication:** FIDO2/WebAuthn, public-key credentials, device-bound/synchronised passkeys and passwordless authentication.
- **Digital identity and verifiable credentials:** W3C Verifiable Credentials, decentralised identifiers, credential wallets, issuer-holder-verifier roles and privacy considerations.
- **OWASP Top 10:** Track current edition and changes; understand web application risks and the difference between awareness lists and complete security standards.
- **Cloud-native security:** Software bill of materials (SBOM), secure build pipelines, container/Kubernetes security, secrets management and software supply-chain attestations.
- **Privacy-enhancing technologies:** Differential privacy, federated learning, secure multiparty computation, homomorphic encryption and trusted execution environments.
- **India cyber governance:** CERT-In directions, incident reporting, cyber hygiene, I4C, NCIIPC and evolving national cyber-security coordination; verify current mandates.
- **Digital Personal Data Protection:** DPDP Act 2023 and DPDP Rules/notifications; track commencement and phased enforcement precisely, along with Data Fiduciary, Data Principal, consent, rights, obligations and exemptions.
- **Exam comparisons:** Encryption vs hashing; authentication vs authorisation; PQC vs QKD; vulnerability assessment vs penetration testing; privacy vs security.

## Module 13.5 — Telecom, 5G evolution, 6G and connectivity standards
- **5G deployment:** Standalone vs non-standalone, 5G core, network slicing, massive MIMO, beamforming, edge integration and private 5G.
- **3GPP releases:** Track Release 17, 18 and subsequent release milestones; understand that 3GPP specifications are developed through releases and later transposed/recognised by standards partners.
- **ITU IMT-2020:** 5G performance framework and radio-interface standards; know the relationship between ITU and 3GPP/TSDSI.
- **IMT-2030 / 6G:** ITU framework, usage scenarios, capabilities, sustainability, AI-native networking, sensing/communication integration and research roadmap; distinguish framework from final commercial 6G standard.
- **Open RAN:** Disaggregated RAN, open interfaces, interoperability, RIC and automation; benefits and integration/security challenges.
- **Non-terrestrial networks:** Satellite broadband, direct-to-device concepts, HAPS and integration with terrestrial networks.
- **Wi-Fi evolution:** Wi-Fi 6/6E/7, IEEE 802.11 family, spectrum bands, throughput, latency and multi-link operation.
- **Optical and submarine networks:** Fibre capacity, coherent optics, subsea cable resilience, data-centre interconnection and international connectivity.
- **Spectrum policy:** IMT bands, auctions/administrative assignment debates, harmonisation, interference and regulator roles.
- **Standards bodies:** ITU, 3GPP, IEEE, ETSI, IETF, W3C, TSDSI and national standards institutions; know what each body produces.
- **Exam comparisons:** 5G SA vs NSA; 5G vs 6G; RAN vs core; Wi-Fi vs cellular; standardisation vs spectrum regulation.

## Module 13.6 — Cloud, data centres, semiconductors and digital infrastructure
- **AI data-centre growth:** Accelerators, high-density racks, liquid cooling, power delivery, interconnects, storage and grid constraints.
- **Sovereign cloud and data sovereignty:** Jurisdiction, residency, access, control, encryption and cross-border data transfer; distinguish sovereignty from mere local hosting.
- **Cloud-native platforms:** Containers, Kubernetes, service mesh, serverless, platform engineering and hybrid/multi-cloud governance.
- **Confidential computing:** Trusted execution environments and protection of data in use; compare with encryption at rest and in transit.
- **Semiconductor ecosystem:** Design, fabrication, packaging, testing, lithography, materials, supply chains and strategic dependencies.
- **India Semiconductor Mission:** Incentives, approved projects, fabrication/ATMP/OSAT ecosystem, skill development and supply-chain goals; track project status rather than equating approval with production.
- **Chip architectures:** CPU, GPU, NPU/AI accelerators, RISC-V, chiplets and advanced packaging at awareness level.
- **Green data centres:** PUE, WUE, renewable energy, waste heat, cooling, carbon accounting and energy-efficient computing.
- **Edge-cloud continuum:** Workload placement, latency, resilience, bandwidth and privacy.
- **Data-centre resilience:** Redundancy, fault domains, backup, disaster recovery, cyber resilience and business continuity.
- **Exam comparisons:** Data centre vs cloud; GPU vs CPU vs NPU; fabrication vs packaging; PUE vs WUE; cloud region vs availability zone.

## Module 13.7 — Digital public infrastructure, fintech and trusted digital services
- **DPI architecture:** Foundational identity, payments, data exchange/consent layers and interoperable public digital rails.
- **India Stack:** Aadhaar-enabled identity, e-KYC, eSign, UPI, DigiLocker and consent/data-sharing components; understand that the term describes an ecosystem, not one application.
- **UPI evolution:** Interoperability, QR payments, UPI Lite, cross-border linkages and fraud controls; verify launch dates and operational status.
- **Account Aggregator framework:** Consent-based financial data sharing, Financial Information Providers/Users and consent artefacts; distinguish it from a data repository.
- **ONDC:** Open network protocol approach, buyer/seller applications, network participants and interoperability; distinguish ONDC from a central e-commerce marketplace.
- **DigiLocker and Entity Locker:** Individual vs organisational document wallets, issuer/requester/verifier roles and integration with public services.
- **API Setu and interoperability:** API discovery, standards, consent, authentication, versioning and secure data exchange.
- **Digital credentials and e-signatures:** Electronic signature, digital signature, PKI, certificate authority and legal validity distinctions.
- **Digital inclusion:** Assisted service delivery, language access, accessibility, connectivity, digital literacy and exclusion risks.
- **Fraud prevention:** Mule accounts, phishing, SIM swap, remote-access scams, payment authentication and reporting systems.
- **Exam comparisons:** UPI vs IMPS/NEFT/RTGS; ONDC vs marketplace; Aadhaar authentication vs e-KYC; e-sign vs digital signature; DigiLocker vs Entity Locker.

## Module 13.8 — International organisations, forums, treaties and standards bodies
- **United Nations (UN):** General Assembly, ITU, UNESCO, UNDP, UNCTAD, UNODC and relevant digital-governance work; connect each body to its mandate.
- **International Telecommunication Union (ITU):** UN specialised agency for ICT; radio spectrum, satellite orbits, telecom standards and digital development; ITU-R, ITU-T and ITU-D roles.
- **Internet governance:** Internet Governance Forum (IGF), ICANN, IANA functions, RIRs and multistakeholder governance; distinguish technical coordination from government regulation.
- **IETF:** Internet standards and RFC process; TCP/IP, DNS, HTTP and security protocol work.
- **W3C:** Web standards, accessibility and web platform specifications.
- **IEEE:** Engineering standards including Ethernet and Wi-Fi families; distinguish IEEE standard numbers from product names.
- **ISO/IEC JTC 1:** International ICT standardisation, information security, AI management and data-related standards; identify standard number only when verified.
- **3GPP and ETSI:** Mobile system specifications and telecommunications standards ecosystem.
- **NIST:** Cybersecurity frameworks, cryptographic standards, AI risk-management resources and measurement guidance; US agency with international influence, not a UN body.
- **OECD:** Digital economy, AI principles, privacy and policy measurement.
- **G7:** Digital/AI policy coordination and Hiroshima AI Process; political forum, not a technical standards body.
- **G20:** Digital public infrastructure, digital economy and development cooperation; track host-year declarations and relevant commitments.
- **BRICS:** Digital economy, AI cooperation, innovation, connectivity and development-finance discussions; distinguish declarations from binding standards.
- **Shanghai Cooperation Organisation (SCO):** Regional cooperation including information security and digital connectivity themes.
- **ASEAN:** ASEAN Digital Masterplan, digital economy framework, data governance and cross-border digital integration.
- **African Union and regional bodies:** Digital transformation strategies and cross-border connectivity where relevant to global ICT governance.
- **WTO:** E-commerce and digital trade discussions; distinguish trade negotiations from technical internet governance.
- **Treaty tracking:** Council of Europe AI Convention, Budapest Convention on Cybercrime and other relevant instruments; record signatories, ratifications, entry into force and India's status separately.
- **Conference outcome method:** For every summit/conference note host, date, theme, participants, adopted declaration, action plan, working group and whether commitments are binding.

## Module 13.9 — India and Gujarat: ICT policy, missions and implementation updates
- **MeitY:** Digital India, IndiaAI, BHASHINI, cybersecurity, electronics manufacturing, digital governance and public platforms; map programme to responsible division/agency.
- **DoT and TRAI:** Telecom policy, spectrum, quality of service, consumer protection, numbering, infrastructure and regulatory consultation.
- **C-DOT, TEC and TSDSI:** Telecom R&D, testing/certification and standards development; distinguish their roles.
- **NIC and NeGD:** Government IT infrastructure, applications, e-governance architecture and programme implementation.
- **C-DAC:** Supercomputing, language computing, cyber security, software technologies and national technology projects.
- **IndiaAI Mission:** Components, compute access, datasets, innovation, skills and safe/trusted AI.
- **National Quantum Mission:** Mission objectives, thematic hubs, quantum computing/communication/sensing/materials and milestones.
- **India Semiconductor Mission:** Incentives, ecosystem, project approvals, manufacturing and supply-chain development.
- **BharatNet / Amended BharatNet:** Rural broadband, Gram Panchayat connectivity, state-led model, fibre topology, last-mile links and service uptime.
- **Sanchar Saathi:** CEIR, Chakshu and Financial Fraud Risk Indicator; citizen protection against telecom-enabled fraud and stolen-device misuse.
- **BHASHINI:** Language datasets, speech/text translation, multilingual AI and integration into public services.
- **Gujarat digital governance:** Digital Gujarat, Digital Seva Setu, eGram/Vishwagram, GSWAN, state data centre, SWAGAT, AnyROR, iKhedut, eOlakh and relevant department platforms; verify current scope and service counts.
- **Gujarat connectivity:** GFGNL, BharatNet, 4G saturation, 5G use-case labs, right-of-way processes and rural fibre connectivity.
- **Gujarat technology policies:** Gujarat IT/ITeS Policy 2022–27, GCC Policy 2025–30, Viksit Gujarat Data Center Policy 2026–29 and later amendments; track eligibility, incentives, duration and issuing department from official policy documents.
- **Gujarat AI ecosystem:** IndiaAI/Gujarat collaboration, academic/research partnerships, multilingual AI, startup ecosystem and AI-for-governance conferences.
- **Local implementation case studies:** Digital Seva Setu, rural service delivery, telecom connectivity, command-and-control centres, GIS, health/education platforms and data-centre investments.
- **Exam focus:** Scheme name, launch/approval year, ministry, state department, implementing agency, target beneficiary, key technology, geographic coverage, funding/status and one distinguishing feature.

## Module 13.10 — Current-affairs timeline and event dossier (2024–2026)

The following is a **starter dossier**, not a claim that every important event in the three-year window is listed. Expand it through primary-source research before the final exam. Keep a separate dated event ledger in the current-affairs companion file.

### 2024 — foundational policy and standards developments
- **EU AI Act (2024):** Landmark risk-based AI regulatory framework; study prohibited practices, high-risk systems, general-purpose AI and phased application. Verify exact entry-into-force and application dates from EU primary sources.
- **NIST post-quantum cryptography (2024):** First principal FIPS standards published—ML-KEM, ML-DSA and SLH-DSA. Learn the algorithm-to-purpose mapping and migration significance.
- **Global AI safety diplomacy (2024):** Follow Bletchley/Seoul process continuity, national AI safety institutes and international evaluation cooperation; distinguish declarations from enforceable law.
- **India digital/telecom law implementation (2024 onward):** Track Telecommunications Act 2023 commencement/notifications, rules and institutional changes; do not assume all provisions commenced simultaneously.
- **India data protection implementation (2024 onward):** Track DPDP Rules consultation/finalisation, commencement and phased compliance dates separately from the 2023 Act's enactment.
- **AI infrastructure:** Accelerating investment in GPUs, data centres, advanced packaging, power and cooling; connect AI model capability to physical infrastructure constraints.

### 2025 — implementation, connectivity and ecosystem scale-up
- **IndiaAI Mission implementation:** Track compute, datasets, startup support, application development and safe/trusted AI components through MeitY/PIB updates.
- **AI governance and evaluation:** Follow international safety institutes, model evaluation practices, frontier-risk discussions and emerging national rules.
- **Telecom and 6G research:** Follow ITU IMT-2030 work, 3GPP release development, national 6G programmes and research demonstrators; do not label research trials as commercial 6G.
- **BharatNet in Gujarat (24 June 2025):** PIB reported a state-led Amended BharatNet agreement involving DBN/DoT, Gujarat, BSNL and GFGNL. Study governance structure, rural connectivity objective and the distinction between approval, agreement and completed rollout.
- **Gujarat AI for Good Governance pre-summit conference (11 December 2025):** IndiaAI Mission, Government of Gujarat and IIT Gandhinagar collaboration ahead of the 2026 AI Impact Summit; know the AI-for-governance theme and host institutions.
- **Global digital economy:** OECD reporting and other credible datasets on AI/cloud adoption, data-centre investment, connectivity and digital divides; learn the trend and source/year, not unsupported extrapolations.

### 2026 — current-status watchlist through 23 December
- **India–AI Impact Summit 2026:** Verify official dates, host, declaration, outcomes, participating countries/organisations and any initiatives actually adopted or launched.
- **BHASHINI Rajyam Gujarat workshop (12 February 2026):** MeitY/PIB reported a Gujarat chapter workshop focused on multilingual AI-led governance, voice services, language tools, data contribution and ecosystem participation.
- **Digital India State Consultation Workshop, Gandhinagar (29–30 April 2026):** NeGD and Gujarat DST deliberated on DigiLocker, Entity Locker, Meri Pehchaan, API Setu, UMANG, myScheme, DPDP implementation, interoperability and citizen-centric delivery.
- **Gujarat telecom review (2 July 2026; PIB release 3 July):** DoT Gujarat LSA discussed connectivity, 4G saturation, BharatNet, 5G use-case labs, Sanchar Saathi, telecom security and right-of-way coordination. Treat all figures as dated administrative claims and verify latest values before exam use.
- **Gujarat Amended BharatNet addendum (10 July 2026):** PIB reported revised programme scope, financial support and rural fibre/home-connectivity targets. Preserve the exact date and use the addendum's figures rather than mixing them with earlier releases.
- **BHASHINI–Knowledge Consortium of Gujarat MoU (9 July 2026):** Partnership to advance multilingual AI, higher education, research and citizen-centric services through BHASHINI-related capabilities.
- **Viksit Gujarat Data Center Policy 2026–29 (approved 6 August 2026):** Study policy purpose, eligible investments, incentives, data-centre infrastructure, AI/HPC positioning and implementation conditions from the official Government Resolution.
- **ITU IMT-2020 revision (February 2026):** ITU's current backgrounder identifies Revision 3 of Recommendation ITU-R M.2150; understand that 5G standards continue to evolve even after initial commercial launches.
- **ITU IMT-2030 / 6G:** Follow framework and study-group progress, but treat 6G as a standards-development/research trajectory unless a specific service is verifiably deployed.
- **OECD Digital Economy and Society Outlook 2026:** Use as a comparative source for ICT-sector growth, AI/cloud adoption, AI compute investment, connectivity and PET trends; note the geographic scope is OECD, not the whole world.
- **Late-December limitation:** 24–31 December 2026 is future relative to this document's 23 December cut-off. Add only after the events occur and are verified.

## Module 13.11 — Future events and developments to monitor (not past facts)
- **2027 and beyond:** ITU IMT-2030/6G study and standardisation milestones; 3GPP release evolution; commercial trials only when officially announced.
- **AI regulation:** Phased implementation of the EU AI Act and national AI laws; monitor codes of practice, technical standards, enforcement guidance and court decisions.
- **AI safety:** International evaluation frameworks, incident reporting, compute governance, frontier model risk management and standards for AI management systems.
- **PQC migration:** Government and critical-infrastructure migration roadmaps, crypto-agility requirements and vendor implementation timelines.
- **DPDP implementation:** Rules, commencement notifications, Data Protection Board operationalisation, compliance guidance and significant decisions.
- **Semiconductor manufacturing:** Approved Indian projects moving through construction, equipment installation, qualification and commercial production—record actual milestone, not only announcement.
- **Quantum technology:** National Quantum Mission milestones, quantum communication testbeds, sensing and hardware demonstrations; distinguish lab milestone from scalable service.
- **DPI and cross-border payments:** New interoperability links, identity/document-wallet integrations and digital public infrastructure cooperation.
- **Data-centre sustainability:** Power demand, water use, renewable energy, liquid cooling, grid planning and AI compute efficiency.
- **Global forums:** Future G7/G20/BRICS/ASEAN/UN/ITU meetings; record only confirmed host, dates, agenda and adopted outcomes after official publication.
- **Event verification rule:** A future event belongs in a watchlist until it occurs. Never create a fabricated “decision” or “declaration” in advance.

## Module 13.12 — ICT personalities, inventors, pioneers and landmark contributions
- **Computing foundations:** Charles Babbage, Ada Lovelace, Alan Turing, John von Neumann, Claude Shannon, Grace Hopper and their correctly attributed contributions.
- **Programming languages and systems:** Dennis Ritchie (C and Unix co-development), Ken Thompson (Unix and related systems), Bjarne Stroustrup (C++), James Gosling (Java), Guido van Rossum (Python), Brendan Eich (JavaScript) and Linus Torvalds (Linux kernel and Git).
- **Internet and web:** Vint Cerf and Bob Kahn (TCP/IP), Tim Berners-Lee (World Wide Web), Radia Perlman (spanning-tree networking contributions) and other relevant protocol pioneers.
- **Database and software engineering:** Edgar F. Codd (relational model), Michael Stonebraker (database systems), Margaret Hamilton (software engineering and Apollo software) and Fred Brooks (software project management).
- **AI:** Alan Turing, John McCarthy (AI terminology and early AI), Marvin Minsky, Geoffrey Hinton, Yann LeCun, Yoshua Bengio, Fei-Fei Li and other figures tied to clearly documented contributions.
- **Cryptography and security:** Whitfield Diffie, Martin Hellman, Ralph Merkle, Ron Rivest, Adi Shamir, Leonard Adleman, Bruce Schneier and modern cryptographic standards contributors.
- **Telecom and semiconductor:** Claude Shannon, Hedy Lamarr (frequency-hopping patent contribution with George Antheil), Gordon Moore, Robert Noyce, Jack Kilby and relevant standards pioneers.
- **Question discipline:** Match person to a specific verified contribution; avoid vague “father of” labels unless the attribution is widely established and contextually precise.
- **Indian ICT contributors:** Include Indian scientists, engineers, institutions and public-sector technology leaders when a verifiable contribution, mission or innovation is relevant to the syllabus.

## Module 13.13 — Standards, acronyms, reports and technical reference points
- **Standards catalogue:** Maintain a table of standard number/name, issuing body, year/version, technical domain, purpose and current status.
- **Telecom:** ITU-R M.2150 (IMT-2020), IMT-2030 framework, 3GPP releases, IEEE 802.11 family, IEEE 802.3 Ethernet and relevant TSDSI contributions.
- **Internet:** RFCs and IETF standards for IP, TCP, DNS, HTTP, TLS, email and routing; learn high-value protocol purpose rather than memorising arbitrary RFC numbers.
- **Web:** W3C HTML, CSS, WCAG, WebAuthn and relevant web platform standards; identify recommendation vs working draft.
- **Cybersecurity:** NIST CSF 2.0, NIST SP 800-series, FIPS 203/204/205, ISO/IEC 27001 family, OWASP Top 10 and CIS Controls; distinguish framework, standard, guideline and community list.
- **AI governance:** ISO/IEC 42001 AI management systems, NIST AI RMF, OECD AI Principles, UNESCO Recommendation and applicable laws; know issuer and legal force.
- **Data and privacy:** ISO/IEC 27701, privacy engineering references, W3C verifiable credential specifications and applicable national law.
- **Accessibility:** WCAG versions and conformance levels; relate to inclusive public service design.
- **Reports and indices:** ITU Facts and Figures, UN E-Government Survey, UNCTAD Digital Economy Report, OECD digital outlook, World Bank digital development resources and relevant Indian government dashboards.
- **Acronym control:** Expand acronym on first use; distinguish similarly named bodies/programmes; maintain an alphabetical glossary with one-line definitions.

## Module 13.14 — Conference and summit decision tracker

For every relevant event from UN, ITU, G7, G20, BRICS, ASEAN, SCO, OECD, UNESCO, WEF, Internet Governance Forum, AI safety summits and regional digital forums, create a record with:
1. Official event name and edition.
2. Host city/country and exact dates.
3. Convening organisation and participating group.
4. Theme and agenda relevant to ICT.
5. Declaration, communique, action plan or treaty adopted (exact official title).
6. Technical commitments: AI, cybersecurity, connectivity, data governance, DPI, semiconductors, digital trade or capacity building.
7. Whether the outcome is binding, voluntary, political, technical or advisory.
8. Implementation body, milestones and follow-up meeting.
9. India's role and Gujarat-specific relevance, if any.
10. One factual MCQ angle and one conceptual/application MCQ angle.

## Module 13.15 — Current-affairs question design and revision framework
- **Direct factual MCQs:** Year, venue, host, organisation, ministry, standard, report, scheme and acronym.
- **Statement-based MCQs:** Test two to four claims about a policy, standard, event or technology; include close but defensible distractors.
- **Match-the-following:** Organisation–mandate, standard–issuer, person–contribution, scheme–ministry, summit–declaration and protocol–function.
- **Chronology:** Arrange policy enactment, rules, commencement, standard publication, conference and implementation milestones.
- **Assertion/reason:** Test technical cause and policy consequence, not trivia alone.
- **Application questions:** Select the appropriate protocol, security control, cloud model, privacy technology or DPI component for a scenario.
- **Negative-statement traps:** Proposed vs adopted; signed vs ratified; approved vs operational; pilot vs production; framework vs law; standard vs recommendation.
- **Non-repetition rule:** A question bank must test distinct learning objectives; changing names/numbers in the same stem does not create a genuinely new MCQ.
- **Source note:** Each current-affairs MCQ must retain an internal source URL and “last verified” date, even if the student-facing PDF omits citations.

## Primary-source starting points for Unit 13

The following sources support selected dated examples above and should be supplemented with the relevant official standard, gazette, treaty register or event outcome document before final exam revision.

- NeGD: [Digital India State Consultation Workshop held in Gujarat, 29–30 April 2026](https://negd.gov.in/gallery/two-day-digital-india-state-consultation-workshop-held-in-gujarat/).
- PIB/MeitY: [BHASHINI Rajyam – Gujarat Chapter Workshop, 12 February 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2226992&lang=2&reg=48).
- PIB/MeitY: [BHASHINI Division–Knowledge Consortium of Gujarat MoU, 9 July 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2282712&lang=2&reg=48).
- PIB/DoT: [Amended BharatNet agreement operationalisation in Gujarat, 24 June 2025](https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2139308&lang=2&reg=48).
- PIB/DoT: [Gujarat Amended BharatNet addendum, 10 July 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2283455&lang=1&reg=6).
- PIB/DoT: [Digital and telecom developments in Gujarat, 3 July 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2280681&lang=2&reg=48).
- Government of Gujarat, Department of Science and Technology: [Viksit Gujarat Data Center Policy 2026–29](https://dstpolicy.gujarat.gov.in/public/assets/dcpolicy/Viksit_Gujarat_Data_Center_Policy_GR_%282026-29%29.pdf).
- ITU: [Advanced mobile networks—IMT-2020 (5G), IMT-2030 (6G) and beyond](https://www.itu.int/en/mediacentre/backgrounders/Pages/5G-fifth-generation-of-mobile-technologies.aspx).
- OECD: [Digital Economy and Society Outlook 2026—Executive Summary](https://www.oecd.org/en/publications/oecd-digital-economy-and-society-outlook-2026_022ed474-en/full-report/executive-summary_98d03f1f.html).
- PIB: [AI for Good Governance pre-summit conference in Gujarat, 11 December 2025](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2202477&lang=2&reg=48).

---

---

## MCQ-agent final deliverables checklist

- [ ] Minimum 300 unique MCQs for each of Units 1–13 (3,900 minimum overall).
- [ ] Separate answer key with explanations.
- [ ] Topic, learning-objective, format and difficulty tags on every question.
- [ ] Question ledger and duplicate audit.
- [ ] Official syllabus-to-question coverage matrix.
- [ ] Balanced correct-answer positions and difficulty distribution.
- [ ] Independently checked calculations, code traces, SQL outputs and technical facts.
- [ ] Unit 13 dated-source register and current-affairs verification dates.
- [ ] Optional timed unit tests and mixed technical mock tests, clearly separated from the core bank.
