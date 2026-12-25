# AkasicDB Lite End User License Agreement (Draft)

> This document is a draft for legal review. It is not final contract text. Text in square brackets (`[ ]`) marks items that the Company must decide or that legal review must confirm. `[Legal review]` marks points that need a lawyer's review. The Korean version, `EULA.ko.md`, prevails (Article 19, paragraph 5); this English version has the same content.

*Last updated: [Month DD, YYYY]*

*Effective: [Month DD, YYYY]*

*Version: [1.0]*

This End User License Agreement (the "Agreement") applies between GraphAI, Co., Ltd. (주식회사 그래파이, the "Company") and the individual or legal entity that installs or uses AkasicDB Lite (the "Licensee").

By downloading, installing, running, or subscribing to the Software on AWS Marketplace, or by otherwise using the Software, the Licensee agrees to this Agreement. A Licensee who does not agree to this Agreement may not use the Software. A person who accepts this Agreement on behalf of a legal entity or organization represents that they have the authority to bind that entity or organization to this Agreement. [Legal review: whether this form of acceptance is valid. There is no separate acceptance step when the Software is downloaded from Docker Hub.]

## Article 1 (Purpose)

This Agreement sets out the terms for using AkasicDB Lite, which the Company provides free of charge, and the rights, obligations, and responsibilities of the Company and the Licensee.

## Article 2 (Definitions)

The following terms have these meanings in this Agreement.

1. "Software" means AkasicDB Lite, which the Company provides in binary form through the Official Channels. It is a database management system based on PostgreSQL 18 that combines relational data and in-memory vector search. The Software includes updates, patches, Documentation, configuration files, and scripts that the Company provides. For Third-Party Components, Article 7 takes precedence.
2. "Official Channels" means the `graphai/akasicdb-lite` image repository on Docker Hub, the AkasicDB Lite product on AWS Marketplace (an AMI in the Seoul region), and any other channel that the Company later designates and announces as an official channel.
3. "Documentation" means the installation, usage, and license materials that the Company provides with the Software or on its website.
4. "Third-Party Components" means software that is included in or provided with the Software and in which a party other than the Company holds the rights. This includes open-source software such as PostgreSQL and the operating system packages included in the Docker image and the AMI.
5. "Affiliate" means a legal entity that directly or indirectly controls the Licensee, is controlled by the Licensee, or is under common control with the Licensee. "Control" means ownership of more than fifty percent (50%) of the voting interests of an entity.
6. "Contractor" means an outside individual or company that installs, operates, or manages the Software solely on behalf of the Licensee or its Affiliates.
7. "Licensee Service" means an application or online service that the Licensee or its Affiliates operate themselves and provide to their own customers, and that uses the Software as its internal data store. A product delivered to customers or installed in a customer's environment is not a Licensee Service.
8. "Internal Image" means a container image that the Licensee builds on top of the official Docker image by adding configuration files, scripts, extensions, or application layers.
9. "Redistribution" means providing a copy of all or part of the Software (including modified copies, Internal Images, and AMIs or disk images that contain the Software) to a third party other than the Licensee, its Affiliates, and its Contractors, or making such a copy available for a third party to download or copy.

## Article 3 (License Grant)

1. Subject to the Licensee's compliance with this Agreement, the Company grants the Licensee a free of charge, non-exclusive, non-transferable, non-sublicensable, worldwide right to use the Software. This right remains in effect until it ends under Article 15.
2. Under the right in paragraph 1, the Licensee may install, run, and copy the Software for the following purposes. These purposes include both non-commercial and commercial purposes.
   1. The internal business operations of the Licensee and its Affiliates.
   2. Use as the database of a Licensee Service. In this case, the Licensee's customers may use the functions of the Software indirectly through the Licensee Service. However, a Managed Database Service under Article 6, paragraph 2, item 3 is not a Licensee Service.
   3. Product evaluation, learning, development, testing, and performance measurement.
3. The Licensee may allow its Affiliates and Contractors to use the Software on the Licensee's behalf within the purposes in paragraph 2. In this case, the Licensee is responsible for their compliance with this Agreement, and a breach by an Affiliate or Contractor is treated as a breach by the Licensee.
4. This Agreement does not limit the number of servers, cores, or instances on which the Software may be installed, or the amount of vectors or data that may be stored. The Software runs without a license file or license key.
5. The Company reserves all rights not expressly granted in this Agreement. This Agreement grants no rights by implication.

