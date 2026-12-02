# Supply Vision

**Supply Chain Intelligence · Procurement Analytics · Process Automation**

Supply Vision is an integrated business intelligence and operational management platform designed for fleet maintenance and procurement.

Developed to address real-world business challenges, the platform connects procurement agreements, maintenance records, supplier networks, operational workflows, and analytical reporting within a centralized environment.

Its primary objective is to transform fragmented operational data into actionable intelligence, improving cost visibility, contract compliance, process standardization, and decision-making.

## Business Context

Fleet maintenance operations involve large volumes of transactions, multiple suppliers, different vehicle models, extensive item catalogs, and complex commercial agreements.

Managing these elements across disconnected systems and spreadsheets creates several challenges:

- Limited visibility into compliance with negotiated prices.
- Difficulty identifying financial discrepancies and savings opportunities.
- Inconsistent supplier and item records.
- Limited integration between procurement and maintenance processes.
- Repetitive manual activities and fragmented operational information.
- Difficulty monitoring procurement performance over time.

Supply Vision was developed to address these challenges through the combination of data analytics, business process management, and software engineering.

## Core Capabilities

| Module | Functionality |
|---|---|
| Procurement Intelligence | Analysis of procurement performance, spending patterns, price variations, contract compliance, and potential savings. |
| Agreement Management | Management of negotiated prices, commercial conditions, agreement validity, imports, and contract documentation. |
| Supplier Management | Centralized supplier records, geographic network visualization, categorization, and availability analysis. |
| Price Intelligence | Comparison of negotiated prices across suppliers, locations, items, and vehicle models. |
| Fleet Maintenance | Integration of maintenance information with procurement and operational workflows. |
| Inventory Management | Monitoring of inventory balances, stock receipts, withdrawals, and associated records. |
| Workflow Management | Structured handling of supplier registration, commercial partnerships, stock withdrawals, and payment requests. |
| Automated Monitoring | Scheduled data processing, discrepancy detection, report generation, and email notifications. |
| Administration | User management, granular permissions, activity history, reporting, and notification management. |

## Analytical Engine

The analytical engine is a central component of Supply Vision. It processes historical maintenance transactions and compares them against structured commercial agreements.

The processing workflow consists of five main stages:

### 1. Data Acquisition

Operational data is retrieved from external business intelligence sources and combined with supplier records, commercial agreements, item catalogs, and reference datasets.

### 2. Data Preparation

The system applies normalization, validation, classification, and mapping procedures to improve consistency across heterogeneous data sources.

This stage includes the identification of duplicate records, statistical outliers, atypical quantities, and other potential data quality issues.

### 3. Contract Compliance Analysis

Transactions are evaluated against applicable commercial conditions, considering supplier identity, item classification, vehicle model, geographic location, and agreement validity.

Each eligible transaction is classified into one of four categories:

- **Below agreement:** the transaction price is lower than the negotiated reference.
- **Compliant:** the transaction price matches the negotiated reference.
- **Above agreement:** the transaction price exceeds the negotiated reference.
- **No agreement:** no applicable commercial agreement is identified.

The engine also evaluates available alternative commercial conditions to identify potential savings opportunities.

### 4. Performance Measurement

Processed data is transformed into analytical indicators covering:

- Contract compliance.
- Procurement spending.
- Price trends and benchmark comparisons.
- Agreement utilization.
- Supplier allocation.
- Potential savings and financial discrepancies.
- Supplier performance.
- Procurement coverage gaps.
- Transaction volume and purchasing mix.
- Commercial agreement portfolio utilization.
- Data quality.

Observed financial results and hypothetical savings opportunities are treated as distinct analytical concepts.

### 5. Reporting and Monitoring

The results are made available through interactive dashboards, structured spreadsheet reports, historical records, and automated notifications.

This creates a continuous feedback mechanism connecting procurement decisions with operational performance.

## System Architecture

Supply Vision is organized around three complementary layers.

### Data and Analytics Layer

A Python-based processing environment responsible for data acquisition, normalization, business rules, contract compliance analysis, statistical processing, and report generation.

