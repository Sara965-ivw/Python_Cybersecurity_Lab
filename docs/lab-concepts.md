# Lab concept mapping

The original coursework explored offensive and defensive cybersecurity through Python. The following inventory distinguishes conceptual coverage from the four offline demonstrations included in this public edition. The original scripts are not distributed here.

| Original lab topics | Security relevance | Public edition |
| --- | --- | --- |
| User discovery, file discovery | Account and sensitive-data exposure | Concept only |
| Browser credential storage, web session cookies, local email | Credential and data protection | Concept only |
| Network credential sniffing | Risk of plaintext transport | Concept only |
| Remote services | Lateral movement risk and access control | Concept only |
| Alternate data streams, impair defenses | Defense evasion and monitoring integrity | Concept only |
| Clipboard modification, account access removal, data encryption | Integrity and availability threats | Concept only |
| Non-application protocols, protocol tunneling, encrypted channels, DNS exfiltration | Unauthorized communication and data-transfer risk | Concept only |
| Burn-in traffic, behavioral analytics | Baseline establishment and anomaly detection | Synthetic baseline implemented; traffic generation not included |
| Network monitoring | Traffic volume and endpoint visibility | Synthetic IP-pair aggregation implemented |
| System activity monitoring | Authentication failures | Synthetic event counting implemented |
| Decoy content | File integrity and deception | Temporary file hash check implemented; timestamp method not reproduced |
| Decoy credentials, decoy process | Deception telemetry | Concept only |
| PCAP collection, protocol decoder | Network evidence and protocol inspection | Concept only |

The offensive topics are relevant to MITRE ATT&CK tactics such as Discovery, Credential Access, Collection, Lateral Movement, Defense Evasion, Command and Control, Exfiltration and Impact. The defensive topics reflect active-defense and monitoring concepts. This is a broad educational mapping, not a validated technique-by-technique coverage assessment.

References for further reading: https://attack.mitre.org/ and https://engage.mitre.org/.
