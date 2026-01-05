# Assumptions, Risks, and Out of Scope

---

## 1. Assumptions

| ID | Assumption | Impact if Wrong |
|----|------------|-----------------|
| A-1 | Single business deployment (no multi-tenancy) | Architecture redesign required |
| A-2 | Small team (1-20 users) | Scalability issues |
| A-3 | Local deployment only | Cloud migration effort |
| A-4 | Users have basic computer skills | Additional training needed |
| A-5 | TRY is primary currency | Currency conversion complexity |
| A-6 | Monthly budget cycles | Different period handling |
| A-7 | Internet not required | Cannot add online features |
| A-8 | Python 3.11+ available | Version compatibility work |
| A-9 | SQLite sufficient for data volume | Database migration |
| A-10 | No regulatory compliance requirements | Compliance features needed |

---

## 2. Risk Register

| ID | Risk | Probability | Impact | Score | Mitigation |
|----|------|-------------|--------|-------|------------|
| R-1 | User adoption failure | Medium | High | 6 | Simple UI, training guides |
| R-2 | Data entry errors | Medium | Medium | 4 | Validation, edit capability |
| R-3 | Performance with large datasets | Low | Medium | 2 | Indexing, pagination |
| R-4 | Data loss | Low | High | 3 | Regular backup guidance |
| R-5 | Scope creep | Medium | Medium | 4 | Clear requirements, MVP focus |
| R-6 | Technology obsolescence | Low | Low | 1 | Standard libraries |
| R-7 | Export format incompatibility | Low | Medium | 2 | Standard CSV format |

Risk Score: Probability (1-3) x Impact (1-3)

### Risk Details

#### R-1: User Adoption Failure

Description: Users continue using spreadsheets instead of new system.

Triggers:
- Complex interface
- Slow performance
- Missing features

Mitigation:
- Focus on simplicity
- Match existing spreadsheet workflow
- Provide export to familiar formats
- Create user documentation

#### R-2: Data Entry Errors

Description: Incorrect data entered, affecting reports.

Triggers:
- Free-text fields
- Manual amount entry
- Wrong category selection

Mitigation:
- Field validation
- Dropdown selections where possible
- Edit and delete capability
- Review reports regularly

#### R-4: Data Loss

Description: Database corruption or accidental deletion.

Triggers:
- Hardware failure
- User error
- Software bug

Mitigation:
- Document backup procedures
- SQLite file is easily copied
- Export functionality for redundancy

---

## 3. Out of Scope

Items explicitly excluded from initial release:

### User Management
- User registration and authentication
- Password reset
- Role-based access control
- Audit logging by user

### Integrations
- Bank account connections
- Credit card imports
- Accounting software sync
- Payment gateway integration

### Advanced Features
- Invoice generation
- Accounts receivable tracking
- Payroll processing
- Tax calculation
- Multi-company support

### Mobile
- Native mobile application
- Responsive mobile web (basic only)
- Offline mobile access

### Infrastructure
- Cloud hosting
- User analytics
- Performance monitoring
- Automated backups

### Localization
- Multiple language support
- Regional date formats
- Multiple currency defaults

---

## 4. Constraints

| Category | Constraint |
|----------|------------|
| Technology | Python-based only |
| Technology | SQLite database |
| Technology | No external API dependencies |
| Budget | No paid services or licenses |
| Environment | Must work offline |
| Platform | Windows and macOS support |

---

## 5. Dependencies

| Dependency | Type | Risk |
|------------|------|------|
| Python 3.11+ | Runtime | Low - widely available |
| Streamlit | Library | Low - stable, active project |
| Pandas | Library | Low - standard tool |
| Matplotlib | Library | Low - standard tool |
| SQLite | Database | Low - included in Python |