## Article 4 (Fees)

1. The Company charges no fee for the use of the Software.
2. There is no software fee when the Licensee runs the Software as an AMI on AWS Marketplace. However, AWS bills AWS infrastructure charges, such as EC2 instances, EBS storage, and data transfer, separately under the agreement between AWS and the Licensee, and the Company is not involved in those charges.

## Article 5 (Restrictions)

Except as expressly permitted in this Agreement or by applicable law, the Licensee must not do, or allow a third party to do, any of the following.

1. Sell, resell, rent, lend, lease, or sublicense the Software.
2. Redistribute the Software or any modified copy of it, or provide the Software in any form prohibited by Article 6, paragraph 2. Article 6 sets out the scope of Redistribution and the prohibited forms of provision.
3. Modify or adapt the binaries of the Software, or create derivative works based on them. Building an Internal Image under Article 6 is not a modification for this purpose.
4. Reverse engineer, decompile, or disassemble the Software, or otherwise attempt to derive its source code, except to the extent that applicable law, such as Article 101-4 of the Copyright Act of Korea, permits it. [Legal review] Observing or measuring the behavior, performance, or execution plans of the Software by the methods described in the Documentation is not restricted by this item.
5. Remove, alter, or obscure any copyright, trademark, license, or other proprietary notice on the Software, the Documentation, or their copies.
6. Circumvent, disable, or alter any technical limitation or security feature of the Software.
7. Use the Software for any purpose that violates applicable law.
8. Use the Software to develop a product or service that competes with the Software. However, using the Software to offer vector search as a function of a Licensee Service does not fall under this item.

## Article 6 (Scope of Redistribution and Prohibited Forms of Provision)

1. The following acts are not Redistribution and are permitted under this Agreement.
   1. Referencing the official image by name and tag in deployment configuration, such as Docker Compose files, Kubernetes manifests, Helm charts, or Terraform code, so that the image is pulled from an Official Channel at run time. The Licensee may publish such configuration files or give them to customers, as long as they do not contain a copy of the Software. Each person who uses such configuration to download the Software directly from an Official Channel becomes a Licensee under this Agreement in their own right. However, paragraph 4, item 4 governs cases where such configuration is provided as part of a product delivered to customers.
   2. Building Internal Images, storing them in a private container registry that only the Licensee, its Affiliates, and its Contractors can access, and using them only for the Licensee's own deployments for the purposes in Article 3.
   3. Copying the Software, Internal Images, disks or AMIs on which the Software is installed, or data directories, for backup, disaster recovery, failover, and migration. These copies must be kept only in environments that the Licensee, its Affiliates, or its Contractors manage.
   4. Using instances, snapshots, and AMI copies created from an AMI subscribed to on AWS Marketplace within the Licensee's own AWS accounts.
   5. Providing the Licensee's data, and dump files of that data, that are stored, processed, or generated with the Software to a third party.
2. The following acts are not permitted. The Company does not permit them by separate agreement either.
   1. Publishing the Software or an Internal Image to a public registry such as Docker Hub, or placing it in a registry that third parties can access.
   2. Sharing, selling, or providing to a third party an AMI, virtual machine image, or installation file that contains the Software.
   3. Providing the Software to third parties as a hosted or managed database service (a "Managed Database Service"). This includes letting third parties connect to the Software directly through a database connection, such as the PostgreSQL protocol, and creating databases or instances for third parties so that they directly use the database functions of the Software, such as running SQL or managing schemas and indexes.
   4. Including the Software in a hardware appliance, an on-premises product, or any other product delivered to customers or installed in a customer's environment, or providing or selling the Software bundled with such a product.
3. A Managed Database Service under paragraph 2, item 3 and a Licensee Service under Article 3, paragraph 2, item 2 are distinguished as follows.
   1. If the customers of a Licensee Service store or search data only through applications, screens, or APIs that the Licensee built, it is a Licensee Service and is permitted.
   2. If customers directly use the database functions of the Software, for example by connecting to the Software directly or through a Licensee API that passes SQL statements written by customers to the Software as they are, it is a Managed Database Service and is not permitted.
   3. A Contractor installing or operating the Software on behalf of the Licensee is not a Managed Database Service.
