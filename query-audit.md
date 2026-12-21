# Library audit · 3.5.2

## Description review

Each entry below received an individual description based on the SpecterOps body, GUID and revision embedded in [index.html](index.html). No original report was edited. The remaining queue contains 112 IDs.

| Reviewed ID | Revision | Report |
| --- | ---: | --- |
| 8172d52c-a975-49bd-9180-5b6efc59c9ab | 1 | Accounts with SID History |
| a26372f4-2e92-49f6-8993-6657fbc1569a | 2 | All members of Protected Users |
| d06d3b14-0318-4fa9-9639-4b79ccaf3c2c | 1 | Computers with unsupported operating systems |
| e3f2b53a-7ce6-4e52-9c74-68b69338288b | 1 | Devices with unsupported operating systems |
| d65a801f-d3ef-4b7e-8030-99ebfd6dad12 | 2 | Disabled Tier Zero / High Value principals (AD) |
| 860d5c2d-84fe-4c85-80de-e0a9badbd0e7 | 2 | Disabled Tier Zero / High Value principals (AZ) |
| 3da9d14a-f1cb-4df7-b3da-8d73ff5c401b | 2 | Domains with functional level not the latest version |
| f046e95a-5f84-4e83-bcda-6e83f3d8e21a | 2 | Domains with more than 50 Tier Zero accounts |
| 97e05e67-5961-4aba-a8e7-fe5f92334035 | 1 | Domains with smart card accounts where smart account passwords do not expire |
| f9b440b5-732c-4ed3-b6d2-83857db17e1a | 1 | Domains without Microsoft LAPS computers |
| 8c3e0811-a31b-45b4-a29d-1dce80fa2c5f | 1 | Domains without Protected Users group |
| 0768e810-1e1e-4319-a216-76d9c2058644 | 1 | Enabled computers inactive for 180 days |
| d263e621-7f1b-4efb-ad25-098fc7d4fb72 | 1 | Enabled computers inactive for 180 days - MSSQL Failover Cluster |
| 72550bcb-3c4f-463d-8973-91a49163dc5a | 2 | Enabled Tier Zero / High Value principals inactive for 60 days |
| 71972f3c-b32d-4023-a841-5cc8cc1c1867 | 1 | Enabled users inactive for 180 days |
| eeed0434-28e3-4d84-9dfb-9108d5997589 | 1 | Objects created in the past 10 days |
| a8b6ec67-21aa-4dd2-8906-47bb81bf5262 | 2 | Tier Zero AD principals synchronized with Entra ID |
| 0d65c62e-bd77-4027-b967-fb36690739c9 | 2 | Tier Zero Entra ID principals synchronized with AD |
| 9c7c2b1d-6ffb-46ee-8b92-89237f7c7ef3 | 2 | Tier Zero objects created in the past 10 days |
| 93890f88-df2c-4167-a945-a53961d08d00 | 2 | Users with non-default Primary Group membership |

<details><summary>112 remaining descriptions by ID</summary>

