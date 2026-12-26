# PrestaShop 8 & 9 EU E-Invoice EN 16931: Factur-X 1.07, ZUGFeRD 2.3, XRechnung 3.0 & Peppol BIS 3.0 UBL

[![EN 16931 Compliant](https://img.shields.io/badge/Standard-EN%2016931-003399?style=flat-square)](#)
[![PrestaShop 8 & 9](https://img.shields.io/badge/PrestaShop-8.x%20%7C%209.x-df0067?style=flat-square)](#)
[![PHP 8.1-8.4](https://img.shields.io/badge/PHP-8.1--8.4-4F5D95?style=flat-square)](#)
[![Zero Monthly Fees](https://img.shields.io/badge/SaaS%20%2F%20API%20Fees-%E2%82%AC0%2Fmonth-137333?style=flat-square)](#)

- [Buy Full PrestaShop 8 & 9 Module — €59 EUR (Instant Download via Freemius)](https://checkout.freemius.com/app/50970/plan/90481/licenses/1/currency/eur/)
- [Buy Full PrestaShop 8 & 9 Module — $59 USD (Instant Download via Freemius)](https://checkout.freemius.com/app/50970/plan/90481/licenses/1/)

Open-source **EN 16931 XML / Hybrid PDF/A-3b validation toolkit & golden reference samples** + official product hub for **`snugeueinvoice`** — the 100% self-hosted **Factur-X 1.07 (France), ZUGFeRD 2.3 (Germany/Austria), XRechnung 3.0 (CII & UBL) & Peppol BIS Billing 3.0 UBL** module for **PrestaShop 8 & PrestaShop 9**.

---

## Why European PrestaShop Merchants Need Structured EN 16931 E-Invoices (2026–2027)

- **France (`Factur-X 1.07` / Chorus Pro / PDP):** Mandatory B2B electronic invoicing reform (2026–2027) requires hybrid **ISO 19005-3 PDF/A-3b** invoices containing embedded `factur-x.xml` (`UN/CEFACT CrossIndustryInvoice D16B`) plus `SIRET (BT-30/47)` and `Service Code (BT-10)`.
- **Germany (`ZUGFeRD 2.3` & `XRechnung 3.0`):** Starting **January 1, 2027**, the paper/flat-PDF transitional exemption ends for companies >€800,000 turnover under the *Wachstumschancengesetz*. B2B & B2G invoices must comply with **EN 16931** (`ZUGFeRD 2.3` or `XRechnung 3.0` KoSIT `BR-DE` with `Leitweg-ID`).
- **Belgium & Pan-EU (`Peppol BIS Billing 3.0 UBL 2.1`):** Mandatory structured B2B UBL 2.1 invoicing with EAS Endpoint IDs (`0208` KBO, `0225` FR, `0106` NL).

---

## Free Open-Source CLI Tool Included in This Repository

Test any generated **Factur-X XML**, **XRechnung 3.0 UBL XML**, or **Hybrid PDF/A-3b** invoice right from your terminal with zero external dependencies (Python 3 standard library only):

```bash
python tools/verify_en16931_invoice.py samples/sample_facturx_fr_380.xml
python tools/verify_en16931_invoice.py samples/sample_xrechnung30_de_ubl.xml
```

---

## Full PrestaShop 8 & 9 Turnkey Module (`snugeueinvoice`) — Feature Matrix

| Feature | PrestaShop Core PDF | Cloud API Gateways (€29+/mo) | **Snugfam `snugeueinvoice` (One-Time License)** |
| :--- | :---: | :---: | :---: |
| **Factur-X 1.07 & ZUGFeRD 2.3 Hybrid PDF/A-3b** | No (Flat PDF) | External Server | **100% Local Pure-PHP Engine** |
| **XRechnung 3.0 (Both CII D16B & UBL 2.1)** | No | Partial | **Full KoSIT `BR-DE` Support** |
| **Peppol BIS Billing 3.0 (OASIS UBL 2.1)** | No | Paid per document | **Unlimited Local Generation** |
| **Credit Notes / Refunds (`TypeCode 381` + `BT-25`)** | No | Often missing | **Included** |
| **Intra-EU B2B Reverse Charge (`AE`) & Export (`G`)** | Manual | Basic | **Automatic UNCL5305 Mapping** |
| **Checkout & Order B2B Fields (`Leitweg-ID` / `SIRET`)** | No | Partial | **Included (Checkout + Back-Office)** |
| **1-Click Accountant Bulk `.ZIP` + CSV Export** | No | Extra tier | **Included (DATEV / Pennylane / Sage)** |
| **5 Native EU Languages (`EN, FR, DE, ES, IT`)** | Partial | 1–2 languages | **All 5 Languages Included** |

### Multilingual Overview (FR / DE / ES / IT)
- **Français :** Module PrestaShop 8 & 9 de facturation électronique **Factur-X 1.07 (PDF/A-3b hybride)**, Chorus Pro (`SIRET`, `Code Service`), avoirs (`381`), autoliquidation TVA intracommunautaire (`AE`) et export comptable `.ZIP` sans abonnement.
- **Deutsch :** Rechtskonforme **E-Rechnung nach EN 16931 (ZUGFeRD 2.3 & XRechnung 3.0 CII/UBL)** für PrestaShop 8 & 9 inkl. `Leitweg-ID (BT-10)`, KoSIT `BR-DE` Vorabprüfung, Gutschriften (`381`) und DATEV-Sammelexport ohne monatliche Kosten.
- **Español :** Facturación electrónica europea **EN 16931 (Factur-X, ZUGFeRD 2.3, XRechnung 3.0 y Peppol UBL 2.1)** para PrestaShop 8 y 9 con generación 100 % local.
- **Italiano :** Modulo **Fattura Elettronica Europea EN 16931 (Factur-X, ZUGFeRD, XRechnung e Peppol UBL)** per PrestaShop 8 e 9 senza canoni mensili.

### Commercial Licensing & Support
- [Buy Full PrestaShop 8 & 9 Module — €59 EUR (Instant Download via Freemius)](https://checkout.freemius.com/app/50970/plan/90481/licenses/1/currency/eur/)
- [Buy Full PrestaShop 8 & 9 Module — $59 USD (Instant Download via Freemius)](https://checkout.freemius.com/app/50970/plan/90481/licenses/1/)
- Contact & Enterprise Licensing: **`admin@snugfam.com`** | Publisher: **Snugfam** (`https://github.com/snugfam`)