4. Whether the following acts are permitted is for the Company to decide. [Decision needed]
   1. [Intranet mirror: placing a mirror or pull-through cache of the official image inside the Licensee's internal network so that its Affiliates and Contractors can download from it. We recommend permitting this in the same way as paragraph 1, item 2.]
   2. [Deployment on behalf of customers: a company that is not a Contractor, such as a systems integrator or MSP, installs the Software in a customer's environment. Consider treating the customer as the Licensee and the company as the customer's Contractor.]
   3. [Sharing with Affiliate accounts: sharing AMI copies with AWS accounts of Affiliates.]
   4. [Deployment configuration in delivered products: whether the prohibition in paragraph 2, item 4 also covers a product delivered to customers that contains no copy of the Software but has the customer download the Software directly from an Official Channel during installation.]

## Article 7 (Third-Party Components and Open Source)

1. The Software is not open-source software. The Company does not publish the engine source code of the Software.
2. The Software includes Third-Party Components licensed under the PostgreSQL License and the other licenses listed on the [Open Source License Notices](https://[documentation site address]/license/oss-notices) page and in the notice files in the distribution (such as `texton-THIRD-PARTY-NOTICES.md`). The operating system packages included in the Docker image and the AMI are also subject to their own licenses.
3. Third-Party Components are governed by their own licenses, not by this Agreement. Nothing in this Agreement restricts any right that the license of a Third-Party Component grants to the Licensee, or waives any obligation that such a license requires. If this Agreement conflicts with the license of a Third-Party Component, that license prevails for that component.
4. Where the license of a Third-Party Component requires that source code be made available, the Company will provide that source code in the manner and for the period that the license requires. Requests can be sent to the contact in Article 20. [Legal review]

## Article 8 (Data and External Transmission)

1. The Licensee holds the rights to, and is responsible for, the data that it stores in or processes with the Software. The Company does not access the Licensee's data and acquires no rights in it.
2. As of the effective date of this Agreement, the Software does not send any data, including usage information, diagnostic information, or the Licensee's data, outside the Licensee's environment.
3. The Company provides the AMI with Ubuntu automatic updates turned off. The Licensee must therefore apply operating system security updates itself. If the Licensee turns on automatic updates or changes the settings of the operating system or Third-Party Components, those components may connect to external servers, such as package update servers, and that communication is subject to the terms of each component.
4. If the Company adds a function to the Software that sends data externally, the Company will announce what is sent, why, and how to turn the function off, in this Agreement or the Documentation, before it distributes a version that includes the function.
5. When the Licensee subscribes to the Software on AWS Marketplace, AWS may provide subscription information, such as the Licensee's AWS account information, to the Company through seller reports. The Company handles this information under [privacy policy URL]. [Legal review]
6. Information that the Licensee sends to the Company through GitHub Issues, email, or similar means is subject to the terms of that service and the Company's privacy policy.

## Article 9 (Ownership)

1. All intellectual property rights in the Software, the Documentation, and their copies, including copyrights, patents, trademarks, and trade secrets, belong to the Company or its licensors. This Agreement is not a sale of the Software. It grants the Licensee only a right to use it.
2. This Agreement does not grant the Licensee any right to use the Company's trade names, trademarks, or logos. However, the Licensee may use the name of the Software to state truthfully that its product or service uses the Software. [Decision needed: whether to permit this statement, or to publish separate trademark guidelines]

## Article 10 (Feedback)

If the Licensee provides comments, suggestions, bug reports, or similar input about the Software ("Feedback") to the Company, the Company may freely use, modify, and incorporate the Feedback without any obligation to pay the Licensee or to keep it confidential. The Licensee may provide Feedback only if it has the right to do so.

## Article 11 (Updates, Support, and Changes to or End of the Free Offer)

1. The Company has no obligation to provide technical support, updates, bug fixes, or security patches for the Software. If the Company provides an update, that update is subject to this Agreement or to the terms provided with the update.
2. The Company may change the features, supported environments, and distribution methods of the Software.
3. The Company may end the free offer of the Software or change its terms. In that case, the Company will announce it on its website or documentation site at least 30 days before the end or change takes effect.
4. Even if the free offer ends or its terms change, the Licensee may continue to use any version that it lawfully obtained from an Official Channel before then, under the version of this Agreement in force when it obtained that version. This does not apply if the Licensee's rights have ended under Article 15, paragraph 3.
5. After the free offer ends, the Company has no obligation to provide updates or new downloads. The Company may remove the image from Docker Hub and the product listing from AWS Marketplace. However, the Company will not stop instances or containers that the Licensee is already running.
6. The Company may change this Agreement. The Company will post the changed Agreement on its website or documentation site at least 30 days before it takes effect. The changed Agreement applies to versions obtained or subscribed to from the Official Channels on or after its effective date. Versions obtained before then remain subject to the Agreement in force when they were obtained, as in paragraph 4.

## Article 12 (Disclaimer of Warranties)

1. The Software is provided free of charge, "AS IS" and "AS AVAILABLE".
2. To the maximum extent permitted by applicable law, the Company makes no warranty of any kind, whether express, implied, statutory, or otherwise, about the Software. This includes warranties of merchantability, fitness for a particular purpose, title, non-infringement, accuracy, error-free or uninterrupted operation, and that data will be preserved or recoverable. The Company does not warrant that the Software will meet the Licensee's requirements.
3. The Software is not designed or intended for use in environments that require fail-safe performance or where a failure of the Software could lead to death, personal injury, or severe physical or environmental damage, such as nuclear facilities, aircraft operation, life support, or weapons systems. If the Licensee uses the Software in such an environment, the Licensee bears the risk.
4. The Licensee is responsible for regularly backing up the data that it stores in the Software.

## Article 13 (Limitation of Liability)

1. To the maximum extent permitted by applicable law, the Company is not liable for any indirect, special, consequential, or punitive damages, or for any loss of profits, revenue, data, or business opportunity, that the Licensee suffers from the use of or inability to use the Software, even if the Company was advised in advance of the possibility of such damages.
2. For damages not covered by paragraph 1, the Company's liability, whether in contract, tort, or otherwise, is limited to direct damages that the Licensee actually suffers, and its total amount does not exceed the greater of the amount the Licensee paid to the Company for the Software and KRW 100,000 (approximately USD 100). This limit reflects the fact that the Software is provided free of charge.
3. Paragraphs 1 and 2 do not apply to:
   1. damages caused by the intent or gross negligence of the Company, its agents performing its obligations, or its employees; or
   2. damages for which liability cannot be excluded or limited under applicable law, including damages arising from injury to life or body.
4. [Legal review: Article 7, item 1 of the Act on the Regulation of Terms and Conditions of Korea voids any standard terms that exclude legal liability arising from the intent or gross negligence of the business operator, its agents performing its obligations, or its employees. For this reason, paragraph 3, item 1 makes such cases an exception to the limits. Items 2 and 3 of the same Article void terms that limit the scope of damages or warranty liability "without reasonable grounds". The lawyer should review whether the free nature of the Software is a "reasonable ground" for the full exclusion in paragraph 1 and the cap in paragraph 2. If a full exclusion of liability for ordinary negligence risks being found void, please also consider keeping only the monetary cap.]

## Article 14 (Licensee Responsibility)

The Licensee must use the Software in compliance with this Agreement and applicable law. If the Licensee's breach of this Agreement causes damage to the Company, the Licensee is liable for that damage under applicable law. [Decision needed: whether to add a clause in which the Licensee indemnifies the Company against third-party claims. This draft leaves it out because it may be an excessive burden on ordinary users of free software. If it is added, it must exclude the part caused by the Company's intent or negligence, as Section 9 of the AkasicDB Cloud Terms of Service does.]

## Article 15 (Term and Termination)

1. This Agreement takes effect when the Licensee accepts it and remains in effect until it ends under this Article.
2. The Licensee may end this Agreement at any time by stopping use of the Software and deleting all copies.
3. If the Licensee breaches this Agreement, the Company may notify the Licensee of the breach and request that it be cured. If the Licensee does not cure the breach within [30 days] after receiving the notice, the Licensee's rights under this Agreement end when that period expires. However, if the Licensee repeats the same breach after curing it, or if the breach by its nature cannot be cured, the rights may end immediately upon the Company's notice. [Legal review: relationship with Article 9 of the Act on the Regulation of Terms and Conditions]
4. When this Agreement ends, the Licensee must stop using the Software and delete all copies of the Software and Internal Images held by the Licensee, its Affiliates, and its Contractors. However, for [30 days] after the end date, the Licensee may run the Software solely to export its own data. [Decision needed]
5. Articles 2, 5, 7 through 10, 12, 13, 14, paragraphs 4 and 5 of this Article, 17, and 19 survive the end of this Agreement.

## Article 16 (Export Control and Compliance)

1. When using or transferring the Software, the Licensee must comply with the export control laws of the Republic of Korea, such as the Foreign Trade Act, and with the export control and economic sanctions laws of other countries that apply to the Licensee, including the U.S. Export Administration Regulations.
2. The Licensee must not provide the Software to, or allow its use by, any country, region, individual, or entity to which export or provision is prohibited under applicable law, and must not use the Software for any end use that applicable law prohibits.
3. [Legal review: whether the cryptographic functions included in the Software (such as pgcrypto) make it a strategic item, and its export control classification]

## Article 17 (Governing Law and Jurisdiction)

1. This Agreement is governed by and construed in accordance with the laws of the Republic of Korea, without regard to any conflict of laws principles that would result in the application of the laws of another jurisdiction. [Legal review: whether to exclude the United Nations Convention on Contracts for the International Sale of Goods]
2. Any dispute between the Company and the Licensee arising out of or relating to this Agreement or the Software is subject to the exclusive jurisdiction of the Seoul Central District Court (서울중앙지방법원) as the court of first instance.
3. Despite paragraph 2, if the Licensee is an individual who uses the Software for personal purposes and not for business purposes (a "Consumer"), the Consumer may also bring an action in a court having jurisdiction under the Civil Procedure Act of Korea.

## Article 18 (AWS Marketplace)

1. The Company registers this Agreement as the seller's custom end user license agreement (custom EULA) for the AkasicDB Lite product on AWS Marketplace. This Agreement applies between the Company and any Licensee who subscribes to the Software or runs the AMI on AWS Marketplace, and the Standard Contract for AWS Marketplace does not apply.
2. The same Agreement applies to the Software obtained through AWS Marketplace and the Software obtained through Docker Hub.
3. AWS is not a party to this Agreement. The Licensee's use of AWS Marketplace and AWS services is governed by the agreements between the Licensee and AWS, such as the AWS Customer Agreement and the AWS Service Terms.
4. This Agreement governs the terms of use of the Software, and the agreement between the Licensee and AWS governs the use of and charges for AWS infrastructure.
5. Article 7 applies to the operating system (Ubuntu) and the other Third-Party Components included in the AMI.
6. If the Company changes this Agreement, Licensees who have already subscribed remain subject to the Agreement in force when they subscribed, under Article 11, paragraph 6. The time at which a changed Agreement applies on AWS Marketplace follows the AWS Marketplace rules.
7. If the Company removes the product listing from AWS Marketplace, Article 11, paragraph 5 applies.

## Article 19 (General)

1. This Agreement is the entire agreement between the Company and the Licensee about the Software and supersedes any prior agreements or statements about the Software. However, if the Company and the Licensee sign a separate written agreement about the Software, that agreement takes precedence over this Agreement.
2. If any provision of this Agreement is held to be invalid, illegal, or unenforceable, that provision will be modified to the minimum extent necessary to make it enforceable or, if it cannot be so modified, severed from this Agreement, and the remaining provisions will continue in effect.
3. The Company's failure or delay in exercising any right under this Agreement is not a waiver of that right.
4. The Licensee may not assign its position or rights under this Agreement to a third party without the Company's prior written consent. [Decision needed: whether to allow an exception for mergers and business transfers] The Company may transfer its position under this Agreement to a successor through a merger, split, business transfer, or similar transaction.
5. This Agreement is made available in Korean and English. In the event of any conflict or inconsistency between the Korean and English versions, the Korean version prevails.
6. The Company may give notices to the Licensee by posting on the documentation site, by posting in the product description on the Official Channels, by email to an address the Licensee has provided to the Company, or by any other reasonable means. The Licensee gives notices to the Company by email to the address in Article 20. Notices take effect upon receipt. A notice sent by email is treated as received when it becomes available in the recipient's email account, unless the sender receives an automated delivery failure notification.
7. The Company is not liable for any failure or delay in performance to the extent caused by circumstances beyond its reasonable control, such as acts of God, natural disasters, war, terrorism, riots, embargoes, acts of civil or military authorities, fire, floods, accidents, network or infrastructure outages, or strikes.

## Article 20 (Contact)

- General questions, license questions, separate agreements, and legal notices: akasicdb@graphai.io
- Security vulnerability reports: privacy@graphai.io
- Company: GraphAI, Co., Ltd. (주식회사 그래파이)
- Head office address: Room 554-5, 5F, 20 Daedeok-daero 241beon-gil, Seo-gu, Daejeon 35229, Republic of Korea

## Addendum

This Agreement takes effect on [Month DD, YYYY].

Copyright 2026 GraphAI, Co., Ltd. All Rights Reserved.