| Pending ID | Revision | Report |
| --- | ---: | --- |
| 52490ad1-42b8-416b-ac38-4a45cbe4d73c | 1 | Accounts local Administrator of Tier Zero computers |
| e303498f-e3d4-489d-8a34-b68e187bc4e7 | 1 | Accounts with clear-text password attributes |
| 2710401a-c4c2-4d2c-9edb-d7625045f2e8 | 2 | Accounts with SID History to a non-existent domain |
| 275d2d58-0cad-4cad-8103-e0874cece666 | 1 | Accounts with SID History to a same-domain account |
| bba7985e-f32a-4c62-b1b0-0365bf1455e6 | 1 | Accounts with smart card required in domains where smart account passwords do not expire |
| fd32470e-a57e-4056-9383-7a0e2802194f | 1 | AdminSDHolder with ACL inheritance enabled |
| 15c5ff3b-856c-44d1-a731-a8cb72512dd1 | 1 | All coerce and NTLM relay edges |
| 183fb320-f3ae-4ab3-a090-3f9a7db692e1 | 2 | All DNSAdmins |
| 0596dba7-9180-49a0-aa54-00243240037c | 1 | All Domain Admins |
| 94d7d765-6837-4eb8-aa33-e1c9ef262cdc | 2 | All Global Administrators |
| 14ab4eaa-b73b-49c4-b2d1-1e020757c995 | 1 | All Kerberoastable users |
| 3df24d92-dd12-4125-811b-e696b098f60e | 3 | All members of high privileged roles |
| 76d8e61d-7a86-40ff-8a85-fd37f1e2563f | 1 | All Schema Admins |
| 74440269-eb41-476b-8dec-b4095569b029 | 1 | All service principals with Microsoft Graph App Role assignments |
| e6d6b5da-89da-4514-a409-2d6e368397da | 1 | All service principals with Microsoft Graph privilege to grant arbitrary App Roles |
| 6d51e4dc-e1ad-477a-b6c6-324f18f03120 | 2 | AS-REP Roastable Tier Zero users (DontReqPreAuth) |
| 2570e359-dec1-419d-b0dc-a204bd64ee42 | 1 | AS-REP Roastable users (DontReqPreAuth) |
| 77a708b8-962e-4c3d-ad70-e994126aaeba | 1 | CA Administrators and CA Managers (ESC7) |
| 396c7b67-fb5d-4c04-bb13-8007f0dfc9b1 | 2 | Compromising permissions on ADCS nodes (ESC5) |
| d43a7bdc-33c6-4a39-a3bb-24115749e595 | 1 | Computers where Domain Users are local administrators |
| aa4bfa95-e7b9-4d56-8f35-f34f04d7b6f4 | 1 | Computers where Domain Users can read LAPS passwords |
| 5862dc4e-6f6f-4321-9474-d838968495ed | 4 | Computers with non-default Primary Group membership |
| a9ddca74-feeb-4dbf-8b0f-de08b3cfa8a6 | 1 | Computers with the outgoing NTLM setting set to Deny all |
| 51107ad1-f0bc-43d3-a561-5cee471ca196 | 1 | Computers with the WebClient running |
| 5cf1f354-80d4-420e-bc4b-424fabc21a56 | 1 | Cross-forest trusts with abusable configuration |
| e2f3fd0a-1df2-4089-b0a4-272ad6e369a9 | 1 | Domain Admins logons to non-Domain Controllers |
| 4b42513c-f89d-47ff-8d98-908af49d2b48 | 1 | Domain Controllers allowing NTLMv1 or LM authentication |
| 799ea3ce-572b-4594-98c4-041aa2ae6176 | 1 | Domain controllers with UPN certificate mapping enabled |
| a2444d99-10b5-412d-8fea-4b063cfddd2c | 1 | Domain controllers with weak certificate binding enabled |
| f39c4953-ae92-4d67-bb50-eb1a161d4d3f | 1 | Domain migration groups |
| f2d09c94-b6f2-4901-9a2d-f8bacd61edc7 | 2 | Domains affected by Exchange privilege escalation risk |
| 1e1e6fdd-6973-4547-906c-a494b5fbdcba | 1 | Domains allowing authenticated domain enumeration |
| 41a08d76-f8a5-4296-ad19-464c4c5c69fe | 1 | Domains allowing unauthenticated domain enumeration |
| 7d258d2d-a43d-4a90-85d7-71c946ae5fd7 | 1 | Domains with a minimum default password policy length less than 15 characters |
| 3359a295-7cfd-491f-976b-c5a68647431c | 1 | Domains with a single-point-of-failure Domain Controller |
| bb0f620d-6a55-4413-ac74-4c82905e8598 | 1 | Enabled built-in guest user accounts |
| 96e70597-2d74-4503-a624-f1e30b642894 | 2 | Enrollment rights on certificate templates published to Enterprise CA with User Specified SAN enabled (ESC6) |
| 1c1435b1-bad0-49f2-ba7d-932e047c0af4 | 1 | Enrollment rights on certificate templates published to Enterprise CA with vulnerable HTTP(S) endpoint (ESC8) |
| 140a68eb-d21c-4b75-971f-309225fb2d75 | 1 | Enrollment rights on CertTemplates with OIDGroupLink |
| a4ae2e54-aad3-4bfd-a12d-90cb8a9cbc86 | 1 | Enrollment rights on published certificate templates |
| 0677b70c-4e04-4e89-a6a2-f5764604a6a7 | 1 | Enrollment rights on published certificate templates with no security extension |
| 8483bf5b-89f1-4723-abb2-c48295f6393e | 1 | Enrollment rights on published enrollment agent certificate templates |
| 2af855bc-f48f-4b22-9839-627d8231e425 | 1 | Enrollment rights on published ESC1 certificate templates |
| ebc77984-1ceb-4ed2-a395-ce1067847941 | 2 | Enrollment rights on published ESC2 certificate templates |
| 62722d5f-bd93-4d11-beeb-9be261827e4e | 1 | Entra Users synced from On-Prem Users added to Domain Admins group |
| 74d7993c-24af-4df7-8402-5c6fb22d088c | 1 | Entra Users with Entra Admin Role approval (direct) |
| b70a6512-21e1-4d6e-926a-fba44646085d | 1 | Entra Users with Entra Admin Role approval (group delegated) |
| b87899ce-3a51-401a-ae39-ef271b566e3d | 1 | Entra Users with Entra Admin Role direct eligibility |
| 2e36c81b-25ed-40ba-afec-5f5f6443e095 | 1 | Entra Users with Entra Admin Roles group delegated eligibility |
| 60881923-296c-4702-adf7-a4f059dc9bb8 | 1 | ESC8-vulnerable Enterprise CAs |
| 95bec736-86ef-4017-8465-9b9b66548b17 | 2 | Foreign principals in Tier Zero / High Value targets |
| 372579b2-a671-4697-a771-a9d32c5c61da | 1 | Hybrid accounts Tier Zero in both Entra ID and Active Directory |
| e6da7800-ae06-41cb-80a6-d5421ab2143a | 3 | Kerberoastable members of Tier Zero / High Value groups |
| 9907b208-494c-4ba6-846d-485e6de14e17 | 1 | Kerberoastable users with most admin privileges |
| 42a856fc-257a-4142-9592-ca95fd49e579 | 2 | Kerberos-enabled service account member of built-in Admins groups |
| 1b3ae310-ffa7-4ce5-a37f-6111aef600c8 | 1 | KRBTGT accounts with passwords not rotated in over 1 year |
| 3408ccaf-1f42-4c10-b09a-e986661f84d7 | 1 | Location of AdminSDHolder Protected objects |
| c88bfab4-3da0-4b36-b71d-7b324ebd2243 | 2 | Locations of Owned objects (AD) |
| 350b8b8a-ea4c-44f3-874b-c9316de6c41b | 2 | Locations of Owned objects (AZ) |
| 18a83a17-b451-4343-acfe-7620516e2968 | 2 | Locations of Tier Zero / High Value objects |
| 8f14084b-5065-43d8-865a-a6ac52da25d1 | 1 | Map OU structure |
| 8e541e75-df1d-423f-b429-4bbf0403a338 | 2 | Nested groups within Tier Zero / High Value |
| 008792c0-4458-46a1-a10d-50cdaf95af1e | 1 | Non-default delegation on MicrosoftDNS container |
| 091995b9-7254-473a-996f-6b8368d20431 | 1 | Non-default members in Pre-Windows 2000 Compatible Access |
| b2280665-c91b-448c-8c0f-97d1f38b6f59 | 1 | Non-default permissions on IssuancePolicy nodes |
| 59744dfe-9411-4daf-b342-1203dc62acd4 | 2 | Non-Tier Zero accounts with SID History of Tier Zero accounts |
| d9e80a24-93a8-4847-b354-762b7ac7510d | 1 | Non-Tier Zero accounts with WriteDACL on Tier Zero group |
| f02f57b9-ac94-4954-a698-4584457962eb | 2 | Non-Tier Zero owners of Tier Zero Entra groups |
| 2aeefd57-cbe7-4f0e-907f-86a97d7b723c | 3 | Non-Tier Zero Principals with ExecuteDCOM privileges on Domain Controllers |
| 4baf1026-e64c-4e31-afeb-2090b8090130 | 1 | On-Prem Users synced to Entra Users that Own Entra Objects |
| 8569113b-e42e-49b0-a968-53bcf0ccd970 | 1 | On-Prem Users synced to Entra Users with Azure RM Roles (direct) |
| de717635-d31f-4fbd-930b-b4dac0f22118 | 2 | On-Prem Users synced to Entra Users with Entra Admin Roles (direct) |
| 609d648f-7fb8-42d3-ad99-626f9ce1f121 | 2 | On-Prem Users synced to Entra Users with Entra Admin Roles (group delegated) |
| edb575df-2048-4ef0-a0e4-168544a496e9 | 1 | On-Prem Users synced to Entra Users with Entra Group Membership |
| 977bec40-565c-40b8-90c8-e3e122c291cd | 4 | Paths from Domain Users to Tier Zero / High Value targets |
| 928acc23-ee4c-40a5-bde7-64c05cc1491d | 1 | PKI hierarchy |
| 215b98e2-14db-4d37-ba97-1467b42c5910 | 1 | Principals with control of Entra ID SSO accounts |
| ef2eae0c-20e2-4c29-998f-faab9eb03b41 | 1 | Principals with control of KRBTGT accounts |
| d03ea1ef-70f0-439b-b1ef-d7f94ceb2af3 | 1 | Principals with DES-only Kerberos authentication |
| 8fb3214a-5a75-4ecd-b293-c121abd94b4b | 1 | Principals with foreign domain group membership |
| ab900835-b2b8-4674-87b4-8b5141e80439 | 1 | Principals with passwords stored using reversible encryption |
| ca329573-2157-41da-ab17-4d122c54b11d | 1 | Principals with weak supported Kerberos encryption types |
| 07e94492-71aa-4665-ab8c-e7aec25906cd | 1 | Public Key Services container |
| b9a330ae-1d89-44d4-8f74-9ca18e93eb92 | 1 | Servers where Domain Users can RDP |
| e370a01d-c129-4f19-b88d-9479cbe00028 | 4 | Shortest paths from Owned objects |
| f40cb34b-5ec7-44bc-9aa8-a200a4a41f22 | 2 | Shortest paths to Domain Admins |
| bd163361-1e05-47c7-908b-962aef251535 | 2 | Shortest paths to Domain Admins from Kerberoastable users |
| 16a9e47b-45f8-4514-b409-771bb5186142 | 2 | Shortest paths to systems trusted for unconstrained delegation |
| 237aac58-8641-4703-a9f7-001d69546fd8 | 5 | Shortest paths to Tier Zero / High Value targets |
| 7e56f2e7-79c3-4f0d-aa3e-14cf3de7ab73 | 1 | Smart card accounts with passwords not rotated in over 1 year |
| 1bfe2d75-0a51-4dbe-abc6-178cc0e4476f | 2 | Synced Entra Users with Entra Admin Role approval (direct) |
| ead56ecb-fb88-427c-8f39-75e774bb9a0a | 2 | Synced Entra Users with Entra Admin Role approval (group delegated) |
| ea82e359-725c-4881-83e9-35007e859cf5 | 2 | Synced Entra Users with Entra Admin Role direct eligibility |
| bc610e20-e5c0-41f3-9e8e-7378f87a3f71 | 2 | Synced Entra Users with Entra Admin Roles group delegated eligibility |
| 867f9f17-c149-4c4b-ad84-9a807622ff8c | 2 | Tier Zero / High Value enabled users not requiring smart card authentication |
| 20e07417-d286-4dca-a962-568f2b262f65 | 2 | Tier Zero / High Value external Entra ID users |
| 4eca1b69-00a2-48a0-abb3-b94ea647cf6b | 2 | Tier Zero / High Value users with non-expiring passwords |
| e9613406-e346-410b-a033-690a6cf0c708 | 4 | Tier Zero accounts not members of Denied RODC Password Replication Group |
| 8641e593-f2f2-48ba-bd45-fbc86e9f632a | 2 | Tier Zero computers at risk of constrained delegation |
| 4dc97cf4-3c03-4fe6-8a8b-4f665c67e1e5 | 2 | Tier Zero computers at risk of resource-based constrained delegation |
| 13485477-f026-4b1f-906d-4f2e37364ba4 | 2 | Tier Zero computers not requiring inbound SMB signing |
| b6d6d0bf-130e-4719-996b-adc29bba36e9 | 3 | Tier Zero computers with passwords older than the default maximum password age |
| 27a6f917-8ed4-4e2e-9b38-41a4b6de1b14 | 2 | Tier Zero computers with the WebClient running |
| a87b558c-5746-4a90-9f83-c86e7b924a52 | 2 | Tier Zero computers with unsupported operating systems |
| 99d29ded-223a-442b-a0e0-f8b5694c6441 | 4 | Tier Zero principals not owned by Tier Zero |
| 82ce5e2e-415b-489d-b891-304e8bb25998 | 2 | Tier Zero principals without AdminSDHolder protection |
| 5e0d69b1-37d1-43ae-ac5d-f297f312fab5 | 2 | Tier Zero users with passwords not rotated in over 1 year |
| 23bdc2ad-6739-4b2b-85d3-258e3f424eb2 | 3 | Users which do not require password to authenticate |
| 8d94d3f3-3d53-4939-a206-3c0a4dd3f646 | 3 | Users with logon scripts |
| 212c2a98-53d9-4dfa-b177-42c601452dd1 | 1 | Users with non-expiring passwords |
| be70d1bd-b7eb-40b0-971c-eefc50eca032 | 1 | Users with passwords not rotated in over 1 year |
| 9486e0e6-2617-4595-b969-cf57ca21fc86 | 1 | Workstations where Domain Users can RDP |