The analytical layer integrates with Qlik and processes structured operational datasets using pandas and NumPy.

### Application Layer

A web-based management portal built with React, TypeScript, Node.js, and SQLite.

The application provides interactive dashboards, operational workflows, commercial agreement management, supplier information, administrative controls, and reporting interfaces.

Power BI integration complements the platform's analytical capabilities.

### Operational Infrastructure Layer

A Windows-oriented automation and supervision environment implemented primarily in PowerShell.

This layer supports process orchestration, scheduled execution, application supervision, health monitoring, backup management, controlled updates, and recovery procedures.

Together, these layers connect operational data, analytical processing, business workflows, and management information within a unified system.

## Technology Stack

| Category | Technologies |
|---|---|
| Data Processing | Python, pandas, NumPy |
| Frontend | React, TypeScript, Tailwind CSS |
| Backend | Node.js, TypeScript, Vinext |
| Database | SQLite |
| Business Intelligence | Qlik, Power BI |
| Spreadsheet Processing | openpyxl, XlsxWriter, SheetJS |
| Infrastructure and Automation | PowerShell, Windows, 7-Zip |
| Testing and Code Quality | pytest, Node.js Test Runner, Ruff, Oxlint |
| Continuous Integration and Security Analysis | GitHub Actions, CodeQL |

## Repository Structure

| Directory | Responsibility |
|---|---|
| `portal/` | Web application, user interfaces, API endpoints, database logic, and application services. |
| `alertas/` | Data processing pipelines, analytical engines, business rules, reporting, and automated monitoring. |
| `scripts/` | Operational automation, supervision, maintenance, diagnostics, and infrastructure tests. |
| `compartilhado/` | Shared configuration templates and operational settings. |
| `privado.exemplo/` | Example configuration structures for isolated environments. |
| `testes/` | Shared testing resources and fixtures. |
| `.github/` | Continuous integration and repository configuration. |

## Engineering Principles

Supply Vision was developed with particular attention to the reliability and integrity of operational processes.

The implementation incorporates:

- Separation of application code, private configuration, and operational data.
- Granular access controls and session management.
- Database transactions and controlled schema migrations.
- Input validation and structured error handling.
- Audit records and operational traceability.
- Automated backups and recovery mechanisms.
- Process supervision and health monitoring.
- Controlled application updates and rollback procedures.
- Dependency version management.
- Automated unit, integration, regression, and end-to-end testing.

The repository also includes infrastructure checks designed to identify potentially sensitive information before publication.

## Demonstration Environment

An isolated demonstration environment is included in the repository.

It uses fictional operational records, example configurations, and a separate local database to demonstrate the portal without requiring access to corporate systems or production datasets.

The demonstration environment is designed to operate locally without starting the original operational services.

Production datasets, private credentials, and company-specific configuration files are not included in this portfolio.

## Professional Scope

Supply Vision brings together several complementary professional disciplines:

- Strategic procurement and supply chain management.
- Business intelligence and data analytics.
- Business process design and improvement.
- Financial and operational performance analysis.
- Software development and systems integration.
- Process automation and operational reliability.

The project demonstrates how business expertise and technical capabilities can be combined to create practical solutions for complex organizational challenges.

Rather than treating analytics and operational management as separate activities, Supply Vision integrates both into a common environment designed to support informed decision-making.

## Project Status

**Completed — Portfolio Edition**

This repository preserves the final portfolio version of a project originally developed in a professional business environment.

It is maintained as a historical record of its architecture, analytical methodologies, business rules, and engineering decisions.

The project is not offered as a commercial product, an actively maintained application, or a production deployment solution.

## License

Supply Vision is published under a restrictive portfolio license.

The source code is available for professional review, study, and limited private evaluation, subject to the applicable rights and restrictions.

Third-party components remain subject to their respective licenses.

See [LICENSE](LICENSE) for the complete terms.

## Author

**Norberto Gerheim**

Project development, business analysis, procurement intelligence, process automation, and systems integration.

2026.
