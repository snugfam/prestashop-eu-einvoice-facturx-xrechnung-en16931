#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Open-Source EN 16931 E-Invoice & Hybrid PDF/A-3b Pre-Flight Verifier CLI (MIT License - Snugfam)"""
import hashlib, pathlib, re, sys, zlib
import xml.etree.ElementTree as ET

def verify_xml_bytes(xml_bytes: bytes) -> dict:
    root = ET.fromstring(xml_bytes)
    tag = root.tag.split("}")[-1]
    report = {"root": tag, "syntax": "UNKNOWN", "errors": [], "info": {}}
    if tag == "CrossIndustryInvoice":
        report["syntax"] = "UN/CEFACT_CII_D16B"
        ns = {
            "rsm": "urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100",
            "ram": "urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100",
        }
        top = [c.tag.split("}")[-1] for c in list(root)]
        if top != ["ExchangedDocumentContext", "ExchangedDocument", "SupplyChainTradeTransaction"]:
            report["errors"].append(f"[CII-SEQ] Invalid root sequence: {top}")
        cid = root.findtext(".//ram:GuidelineSpecifiedDocumentContextParameter/ram:ID", default="", namespaces=ns)
        doc_id = root.findtext(".//rsm:ExchangedDocument/ram:ID", default="", namespaces=ns)
        grand = root.findtext(".//ram:SpecifiedTradeSettlementHeaderMonetarySummation/ram:GrandTotalAmount", default="", namespaces=ns)
        report["info"] = {"customization_id": cid, "document_number": doc_id, "grand_total": grand}
        if not cid: report["errors"].append("[BR-01] Missing BT-24 CustomizationID")
        if not doc_id: report["errors"].append("[BR-02] Missing BT-1 Document ID")
    elif tag in ("Invoice", "CreditNote"):
        report["syntax"] = "OASIS_UBL_2.1"
        ns = {"cbc": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"}
        cid = root.findtext("cbc:CustomizationID", default="", namespaces=ns)
        doc_id = root.findtext("cbc:ID", default="", namespaces=ns)
        grand = root.findtext(".//{urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2}TaxInclusiveAmount", default="")
        report["info"] = {"customization_id": cid, "document_number": doc_id, "grand_total": grand}
        if not cid: report["errors"].append("[BR-01] Missing cbc:CustomizationID")
        if not doc_id: report["errors"].append("[BR-02] Missing cbc:ID")
    else:
        report["errors"].append(f"Unsupported root element: {tag}")
    report["valid"] = len(report["errors"]) == 0
    return report

def verify_file(path: pathlib.Path) -> int:
    raw = path.read_bytes()
    if raw.startswith(b"%PDF-"):
        has_pdfa3 = b"<pdfaid:part>3</pdfaid:part>" in raw
        has_fx = b"urn:factur-x:pdfa:CrossIndustryDocument:invoice:1p0#" in raw
        m = re.search(rb"/Type\s*/EmbeddedFile\s*/Subtype\s*/text#2Fxml[\s\S]*?>>\s*stream\r?\n([\s\S]*?)\r?\nendstream", raw)
        if not m:
            print(f"[INVALID PDF/A-3] {path.name}: No /EmbeddedFile XML stream found.")
            return 1
        xb = zlib.decompress(m.group(1))
        xr = verify_xml_bytes(xb)
        print(f"[HYBRID PDF/A-3b] {path.name} | pdfaid:part=3: {has_pdfa3} | Factur-X XMP: {has_fx} | MD5: {hashlib.md5(xb).hexdigest()}")
        return 0 if (has_pdfa3 and has_fx and xr["valid"]) else 1
    xr = verify_xml_bytes(raw)
    print(f"[{'VALID' if xr['valid'] else 'INVALID'} {xr['syntax']}] {path.name} -> {xr['info']}")
    return 0 if xr["valid"] else 1

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_en16931_invoice.py <invoice.xml | hybrid_facturx.pdf>")
        sys.exit(1)
    rc = 0
    for a in sys.argv[1:]:
        rc |= verify_file(pathlib.Path(a))
    sys.exit(rc)