</details>

## Revision decisions

Compared the 237 GUIDs in the supplied SpecterOps YAML snapshot with the embedded library. Keep the higher embedded revision for each of the 86 differing bodies below. The older snapshot does not establish a correction. The flags compare numeric LIMIT values, text on RETURN lines and sequences of selected clauses after stripping line comments. They can include formatting differences and are not a semantic comparison. Other text means all three checks matched while the body differed.

<details><summary>86 retained revisions</summary>

| ID | Embedded | Snapshot | Changed text indicators |
| --- | ---: | ---: | --- |
| 004374c9-4a81-4884-9837-c75dad71fa83 | 2 | 1 | Other text |
| 018c2b45-e30f-47d8-a751-22419c3d0736 | 3 | 1 | Other text |
| 04b34186-0a88-4b1c-90c1-2c4bea2adadd | 2 | 1 | Other text |
| 05e2a94b-5ee6-47ec-b715-3982f30af01b | 2 | 1 | Other text |
| 08c20218-f4bc-49be-bad7-498b1053b302 | 2 | 1 | Other text |
| 093a8e04-4f79-4264-a64b-4e52a630cd0d | 2 | 1 | numeric cap, return line, clause sequence |
| 0ac20b7a-31df-4f3a-b2bd-3eecd541fcaa | 2 | 1 | Other text |
| 0d65c62e-bd77-4027-b967-fb36690739c9 | 2 | 1 | Other text |
| 10d0ee8e-17ec-4f6c-9b94-8dffe548f9d4 | 4 | 2 | return line, clause sequence |
| 13485477-f026-4b1f-906d-4f2e37364ba4 | 2 | 1 | Other text |
| 183fb320-f3ae-4ab3-a090-3f9a7db692e1 | 2 | 1 | Other text |
| 18a83a17-b451-4343-acfe-7620516e2968 | 2 | 1 | Other text |
| 1d9c6ae3-38fc-4089-b5ad-fc3be0fa8eec | 3 | 2 | Other text |
| 20e07417-d286-4dca-a962-568f2b262f65 | 2 | 1 | Other text |
| 237aac58-8641-4703-a9f7-001d69546fd8 | 5 | 3 | Other text |
| 2710401a-c4c2-4d2c-9edb-d7625045f2e8 | 2 | 1 | Other text |
| 27a6f917-8ed4-4e2e-9b38-41a4b6de1b14 | 2 | 1 | Other text |
| 2aeefd57-cbe7-4f0e-907f-86a97d7b723c | 3 | 1 | Other text |
| 2b9fb71e-73ad-4061-a2df-40c7132b044d | 2 | 1 | Other text |
| 350b8b8a-ea4c-44f3-874b-c9316de6c41b | 2 | 1 | Other text |
| 3da9d14a-f1cb-4df7-b3da-8d73ff5c401b | 2 | 1 | Other text |
| 3dc73dd8-4873-4aeb-a88f-56a58c77f512 | 4 | 3 | Other text |
| 3df24d92-dd12-4125-811b-e696b098f60e | 3 | 2 | Other text |
| 3dfd0843-1ff9-4c21-aa67-feae08d109de | 3 | 2 | numeric cap |
| 3f0fa2f3-fbdf-42c0-9e7d-97e689009161 | 3 | 2 | Other text |
| 41a9df23-99ab-40dd-a965-2ea89db96823 | 2 | 1 | Other text |
| 42a856fc-257a-4142-9592-ca95fd49e579 | 2 | 1 | clause sequence |
| 4316eaf1-6af0-4879-8f55-ac2633a711c3 | 3 | 2 | Other text |
| 469dc0f3-71b8-41b0-a03b-b4af7874665d | 4 | 2 | Other text |
| 47845724-94bc-4b68-944b-1114d230fc0c | 2 | 1 | Other text |
| 49db8edc-8421-438f-b97b-23c042959bef | 2 | 1 | Other text |
| 4a8f2e1c-3b6d-4e7a-9f1b-2c5d8e0a3f7b | 2 | 1 | Other text |
| 4c1e0137-5b7f-48d8-bd09-9db7674bca61 | 3 | 1 | Other text |
| 4dc97cf4-3c03-4fe6-8a8b-4f665c67e1e5 | 2 | 1 | Other text |
| 4eca1b69-00a2-48a0-abb3-b94ea647cf6b | 2 | 1 | Other text |
| 53e73ae0-985e-4508-a82e-696d654f9538 | 3 | 2 | Other text |
| 543eb01d-9fa3-4b8f-a936-b46bbfdaa2ae | 2 | 1 | Other text |
| 58089b28-54e0-4fd2-bf66-3db480b00e2f | 5 | 3 | Other text |
| 5862dc4e-6f6f-4321-9474-d838968495ed | 4 | 3 | numeric cap, return line, clause sequence |
| 59744dfe-9411-4daf-b342-1203dc62acd4 | 2 | 1 | Other text |
| 5ba7ad73-b6a3-4f18-8818-74e2088beb39 | 2 | 1 | Other text |
| 5e0d69b1-37d1-43ae-ac5d-f297f312fab5 | 2 | 1 | Other text |
| 60ff7c58-a98e-4bc1-9e32-8378d2db0c43 | 4 | 3 | Other text |
| 6d51e4dc-e1ad-477a-b6c6-324f18f03120 | 2 | 1 | Other text |
| 72550bcb-3c4f-463d-8973-91a49163dc5a | 2 | 1 | Other text |
| 74daaebe-6040-4f7a-9c9a-416faf73dcc3 | 2 | 1 | Other text |
| 79f8d8f9-8291-4bf7-a13a-15989018075f | 2 | 1 | Other text |
| 82ce5e2e-415b-489d-b891-304e8bb25998 | 2 | 1 | Other text |
| 860d5c2d-84fe-4c85-80de-e0a9badbd0e7 | 2 | 1 | Other text |
| 8641e593-f2f2-48ba-bd45-fbc86e9f632a | 2 | 1 | Other text |
| 867f9f17-c149-4c4b-ad84-9a807622ff8c | 2 | 1 | Other text |
| 8b61bf34-5256-47e5-a5a8-370e8ddc3f90 | 2 | 1 | Other text |
| 8bd6fcf2-3f3c-414c-857a-4caf28e49def | 5 | 2 | numeric cap |
| 8d94d3f3-3d53-4939-a206-3c0a4dd3f646 | 3 | 2 | clause sequence |
| 8e541e75-df1d-423f-b429-4bbf0403a338 | 2 | 1 | Other text |
| 92aa81d6-b08e-4abb-ae39-ecbe5735a74c | 2 | 1 | clause sequence |
| 92f269ee-3727-4ffa-947b-aad492ac0fa2 | 2 | 1 | return line, clause sequence |
| 93890f88-df2c-4167-a945-a53961d08d00 | 2 | 1 | numeric cap, clause sequence |
| 944cecfe-519b-4318-b226-e8520161b454 | 6 | 5 | Other text |
| 95bec736-86ef-4017-8465-9b9b66548b17 | 2 | 1 | Other text |
| 9654c0d4-f1e8-4393-a2d1-53a5554a9de8 | 2 | 1 | Other text |
| 96e86fb9-4cd6-4df3-81a6-e36fd7a34614 | 2 | 1 | Other text |
| 977bec40-565c-40b8-90c8-e3e122c291cd | 4 | 2 | Other text |
| 99d29ded-223a-442b-a0e0-f8b5694c6441 | 4 | 3 | Other text |
| 9c7c2b1d-6ffb-46ee-8b92-89237f7c7ef3 | 2 | 1 | Other text |
| a334f21a-3d7f-448e-b7ea-1465a3127bce | 3 | 1 | Other text |
| a87b558c-5746-4a90-9f83-c86e7b924a52 | 2 | 1 | Other text |
| a8b6ec67-21aa-4dd2-8906-47bb81bf5262 | 2 | 1 | Other text |
| a950fdab-5934-4c69-a88b-e2e0e3da9d52 | 2 | 1 | Other text |
| b6d6d0bf-130e-4719-996b-adc29bba36e9 | 3 | 2 | Other text |
| bab9fbec-7a46-4c1e-902e-a1b53a454610 | 3 | 2 | Other text |
| c88bfab4-3da0-4b36-b71d-7b324ebd2243 | 2 | 1 | Other text |
| cb0b1591-5c3e-45f1-afb7-984e5ad865d0 | 2 | 1 | Other text |
| cb8cf96e-21c9-422b-9439-390a13446ca6 | 3 | 2 | Other text |
| d1779573-7ad5-4a78-a5e5-9dd53a1eb1a1 | 2 | 1 | Other text |
| d65a801f-d3ef-4b7e-8030-99ebfd6dad12 | 2 | 1 | Other text |
| dfaa8e8f-2c79-4e92-a291-b1347f6e83b0 | 6 | 4 | Other text |
| e370a01d-c129-4f19-b88d-9479cbe00028 | 4 | 3 | Other text |
| e6da7800-ae06-41cb-80a6-d5421ab2143a | 3 | 2 | Other text |
| e7e9a927-3f34-42c7-b921-d8bcf626011e | 4 | 3 | Other text |
| e7f703b3-5dba-4aef-8346-4d589be2c828 | 3 | 2 | Other text |
| e9613406-e346-410b-a033-690a6cf0c708 | 4 | 2 | Other text |
| ebc79aa4-e816-4be8-93fe-a0b30dbc771d | 3 | 2 | Other text |
| f02f57b9-ac94-4954-a698-4584457962eb | 2 | 1 | Other text |
| f046e95a-5f84-4e83-bcda-6e83f3d8e21a | 2 | 1 | Other text |
| f2d09c94-b6f2-4901-9a2d-f8bacd61edc7 | 2 | 1 | Other text |

</details>

| Snapshot-only ID | Revision | Platform | Decision |
| --- | ---: | --- | --- |
| 310b3626-f8e6-4ab0-832c-72df6048597f | 1 | Active Directory | Hold for provenance and license review |
| 5ee2f40e-a55c-4140-ab8a-91746ba3752b | 1 | Active Directory | Hold for provenance and license review |
| ab14e9dc-996c-4737-878c-583c19cdbf5a | 1 | Active Directory | Hold for provenance and license review |
| fd35e3d8-0c74-4b5a-a847-c0dd1f1c9f19 | 1 | Active Directory | Hold for provenance and license review |

## Historical baseline · 3.3.6

All **322** catalog IDs are unique and resolve to embedded reports. The report data is unchanged from 0.3.5. This is a static comparison and local restore test. No report was sent to a graph.

## Source comparison

The reference is the supplied SpecterOps skills ZIP, under `plugins/bloodhound/references/query-snapshots/bloodhound-query-library/queries/`. The snapshot has 237 distinct YAML GUIDs. It is a point-in-time comparison, not a complete list of all current BloodHound queries. Match by GUID, normalize CRLF to LF and trim outer whitespace. Internal spaces and comments count as differences.

| Embedded vs snapshot | Same text | Different text | Total |
| --- | ---: | ---: | ---: |
| Same revision | 135 | 7 | 142 |
| Higher embedded revision | 5 | 86 | 91 |
| Total matched | 140 | 93 | 233 |

Of 89 embedded IDs without a match, 64 are syntax examples and 25 are other reports. Four snapshot IDs have no embedded match. Review provenance and licensing before considering additions. Different text alone does not establish a defect.

## 3.3.9 verification

The embedded catalog and reports are byte-identical to 3.3.8. All 322 IDs and both duplicate pairs remain available. Details cross-reference identical bodies. The 132 entries without summaries or review notes now have generated descriptions based on existing metadata and estimated output. Individually reviewed descriptions remain a follow-up.

For the seven same-revision differences below, a second comparison ignored line comments and whitespace outside quoted strings. The resulting token sequences matched in all seven cases. All 86 different-revision text differences still differed after that check. This comparison does not prove runtime equivalence. No source was replaced.

## Original review queue

1. **Seven graph-changing syntax examples** consist of one creation, four property or label updates and two deletions. The library flags these by reviewed ID. The preview warns and opening them requires confirmation. Clipboard output remains unchanged. One deletion example lacks RETURN, so a RETURN-only completeness test would misclassify it.
2. **Seven same-revision differences** deserve source review first. Their ID prefixes are 5b7c14af, 43481dea, d263e621, 5993208e, 3ceca01a, 3beb1260 and 912454f1. Compare comments and formatting separately from behavior before revising anything.
3. **Two identical-body pairs** have prefixes 977bec40 / 469dc0f3 and 912aad59 / 5eb3e516. Retain all four IDs to preserve saved references.
4. **132 reports** have neither an embedded summary nor fallback review note. Of 149 missing summaries, 17 have fallback notes.
5. **155 reports** contain a numeric LIMIT token. This simple text check says nothing about total work or whether a cap would be appropriate. Review expected result shape first.

Snapshot-only IDs are ab14e9dc-996c-4737-878c-583c19cdbf5a, 5ee2f40e-a55c-4140-ab8a-91746ba3752b, fd35e3d8-0c74-4b5a-a847-c0dd1f1c9f19 and 310b3626-f8e6-4ab0-832c-72df6048597f.

## Per-report comparison

Search the HTML for the ID to locate the source. “Docs example” identifies the local syntax category. It does not certify a text match with the documentation.

| Report ID | Embedded revision | Snapshot revision | Comparison |
| --- | ---: | ---: | --- |
| a334f21a-3d7f-448e-b7ea-1465a3127bce | 3 | 1 | Text differs |
| 469dc0f3-71b8-41b0-a03b-b4af7874665d | 4 | 2 | Text differs |
| 49db8edc-8421-438f-b97b-23c042959bef | 2 | 1 | Text differs |
| 944cecfe-519b-4318-b226-e8520161b454 | 6 | 5 | Text differs |
| 1d9c6ae3-38fc-4089-b5ad-fc3be0fa8eec | 3 | 2 | Text differs |
| 6b1fcfb6-b010-41a2-9d31-f9872fe994ff | 1 | 1 | Same text |
| 7c50f724-c467-4005-8e3f-9a6ce1461db0 | 1 | 1 | Same text |
| 9b8b9c18-f8c6-4c54-a20f-de0f7a7edbe0 | 3 | 3 | Same text |
| e7e9a927-3f34-42c7-b921-d8bcf626011e | 4 | 3 | Text differs |
| 018c2b45-e30f-47d8-a751-22419c3d0736 | 3 | 1 | Text differs |
| c902d3b4-1a75-4335-acd7-28246dab746d | 1 | 1 | Same text |
| fcaa5ffc-3d22-481f-a2a2-18a4eec30058 | 1 | 1 | Same text |
| 3f87e0b0-fc06-4986-a94c-e08781253dc8 | 1 | 1 | Same text |
| 2b9fb71e-73ad-4061-a2df-40c7132b044d | 2 | 1 | Text differs |
| 4c1e0137-5b7f-48d8-bd09-9db7674bca61 | 3 | 1 | Text differs |
| d1779573-7ad5-4a78-a5e5-9dd53a1eb1a1 | 2 | 1 | Text differs |
| 6e9beb8a-ad14-43de-bda1-644d174a5906 | 1 | 1 | Same text |
| 543eb01d-9fa3-4b8f-a936-b46bbfdaa2ae | 2 | 1 | Text differs |
| 4e8429f9-cba2-41e9-bac6-0c42f96b2c57 | 1 | 1 | Same text |
| 1d75a21e-0d34-40c5-9360-281b60737d87 | 2 | 2 | Same text |
| 3dfd0843-1ff9-4c21-aa67-feae08d109de | 3 | 2 | Text differs |
| 251fc893-7a6b-4a0a-8650-9d5408d38c3c | 2 | 2 | Same text |
| b005669c-d8af-47ae-a0f1-4f36cd5334ab | 1 | 1 | Same text |
| 92aa81d6-b08e-4abb-ae39-ecbe5735a74c | 2 | 1 | Text differs |
| 02202726-d86d-46c2-891c-9770c635f76f | 1 | 1 | Same text |
| dde133d2-b4d2-4de9-a656-905f3bf066f3 | 1 | 1 | Same text |
| c1bb109e-e6a4-4c91-864f-f78e1e42615e | 3 | 3 | Same text |
| 268d3d26-5bc2-4820-a6ed-09d20f3d5413 | 1 | 1 | Same text |
| 19fc5acd-e30a-4038-a5b5-2e0494f93373 | 2 | 2 | Same text |
| e7f703b3-5dba-4aef-8346-4d589be2c828 | 3 | 2 | Text differs |
| c561c4f8-ea45-453f-85a2-3fc2e20e7f8c | 1 | 1 | Same text |
| e4f2eada-8a89-4ba9-89eb-abbee4efbc7a | 1 | 1 | Same text |
| f5f2455e-afdc-4708-9a34-98f539ce52d8 | 4 | 3 | Same text |
| 37854ce4-5ae3-4005-a2a7-40a729b316cf | 1 | 1 | Same text |
| aea7ac64-1f51-407b-b0ee-19fd30075794 | 1 | 1 | Same text |
| 52490ad1-42b8-416b-ac38-4a45cbe4d73c | 1 | — | No ID match |
| 5993208e-6189-40e6-be03-c23c872d0ca4 | 1 | 1 | Text differs |
| e303498f-e3d4-489d-8a34-b68e187bc4e7 | 1 | 1 | Same text |
| ad716465-61d5-4d29-a63c-572021d46c65 | 1 | — | No ID match |
| 370e66f8-d85d-4856-9dc6-f86be1d26119 | 1 | — | No ID match |
| b1c2fc7d-61fd-4047-81dc-42e75bea35b1 | 2 | — | No ID match |
| 8172d52c-a975-49bd-9180-5b6efc59c9ab | 1 | 1 | Same text |
| 2710401a-c4c2-4d2c-9edb-d7625045f2e8 | 2 | 1 | Text differs |
| 275d2d58-0cad-4cad-8103-e0874cece666 | 1 | 1 | Same text |
| bba7985e-f32a-4c62-b1b0-0365bf1455e6 | 1 | 1 | Same text |
| 8bd6fcf2-3f3c-414c-857a-4caf28e49def | 5 | 2 | Text differs |
| 252ab5f8-0c96-470e-932a-66840914bdf6 | 1 | 1 | Same text |
| f4b3243f-2a3c-497d-832f-352abde9b0a2 | 1 | 1 | Same text |
| c751f95c-8bb0-4be4-b027-84f5709c91d2 | 2 | 1 | Same text |
| fd32470e-a57e-4056-9383-7a0e2802194f | 1 | 1 | Same text |
| 3ceca01a-226e-4e61-8692-a4b4611f2af0 | 1 | 1 | Text differs |
| 15c5ff3b-856c-44d1-a731-a8cb72512dd1 | 1 | 1 | Same text |
| 45f949ca-ab69-43a4-adb2-796f9548beff | 1 | 1 | Same text |
| 183fb320-f3ae-4ab3-a090-3f9a7db692e1 | 2 | 1 | Text differs |
| 0596dba7-9180-49a0-aa54-00243240037c | 1 | 1 | Same text |
| b6c75830-f4d1-4c9d-b1ad-105687ee6990 | 1 | — | No ID match |
| 0fc16935-14b7-4859-9a2a-a191daa4c081 | 1 | 1 | Same text |
| 94d7d765-6837-4eb8-aa33-e1c9ef262cdc | 2 | 2 | Same text |
| 1f67e538-19d4-4020-89c8-5b39b31571bd | 2 | 2 | Same text |
| 14ab4eaa-b73b-49c4-b2d1-1e020757c995 | 1 | 1 | Same text |
| 3df24d92-dd12-4125-811b-e696b098f60e | 3 | 2 | Text differs |
| a26372f4-2e92-49f6-8993-6657fbc1569a | 2 | 2 | Same text |
| 92f269ee-3727-4ffa-947b-aad492ac0fa2 | 2 | 1 | Text differs |
| 76d8e61d-7a86-40ff-8a85-fd37f1e2563f | 1 | 1 | Same text |
| 74440269-eb41-476b-8dec-b4095569b029 | 1 | 1 | Same text |
| e6d6b5da-89da-4514-a409-2d6e368397da | 1 | 1 | Same text |
| 6d51e4dc-e1ad-477a-b6c6-324f18f03120 | 2 | 1 | Text differs |
| 2570e359-dec1-419d-b0dc-a204bd64ee42 | 1 | 1 | Same text |
| d819b346-b285-4e82-8d8d-2798d34716e2 | 1 | 1 | Same text |
| 10b363f9-09c0-4317-9040-083ebbbf8e71 | 1 | 1 | Same text |
| d527c445-aa1b-41cb-9a19-98cb24854528 | 1 | 1 | Same text |
| 77a708b8-962e-4c3d-ad70-e994126aaeba | 1 | 1 | Same text |
| c8dd3479-8063-450a-9456-557bc5f39e10 | 2 | 2 | Same text |
| 3f0fa2f3-fbdf-42c0-9e7d-97e689009161 | 3 | 2 | Text differs |
| 396c7b67-fb5d-4c04-bb13-8007f0dfc9b1 | 2 | 2 | Same text |
| d43a7bdc-33c6-4a39-a3bb-24115749e595 | 1 | 1 | Same text |
| aa4bfa95-e7b9-4d56-8f35-f34f04d7b6f4 | 1 | 1 | Same text |
| 093a8e04-4f79-4264-a64b-4e52a630cd0d | 2 | 1 | Text differs |
| 622bf05c-b34b-4538-9a1e-524a2f6f58b0 | 1 | 1 | Same text |
| 5862dc4e-6f6f-4321-9474-d838968495ed | 4 | 3 | Text differs |
| 185c5010-8d4f-4f9b-b24e-831707dddfca | 1 | 1 | Same text |
| 8fbb372e-f3fd-4fc8-a362-06d6315812c9 | 1 | — | No ID match |
| a9ddca74-feeb-4dbf-8b0f-de08b3cfa8a6 | 1 | 1 | Same text |
| 51107ad1-f0bc-43d3-a561-5cee471ca196 | 1 | 1 | Same text |
| d06d3b14-0318-4fa9-9639-4b79ccaf3c2c | 1 | 1 | Same text |
| 5cf1f354-80d4-420e-bc4b-424fabc21a56 | 1 | 1 | Same text |
| e3f2b53a-7ce6-4e52-9c74-68b69338288b | 1 | 1 | Same text |
| d65a801f-d3ef-4b7e-8030-99ebfd6dad12 | 2 | 1 | Text differs |
| 860d5c2d-84fe-4c85-80de-e0a9badbd0e7 | 2 | 1 | Text differs |
| e2f3fd0a-1df2-4089-b0a4-272ad6e369a9 | 1 | 1 | Same text |
| 4b42513c-f89d-47ff-8d98-908af49d2b48 | 1 | 1 | Same text |
| 799ea3ce-572b-4594-98c4-041aa2ae6176 | 1 | 1 | Same text |
| a2444d99-10b5-412d-8fea-4b063cfddd2c | 1 | 1 | Same text |
| f39c4953-ae92-4d67-bb50-eb1a161d4d3f | 1 | 1 | Same text |
| 815ff190-f6f3-4757-a516-2f4bf589b705 | 2 | 2 | Same text |
| f2d09c94-b6f2-4901-9a2d-f8bacd61edc7 | 2 | 1 | Text differs |
| 1e1e6fdd-6973-4547-906c-a494b5fbdcba | 1 | 1 | Same text |
| 41a08d76-f8a5-4296-ad19-464c4c5c69fe | 1 | 1 | Same text |
| a950fdab-5934-4c69-a88b-e2e0e3da9d52 | 2 | 1 | Text differs |
| ebc79aa4-e816-4be8-93fe-a0b30dbc771d | 3 | 2 | Text differs |
| 79f8d8f9-8291-4bf7-a13a-15989018075f | 2 | 1 | Text differs |
| cb0b1591-5c3e-45f1-afb7-984e5ad865d0 | 2 | 1 | Text differs |
| 421921fa-bc0f-4659-9680-b7481adcb132 | 3 | 3 | Same text |
| 7d258d2d-a43d-4a90-85d7-71c946ae5fd7 | 1 | 1 | Same text |
| 3359a295-7cfd-491f-976b-c5a68647431c | 1 | 1 | Same text |
| 3da9d14a-f1cb-4df7-b3da-8d73ff5c401b | 2 | 1 | Text differs |
| 05e2a94b-5ee6-47ec-b715-3982f30af01b | 2 | 1 | Text differs |
| f046e95a-5f84-4e83-bcda-6e83f3d8e21a | 2 | 1 | Text differs |
| 97e05e67-5961-4aba-a8e7-fe5f92334035 | 1 | 1 | Same text |
| 86b0e862-88d6-4202-9fc1-009746d313f7 | 1 | 1 | Same text |
| f9b440b5-732c-4ed3-b6d2-83857db17e1a | 1 | 1 | Same text |
| 8c3e0811-a31b-45b4-a29d-1dce80fa2c5f | 1 | 1 | Same text |
| bb0f620d-6a55-4413-ac74-4c82905e8598 | 1 | 1 | Same text |
| 0768e810-1e1e-4319-a216-76d9c2058644 | 1 | 1 | Same text |
| d263e621-7f1b-4efb-ad25-098fc7d4fb72 | 1 | 1 | Text differs |
| 5b7c14af-b044-4812-ae7f-898c17325a10 | 1 | 1 | Text differs |
| 43481dea-6c9c-47f0-8a3a-0c012c1a811e | 1 | 1 | Text differs |
| 08c20218-f4bc-49be-bad7-498b1053b302 | 2 | 1 | Text differs |
| 72550bcb-3c4f-463d-8973-91a49163dc5a | 2 | 1 | Text differs |
| 71972f3c-b32d-4023-a841-5cc8cc1c1867 | 1 | 1 | Same text |
| 96e70597-2d74-4503-a624-f1e30b642894 | 2 | 1 | Same text |
| 1c1435b1-bad0-49f2-ba7d-932e047c0af4 | 1 | 1 | Same text |
| 140a68eb-d21c-4b75-971f-309225fb2d75 | 1 | 1 | Same text |
| a4ae2e54-aad3-4bfd-a12d-90cb8a9cbc86 | 1 | 1 | Same text |
| 0677b70c-4e04-4e89-a6a2-f5764604a6a7 | 1 | 1 | Same text |
| 8483bf5b-89f1-4723-abb2-c48295f6393e | 1 | 1 | Same text |
| 2af855bc-f48f-4b22-9839-627d8231e425 | 1 | 1 | Same text |
| 78d59fe1-e1a0-4813-adc9-c3c96ac08b66 | 2 | 1 | Same text |
| 37d9fc78-0c4c-4ef8-bf01-0722a8458ae9 | 1 | — | No ID match |
| ebc77984-1ceb-4ed2-a395-ce1067847941 | 2 | 2 | Same text |
| 1867abf8-08e3-4ea8-8f65-8366079d35c4 | 1 | 1 | Same text |
| 62722d5f-bd93-4d11-beeb-9be261827e4e | 1 | 1 | Same text |
| 74d7993c-24af-4df7-8402-5c6fb22d088c | 1 | 1 | Same text |
| b70a6512-21e1-4d6e-926a-fba44646085d | 1 | 1 | Same text |
| b87899ce-3a51-401a-ae39-ef271b566e3d | 1 | 1 | Same text |
| 2e36c81b-25ed-40ba-afec-5f5f6443e095 | 1 | 1 | Same text |
| 60881923-296c-4702-adf7-a4f059dc9bb8 | 1 | 1 | Same text |
| 95bec736-86ef-4017-8465-9b9b66548b17 | 2 | 1 | Text differs |
| bf8701bb-964f-484e-98e9-6a5dc9a0b35f | 1 | — | No ID match |
| b6235820-4e0d-4dfa-af5b-729b5644feb5 | 1 | 1 | Same text |
| d7a180c8-5624-4fc1-a407-deeb2ad3054c | 1 | 1 | Same text |
| 327ef6a5-bfa8-4c92-b35a-d3df85264a24 | 1 | 1 | Same text |
| a9a78633-0cf1-4ab1-9152-dbfc8aab362f | 1 | 1 | Same text |
| 82191294-bc75-4053-8646-f5be4ceb2a24 | 2 | — | No ID match |
| 361c044c-e76b-4969-a27c-c08ca588f1b1 | 1 | — | No ID match |
| a1afd8a8-bdb2-466f-b876-c470521f5055 | 2 | — | No ID match |
| 372579b2-a671-4697-a771-a9d32c5c61da | 1 | — | No ID match |
| e6da7800-ae06-41cb-80a6-d5421ab2143a | 3 | 2 | Text differs |
| 9907b208-494c-4ba6-846d-485e6de14e17 | 1 | 1 | Same text |
| 42a856fc-257a-4142-9592-ca95fd49e579 | 2 | 1 | Text differs |
| cb8cf96e-21c9-422b-9439-390a13446ca6 | 3 | 2 | Text differs |
| 8ff729ab-74e2-44a7-b02b-e9a81137c44b | 1 | — | No ID match |
| 1b3ae310-ffa7-4ce5-a37f-6111aef600c8 | 1 | 1 | Same text |
| 3408ccaf-1f42-4c10-b09a-e986661f84d7 | 1 | 1 | Same text |
| c88bfab4-3da0-4b36-b71d-7b324ebd2243 | 2 | 1 | Text differs |
| 350b8b8a-ea4c-44f3-874b-c9316de6c41b | 2 | 1 | Text differs |
| 18a83a17-b451-4343-acfe-7620516e2968 | 2 | 1 | Text differs |
| e1ec8c3d-14c4-425a-b6fb-d401633b915d | 1 | 1 | Same text |
| 23665310-99fc-4a14-b00c-1739cad3a6be | 1 | — | No ID match |
| 4dabcb63-f521-47ae-ab19-63c728e3d0ec | 2 | — | No ID match |
| 8f14084b-5065-43d8-865a-a6ac52da25d1 | 1 | 1 | Same text |
| d7d7e8c6-971c-48ca-a77e-92228ed01402 | 1 | — | No ID match |
| aacb8a10-e2ab-4ba1-a6c5-f2896502299e | 1 | — | No ID match |
| 3fa47036-3999-410a-834c-680ec8dfdd0b | 1 | — | No ID match |
| 5bd38b39-bdc9-4f4c-9463-fe0631904fe7 | 1 | — | No ID match |
| 97fb1310-d15d-4d63-82a2-8788056250f1 | 1 | 1 | Same text |
| 8e541e75-df1d-423f-b429-4bbf0403a338 | 2 | 1 | Text differs |
| f906e689-7d04-4051-b726-4ef45213d82c | 1 | 1 | Same text |
| 008792c0-4458-46a1-a10d-50cdaf95af1e | 1 | 1 | Same text |
| 091995b9-7254-473a-996f-6b8368d20431 | 1 | 1 | Same text |
| b2280665-c91b-448c-8c0f-97d1f38b6f59 | 1 | 1 | Same text |
| 59744dfe-9411-4daf-b342-1203dc62acd4 | 2 | 1 | Text differs |
| d9e80a24-93a8-4847-b354-762b7ac7510d | 1 | — | No ID match |
| 5ba7ad73-b6a3-4f18-8818-74e2088beb39 | 2 | 1 | Text differs |
| f02f57b9-ac94-4954-a698-4584457962eb | 2 | 1 | Text differs |
| 10d0ee8e-17ec-4f6c-9b94-8dffe548f9d4 | 4 | 2 | Text differs |
| 74daaebe-6040-4f7a-9c9a-416faf73dcc3 | 2 | 1 | Text differs |
| dbe1220a-2f30-4af1-8090-a79f347cb5ba | 1 | — | No ID match |
| 2aeefd57-cbe7-4f0e-907f-86a97d7b723c | 3 | 1 | Text differs |
| 41a9df23-99ab-40dd-a965-2ea89db96823 | 2 | 1 | Text differs |
| eeed0434-28e3-4d84-9dfb-9108d5997589 | 1 | 1 | Same text |
| 4baf1026-e64c-4e31-afeb-2090b8090130 | 1 | 1 | Same text |
| 8569113b-e42e-49b0-a968-53bcf0ccd970 | 1 | 1 | Same text |
| de717635-d31f-4fbd-930b-b4dac0f22118 | 2 | 2 | Same text |
| 609d648f-7fb8-42d3-ad99-626f9ce1f121 | 2 | 2 | Same text |
| edb575df-2048-4ef0-a0e4-168544a496e9 | 1 | 1 | Same text |
| 9e6e75b4-9ecc-45d4-a39b-b6427b813f0a | 1 | 1 | Same text |
| 3beb1260-61ad-42b5-819f-e1b619d28e22 | 1 | 1 | Text differs |
| bd0daafd-4256-4ce6-9b7f-a9e38509d81c | 1 | 1 | Same text |
| 5cdb7f28-37c4-4f12-9d3a-2e80f6b19ac7 | 2 | — | No ID match |
| d449c4f1-f807-45a8-91c5-0ffa2e1e8188 | 2 | — | No ID match |
| dac68fb7-ed87-4095-aaa8-d0d39e72ceff | 1 | — | No ID match |
| 977bec40-565c-40b8-90c8-e3e122c291cd | 4 | 2 | Text differs |
| 928acc23-ee4c-40a5-bde7-64c05cc1491d | 1 | 1 | Same text |
| 38a9c4c9-3d70-453f-a017-cbfd35ed9917 | 1 | 1 | Same text |
| 96e86fb9-4cd6-4df3-81a6-e36fd7a34614 | 2 | 1 | Text differs |
| 215b98e2-14db-4d37-ba97-1467b42c5910 | 1 | 1 | Same text |
| ef2eae0c-20e2-4c29-998f-faab9eb03b41 | 1 | 1 | Same text |
| adca90da-4298-4d05-92e0-2fc22676cd05 | 1 | 1 | Same text |
| d03ea1ef-70f0-439b-b1ef-d7f94ceb2af3 | 1 | 1 | Same text |
| c3f91e8b-4a72-4d5e-b6c1-9f3e2a8d7b04 | 1 | 1 | Same text |
| 8fb3214a-5a75-4ecd-b293-c121abd94b4b | 1 | 1 | Same text |
| e569db13-ef1d-4b03-b3a2-5ee8efc8b283 | 1 | 1 | Same text |
| ab900835-b2b8-4674-87b4-8b5141e80439 | 1 | 1 | Same text |
| ca329573-2157-41da-ab17-4d122c54b11d | 1 | 1 | Same text |
| 07e94492-71aa-4665-ab8c-e7aec25906cd | 1 | 1 | Same text |
| b9a330ae-1d89-44d4-8f74-9ca18e93eb92 | 1 | 1 | Same text |
| 60ff7c58-a98e-4bc1-9e32-8378d2db0c43 | 4 | 3 | Text differs |
| 6395428d-2deb-404b-85b5-edbac3a6e05d | 1 | 1 | Same text |
| 912454f1-75a3-4813-b3df-7bddac0ff00d | 1 | 1 | Text differs |
| 58089b28-54e0-4fd2-bf66-3db480b00e2f | 5 | 3 | Text differs |
| 004374c9-4a81-4884-9837-c75dad71fa83 | 2 | 1 | Text differs |
| 0ac20b7a-31df-4f3a-b2bd-3eecd541fcaa | 2 | 1 | Text differs |
| 47845724-94bc-4b68-944b-1114d230fc0c | 2 | 1 | Text differs |
| 8b61bf34-5256-47e5-a5a8-370e8ddc3f90 | 2 | 1 | Text differs |
| 53e73ae0-985e-4508-a82e-696d654f9538 | 3 | 2 | Text differs |
| bab9fbec-7a46-4c1e-902e-a1b53a454610 | 3 | 2 | Text differs |
| e370a01d-c129-4f19-b88d-9479cbe00028 | 4 | 3 | Text differs |
| dfaa8e8f-2c79-4e92-a291-b1347f6e83b0 | 6 | 4 | Text differs |
| 22dd14ca-2893-45ae-b07a-1b9868e93772 | 1 | — | No ID match |
| 4785b305-c101-461c-80fc-3fb3ff67a8ce | 3 | 3 | Same text |
| f40cb34b-5ec7-44bc-9aa8-a200a4a41f22 | 2 | 2 | Same text |
| bd163361-1e05-47c7-908b-962aef251535 | 2 | 2 | Same text |
| 3dc73dd8-4873-4aeb-a88f-56a58c77f512 | 4 | 3 | Text differs |
| 16a9e47b-45f8-4514-b409-771bb5186142 | 2 | 2 | Same text |
| 237aac58-8641-4703-a9f7-001d69546fd8 | 5 | 3 | Text differs |
| 7e56f2e7-79c3-4f0d-aa3e-14cf3de7ab73 | 1 | 1 | Same text |
| 1bfe2d75-0a51-4dbe-abc6-178cc0e4476f | 2 | 2 | Same text |
| ead56ecb-fb88-427c-8f39-75e774bb9a0a | 2 | 2 | Same text |
| ea82e359-725c-4881-83e9-35007e859cf5 | 2 | 2 | Same text |
| bc610e20-e5c0-41f3-9e8e-7378f87a3f71 | 2 | 2 | Same text |
| 867f9f17-c149-4c4b-ad84-9a807622ff8c | 2 | 1 | Text differs |
| 20e07417-d286-4dca-a962-568f2b262f65 | 2 | 1 | Text differs |
| 4eca1b69-00a2-48a0-abb3-b94ea647cf6b | 2 | 1 | Text differs |
| e9613406-e346-410b-a033-690a6cf0c708 | 4 | 2 | Text differs |
| 4316eaf1-6af0-4879-8f55-ac2633a711c3 | 3 | 2 | Text differs |
| a8b6ec67-21aa-4dd2-8906-47bb81bf5262 | 2 | 1 | Text differs |
| 04b34186-0a88-4b1c-90c1-2c4bea2adadd | 2 | 1 | Text differs |
| 8641e593-f2f2-48ba-bd45-fbc86e9f632a | 2 | 1 | Text differs |
| 4dc97cf4-3c03-4fe6-8a8b-4f665c67e1e5 | 2 | 1 | Text differs |
| 13485477-f026-4b1f-906d-4f2e37364ba4 | 2 | 1 | Text differs |
| b6d6d0bf-130e-4719-996b-adc29bba36e9 | 3 | 2 | Text differs |
| 27a6f917-8ed4-4e2e-9b38-41a4b6de1b14 | 2 | 1 | Text differs |
| a87b558c-5746-4a90-9f83-c86e7b924a52 | 2 | 1 | Text differs |
| 0d65c62e-bd77-4027-b967-fb36690739c9 | 2 | 1 | Text differs |
| 9c7c2b1d-6ffb-46ee-8b92-89237f7c7ef3 | 2 | 1 | Text differs |
| 4a8f2e1c-3b6d-4e7a-9f1b-2c5d8e0a3f7b | 2 | 1 | Text differs |
| 99d29ded-223a-442b-a0e0-f8b5694c6441 | 4 | 3 | Text differs |
| 82ce5e2e-415b-489d-b891-304e8bb25998 | 2 | 1 | Text differs |
| 9654c0d4-f1e8-4393-a2d1-53a5554a9de8 | 2 | 1 | Text differs |
| 5e0d69b1-37d1-43ae-ac5d-f297f312fab5 | 2 | 1 | Text differs |
| 35b1206f-871b-44aa-a601-c5258060dfcf | 1 | 1 | Same text |
| 23bdc2ad-6739-4b2b-85d3-258e3f424eb2 | 3 | 1 | Same text |
| 8d94d3f3-3d53-4939-a206-3c0a4dd3f646 | 3 | 2 | Text differs |
| 93890f88-df2c-4167-a945-a53961d08d00 | 2 | 1 | Text differs |
| 212c2a98-53d9-4dfa-b177-42c601452dd1 | 1 | 1 | Same text |
| be70d1bd-b7eb-40b0-971c-eefc50eca032 | 1 | 1 | Same text |
| 9486e0e6-2617-4595-b969-cf57ca21fc86 | 1 | 1 | Same text |
| cf02ab7d-0244-5da7-a2e5-f7af5a279787 | 1 | — | Docs example |
| 0564cccb-bc17-5b9f-a653-3f4cebbe251e | 1 | — | Docs example |
| 912aad59-71ee-5670-a538-c6f3c1c7eb36 | 1 | — | Docs example |
| 59bd69b3-9150-534c-ad69-6b63aaf9d008 | 1 | — | Docs example |
| 49df25d3-9676-5cb7-aa13-34b75930e414 | 1 | — | Docs example |
| 768ff508-1cd3-5bb7-aae1-fbdc8d2bbafb | 1 | — | Docs example |
| 65313b7b-9d81-5b85-a30d-8a74288ad97b | 1 | — | Docs example |
| 6a0eded9-84bb-5eb8-aaf3-5b028dcdbf42 | 1 | — | Docs example |
| bddd0b82-f641-532a-a037-9b4430f6d57e | 1 | — | Docs example |
| 20c705c0-d935-5284-ab56-2d6347fe66a6 | 1 | — | Docs example |
| 43eb5995-7a66-5d87-aed0-174a897af38c | 1 | — | Docs example |
| 4caa9189-aaa6-59bc-ab39-b2d60730d4a9 | 1 | — | Docs example |
| 586dfc4f-67ab-5a4d-a578-eb1bafdee48d | 1 | — | Docs example |
| 7a9d8613-863d-5510-a301-91535c7fc6eb | 1 | — | Docs example |
| 34b27ec2-d5a6-5375-a37a-7b07fee4d0aa | 1 | — | Docs example |
| 77899ef5-7a33-50a9-a0ff-e4a04afc706b | 1 | — | Docs example |
| e12d274b-3c77-5ef5-a934-5e5ba7a51d8e | 1 | — | Docs example |
| d2178ead-9175-5659-a818-1808453a25f4 | 1 | — | Docs example |
| a497725f-dbab-5866-a524-e95b2ac49563 | 1 | — | Docs example |
| 3d4dc3b5-4885-5217-abd1-3c9744e7805f | 1 | — | Docs example |
| 3236f0ca-7492-5acb-aef4-a42d366c10ee | 1 | — | Docs example |
| 5d63adce-5442-500b-af94-57f5443f73ff | 1 | — | Docs example |
| 5ce374c7-6972-57a8-a6ad-ce7e536a866d | 1 | — | Docs example |
| cae472ac-d3e4-50b9-af9d-c8bdfb95715e | 1 | — | Docs example |
| 28adf1e4-ce20-581f-a62b-9c5f0531b143 | 1 | — | Docs example |
| 8d2f2d1b-d6d4-5faf-ab83-45adbb9681ca | 1 | — | Docs example |
| 7f9ec600-7e46-5777-a685-ac97c3422999 | 1 | — | Docs example |
| 2fadfab8-5a66-54b3-af03-f7fb8a362da9 | 1 | — | Docs example |
| 422a7341-6fae-5040-a2e9-81ed0f5123f4 | 1 | — | Docs example |
| c7bb6700-ca39-52c9-af69-c381ff037004 | 1 | — | Docs example |
| f42429bb-6f2c-5eeb-a60c-52d1aacd2d10 | 1 | — | Docs example |
| bcc7f6db-34b3-56c0-a37a-b81b3f8a6a97 | 1 | — | Docs example |
| 00639aac-7bac-551b-ab9f-5bd3872ede87 | 1 | — | Docs example |
| 8040b432-1308-5af9-a82f-6e799c750fce | 1 | — | Docs example |
| 8c713f5b-d8e5-5b7b-afac-31e993c21c2a | 1 | — | Docs example |
| b2983cb3-bbe9-514d-a512-ed8078014c4d | 1 | — | Docs example |
| 5b2451d2-11fc-5149-a627-eaffd79e82fd | 1 | — | Docs example |
| 39e4e1f1-3959-5027-ad86-d0f57ada73e9 | 1 | — | Docs example |
| efb97183-27e9-57d2-a31f-ab562bbbd2c1 | 1 | — | Docs example |
| df965d53-b3d8-5f73-ab80-2d20cb68899c | 1 | — | Docs example |
| cfce8b54-3aff-57a5-a0e1-cd3ec3d04628 | 1 | — | Docs example |
| b219a7b8-390e-5b72-a29f-e094a0d3d0ff | 1 | — | Docs example |
| 59ab730c-fceb-5150-a397-7259a51459a6 | 1 | — | Docs example |
| 6a239348-e3d2-5d6a-a1da-ddd7674b0bbb | 1 | — | Docs example |
| 05a4c51c-fcc8-5e91-a11a-a0f828866817 | 1 | — | Docs example |
| 2d161229-0b35-55b2-af6c-070bb85a2c48 | 1 | — | Docs example |
| fd1c0821-f839-54c0-ab21-72a3ead1b57f | 1 | — | Docs example |
| a280b70f-95be-53a2-a668-2c0919993816 | 1 | — | Docs example |
| 69ea32c2-7a4e-52fe-ac0b-ef1086d36944 | 1 | — | Docs example |
| dae79880-40fd-5388-ac1b-a8d99afaea17 | 1 | — | Docs example |
| 3ee76a8b-2a72-564a-a564-fedd0cf93130 | 1 | — | Docs example |
| 5f9ecb68-da2a-515a-af8a-e42ad2fc557f | 1 | — | Docs example |
| c1741fab-a06a-5dfc-ab6f-324dfbde9af2 | 1 | — | Docs example |
| 9f61ce14-6d98-5946-a43f-70dcdd0d57d5 | 1 | — | Docs example |
| 6326cfb8-6eeb-5f9b-a797-247246b8a058 | 1 | — | Docs example |
| 2dfa489d-954c-50f9-aa7e-77e69728347c | 1 | — | Docs example |
| 10f29795-cf1c-5e74-acd8-4454f1a36b85 | 1 | — | Docs example |
| 3480a171-f1fd-5d5f-a48b-f1136da19691 | 1 | — | Docs example |
| 3335baff-2053-5b7d-a39e-289edaaba956 | 1 | — | Docs example |
| d0722c4d-0a2f-54eb-adb4-ecbec634cb71 | 1 | — | Docs example |
| 685fbbd0-7af2-54f7-a6a2-ed889b16bce4 | 1 | — | Docs example |
| efca5a66-32f5-5e6b-a656-850d264ac5aa | 1 | — | Docs example |
| 64560134-019a-5a88-af35-fe085986f4bd | 1 | — | Docs example |
| 5eb3e516-b277-5d66-aaf0-daeb7b1222ed | 1 | — | Docs example |
