#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generates the full static Hispar Networks site (multi-page, real navigation)
into /home/claude/hispar_site/. Run with: python3 build_site.py
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

FONT_LINKS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&'
    'family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap" '
    'rel="stylesheet">'
)

LOGO_SVG = '''<svg width="26" height="22" viewBox="0 0 26 22" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M1 20L7 6L11 14L13 10L15 14L19 6L25 20" stroke="#2dd6d9" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''

NAV_ITEMS = [
    ("index.html", "home", "Home"),
    ("about.html", "about", "About Us"),
    ("solutions/index.html", "solutions", "Solutions"),
    ("news/index.html", "news", "News"),
    ("careers.html", "careers", "Careers"),
]

def nav_html(base, active):
    links = []
    for href, key, label in NAV_ITEMS:
        cls = ' class="active"' if key == active else ''
        links.append(f'<a href="{base}{href}"{cls}>{label}</a>')
    return "\n      ".join(links)

def header_html(base, active):
    return f'''<header class="site">
  <div class="nav-row">
    <a class="brand" href="{base}index.html">
      {LOGO_SVG}
      <span>HISPAR<small>NETWORKS</small></span>
    </a>
    <nav class="primary">
      {nav_html(base, active)}
    </nav>
    <div style="display:flex; align-items:center; gap:10px;">
      <a href="{base}contact.html" class="btn btn-primary btn-sm">Get In Touch</a>
      <button class="menu-toggle" aria-label="Toggle menu" aria-expanded="false">&#9776;</button>
    </div>
  </div>
</header>'''

def footer_html(base):
    return f'''<footer class="site">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="brand" href="{base}index.html" style="margin-bottom:14px;">
          {LOGO_SVG}
          <span>HISPAR<small>NETWORKS</small></span>
        </a>
        <p style="color:var(--slate-500); font-size:.9rem; max-width:34ch;">
          Next-generation networking solutions providing ultra-low latency and enterprise-grade
          connectivity for modern workloads.
        </p>
        <p style="color:var(--slate-500); font-size:.85rem; margin-top:18px;">
          Lahore HQ &middot; Karachi &middot; Islamabad &middot; UAE
        </p>
      </div>
      <div>
        <h4>Solutions</h4>
        <a href="{base}solutions/scalable-infrastructure.html">Network Infrastructure</a>
        <a href="{base}solutions/enterprise-security.html">Security Solutions</a>
        <a href="{base}solutions/global-connectivity.html">Cloud Connectivity</a>
        <a href="{base}contact.html">Enterprise Support</a>
      </div>
      <div>
        <h4>Company</h4>
        <a href="{base}about.html#story">Our Story</a>
        <a href="{base}news/index.html">Industry Insights</a>
        <a href="{base}news/index.html">Press Releases</a>
        <a href="{base}careers.html">Careers</a>
      </div>
      <div>
        <h4>Contact</h4>
        <a href="mailto:info@hispar.net">info@hispar.net</a>
        <a href="tel:+924232303230">+92 42 32303230</a>
        <a href="{base}contact.html">2nd Floor, C-31/10, Commercial Zone, Main Blvd Lake City, Raiwind Road, Lahore</a>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="legal">&copy; 2026 Hispar Networks Pvt Ltd. All rights reserved.</div>
      <div class="legal"><a href="{base}privacy.html">Privacy Policy</a> &nbsp;&middot;&nbsp; <a href="{base}terms.html">Terms and Conditions</a></div>
    </div>
  </div>
</footer>'''

def page(title, description, base, active, body, extra_head=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Hispar Networks</title>
<meta name="description" content="{description}">
{FONT_LINKS}
<link rel="stylesheet" href="{base}assets/styles.css">
{extra_head}
</head>
<body>
{header_html(base, active)}
{body}
{footer_html(base)}
<script src="{base}assets/script.js"></script>
</body>
</html>'''

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path)

def crumb(base, trail):
    # trail: list of (label, href_or_None)
    parts = []
    for label, href in trail:
        if href:
            parts.append(f'<a href="{base}{href}">{label}</a>')
        else:
            parts.append(f'<span class="here">{label}</span>')
    return '<div class="crumb">' + '<span class="sep">/</span>'.join(parts) + '</div>'

# ============================================================
# Hero node-network SVG (signature element)
# ============================================================
NODE_ART = '''<svg class="node-art" viewBox="0 0 520 420" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram of Hispar's carrier-neutral network exchange connecting a central data centre to banking, healthcare, government, cloud and carrier nodes">
  <defs>
    <radialGradient id="hubGlow" cx="50%" cy="42%" r="65%">
      <stop offset="0%" stop-color="#1a3457"/>
      <stop offset="100%" stop-color="#0e1c33"/>
    </radialGradient>
    <filter id="softGlow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="3.2" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <!-- background lattice: quiet, so the hub and labels stay the focal point -->
  <g stroke="#152a45" stroke-width="1">
    <circle cx="260" cy="210" r="118" fill="none"/>
    <circle cx="260" cy="210" r="168" fill="none" opacity=".5"/>
  </g>

  <!-- spokes: static base line, edge-to-edge so nothing crosses the hub label -->
  <g stroke="#22374f" stroke-width="1.3">
    <line x1="214" y1="175" x2="90" y2="80"/>
    <line x1="202" y1="216" x2="60" y2="230"/>
    <line x1="219" y1="251" x2="110" y2="360"/>
    <line x1="307" y1="177" x2="430" y2="90"/>
    <line x1="317" y1="219" x2="460" y2="240"/>
    <line x1="300" y1="252" x2="400" y2="360"/>
  </g>
  <g stroke="#2dd6d9" stroke-width="1.6" stroke-dasharray="5 9" stroke-linecap="round" opacity=".9">
    <line class="pulse"  x1="214" y1="175" x2="90"  y2="80"/>
    <line class="pulse2" x1="307" y1="177" x2="430" y2="90"/>
    <line class="pulse3" x1="219" y1="251" x2="110" y2="360"/>
    <line class="pulse"  x1="317" y1="219" x2="460" y2="240" style="animation-delay:.6s"/>
    <line class="pulse2" x1="202" y1="216" x2="60"  y2="230" style="animation-delay:1.6s"/>
    <line class="pulse3" x1="300" y1="252" x2="400" y2="360" style="animation-delay:2.6s"/>
  </g>

  <!-- hub -->
  <circle cx="260" cy="210" r="66" fill="none" stroke="#1a3457" stroke-width="1"/>
  <circle cx="260" cy="210" r="58" fill="url(#hubGlow)" stroke="#2dd6d9" stroke-width="1.6" filter="url(#softGlow)"/>
  <circle cx="260" cy="210" r="58" fill="none" stroke="#2dd6d9" stroke-width="1" opacity=".35">
    <animate attributeName="r" values="58;68;58" dur="3.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values=".35;0;.35" dur="3.4s" repeatCount="indefinite"/>
  </circle>
  <text x="260" y="201" text-anchor="middle" fill="#eef3f7" font-family="IBM Plex Mono" font-size="15" font-weight="600" letter-spacing="1">HISPAR</text>
  <line x1="238" y1="211" x2="282" y2="211" stroke="#2dd6d9" stroke-width="1" opacity=".55"/>
  <text x="260" y="226" text-anchor="middle" fill="#8ea0ba" font-family="IBM Plex Mono" font-size="9" letter-spacing="2.5">DATA CENTRE</text>

  <!-- nodes: dot + halo + labelled chip, kept clear of the connecting lines -->
  <g font-family="IBM Plex Mono" font-size="9.5" fill="#c7d3e2">
    <g>
      <circle cx="90" cy="80" r="9" fill="none" stroke="#2dd6d9" opacity=".3"/>
      <circle class="node-dot" cx="90" cy="80" r="4" fill="#2dd6d9"/>
      <rect x="52" y="50" width="76" height="18" rx="9" fill="#0a1526" stroke="#22374f"/>
      <text x="90" y="63" text-anchor="middle">BANKING</text>
    </g>
    <g>
      <circle cx="60" cy="230" r="9" fill="none" stroke="#2dd6d9" opacity=".3"/>
      <circle class="node-dot" cx="60" cy="230" r="4" fill="#2dd6d9" style="animation-delay:.4s"/>
      <rect x="4" y="238" width="112" height="18" rx="9" fill="#0a1526" stroke="#22374f"/>
      <text x="60" y="251" text-anchor="middle">HEALTHCARE</text>
    </g>
    <g>
      <circle cx="110" cy="360" r="9" fill="none" stroke="#2dd6d9" opacity=".3"/>
      <circle class="node-dot" cx="110" cy="360" r="4" fill="#2dd6d9" style="animation-delay:.8s"/>
      <rect x="62" y="368" width="96" height="18" rx="9" fill="#0a1526" stroke="#22374f"/>
      <text x="110" y="381" text-anchor="middle">EDUCATION</text>
    </g>
    <g>
      <circle cx="430" cy="90" r="9" fill="none" stroke="#2dd6d9" opacity=".3"/>
      <circle class="node-dot" cx="430" cy="90" r="4" fill="#2dd6d9" style="animation-delay:1.2s"/>
      <rect x="373" y="60" width="114" height="18" rx="9" fill="#0a1526" stroke="#22374f"/>
      <text x="430" y="73" text-anchor="middle">GOVERNMENT</text>
    </g>
    <g>
      <circle cx="460" cy="240" r="9" fill="none" stroke="#2dd6d9" opacity=".3"/>
      <circle class="node-dot" cx="460" cy="240" r="4" fill="#2dd6d9" style="animation-delay:1.6s"/>
      <rect x="415" y="248" width="90" height="18" rx="9" fill="#0a1526" stroke="#22374f"/>
      <text x="460" y="261" text-anchor="middle">CARRIERS</text>
    </g>
    <g>
      <circle cx="400" cy="360" r="9" fill="none" stroke="#2dd6d9" opacity=".3"/>
      <circle class="node-dot" cx="400" cy="360" r="4" fill="#2dd6d9" style="animation-delay:2s"/>
      <rect x="362" y="368" width="76" height="18" rx="9" fill="#0a1526" stroke="#22374f"/>
      <text x="400" y="381" text-anchor="middle">CLOUD</text>
    </g>
  </g>
</svg>'''

# ============================================================
# Reusable content blocks
# ============================================================

SOLUTIONS = [
    dict(
        slug="ultra-low-latency", nav="Ultra-Low Latency",
        icon="⚡", title="Ultra-Low Latency",
        lede="Sub-millisecond response times for the applications that can't afford to wait — built on Pakistan's first Greenfield SDN data centre.",
        overview="Engineered from the ground up to deliver uncompromised speed for mission-critical "
                 "applications, with sub-millisecond response times. Hispar's 100Gbps Cisco ACI switching "
                 "fabric and Greenfield SDN architecture — the first purpose-built deployment of its kind in "
                 "Pakistan — eliminate the bottlenecks of legacy network design. Whether you're running "
                 "high-frequency financial transactions, real-time hospital systems, or large-scale enterprise "
                 "workloads, our infrastructure is built to keep pace without compromise.",
        specs=[
            ("Switching fabric", "100Gbps Cisco ACI"),
            ("Architecture", "Greenfield Software-Defined Network — first of its kind in Pakistan"),
            ("Traffic handling", "Micro-segmentation with automated, policy-driven provisioning"),
            ("Service levels", "RTO / RPO-defined SLAs across all cloud and DC tenants"),
            ("Disaster recovery", "Metro DR in Lahore, plus DR sites in Karachi and Islamabad"),
        ],
        use_cases=[
            "High-frequency banking and payment transactions",
            "Real-time hospital monitoring and clinical systems",
            "Latency-sensitive telecom signaling and carrier interconnects",
            "Trading, logistics, and other time-critical enterprise workloads",
        ],
        related="Bank of Punjab runs a 12,000-node deployment on this fabric with full implementation, "
                "configuration, and ongoing managed support from HISPAR resident engineers.",
    ),
    dict(
        slug="enterprise-security", nav="Enterprise Security",
        icon="🛡", title="Enterprise Security",
        lede="Multi-layered defense, real-time threat detection, and zero-trust principles — backed by Pakistan's only Kaspersky Platinum Partner.",
        overview="Multi-layered security architecture with real-time threat detection, zero-trust principles, "
                 "and end-to-end protection at scale. Backed by our status as a Kaspersky Platinum Partner and "
                 "a live 24/7 Security Operations Centre powered by Splunk, every layer — endpoint, network, "
                 "and cloud — is continuously monitored, correlated, and defended using a four-layer defense "
                 "model trusted by banks, hospitals, universities, and federal government institutions.",
        layers=[
            ("01", "Endpoint (EDR)", "Full telemetry, behavioural analysis, and automated isolation of compromised devices."),
            ("02", "Network (KATA NDR)", "Traffic analysis, lateral-movement detection, and physical sandboxing."),
            ("03", "XDR / SIEM (KUMA)", "Central correlation across 350+ rules, mapped to the MITRE ATT&CK framework."),
            ("04", "MDR Layer", "24x7 managed SOC, proactive threat hunting, and guided incident response."),
        ],
        specs=[
            ("Security partner tier", "Kaspersky Platinum Partner — one of very few in Pakistan"),
            ("SIEM platform", "Splunk — Hispar is Pakistan's only certified Splunk training provider"),
            ("Firewall", "Fortinet-powered Firewall as a Service (FWaaS)"),
            ("Assessment", "VAPT — Vulnerability Assessment & Penetration Testing"),
            ("Response", "Incident response and digital forensics, fully managed or co-managed"),
        ],
        use_cases=[
            "Banking and DFI regulatory compliance",
            "Federal government cybersecurity mandates",
            "Hospital and healthcare patient-data protection",
            "University-scale endpoint estates (thousands of devices)",
        ],
        related="Bank of Punjab (12,000-node Kaspersky EDR + ASAP) and Wafaqi Mohtasib (XDR Optimum + Fortinet "
                "Next-Gen Firewall) are both live, operational deployments under this model.",
    ),
    dict(
        slug="global-connectivity", nav="Global Connectivity",
        icon="🌐", title="Global Connectivity",
        lede="A true carrier-neutral exchange connected to every Tier-1 submarine cable landing station in Pakistan.",
        overview="Seamlessly connect offices, data centers, and cloud environments across regions with "
                 "resilient, high-availability links. As a true carrier-neutral exchange connected to all "
                 "Tier-1 submarine cable landing stations in Pakistan, Hispar lets ISPs, carriers, and "
                 "enterprises interconnect directly at our facility — cutting out unnecessary hops and giving "
                 "your business dependable, low-latency reach both locally and internationally.",
        specs=[
            ("Exchange model", "True carrier-neutral — carriers and ISPs connect directly to HISPAR"),
            ("Cable connectivity", "Connected to all Tier-1 submarine cable landing stations in Pakistan"),
            ("Protocols", "IPv4 and IPv6 dual-stack availability"),
            ("Network services", "MPLS / SD-WAN, dedicated internet access, last-mile ISP services"),
            ("Link types", "Metro and long-haul links with multi-layer redundancy"),
        ],
        use_cases=[
            "ISPs and carriers seeking neutral interconnection",
            "Multi-site enterprises linking branch offices to core infrastructure",
            "Education-sector wide-area networks spanning multiple campuses",
            "Businesses expanding regional or international connectivity",
        ],
        related="Hispar Networks has connected six sites of WAN in the education sector and continues to "
                "expand carrier and ISP interconnects at its exchange.",
    ),
    dict(
        slug="scalable-infrastructure", nav="Scalable Infrastructure",
        icon="📦", title="Scalable Infrastructure",
        lede="Modular, TIA-942 Rated-3 certified infrastructure that grows from SME to enterprise without turning into overhead.",
        overview="Future-proof your network with modular infrastructure that scales alongside your business — "
                 "from SME to enterprise. From dedicated racks and colocation space to full IaaS/PaaS/hybrid "
                 "cloud environments and GPU-ready compute for AI/ML workloads, Hispar's TIA-942 Rated-3 "
                 "certified data centre is designed for growth, so your technology roadmap never becomes an "
                 "unnecessary overhead.",
        specs=[
            ("Certification", "ANSI/TIA-942-B Rated-3, certified by EPI (Singapore)"),
            ("Redundancy", "N+1 concurrent maintainability across power, cooling, and network paths"),
            ("Space options", "Colocation, dedicated rack/cage, and dedicated data-hall space"),
            ("Power", "Power-as-a-Service, backed by APC (Schneider Electric) Smart UPS series"),
            ("Disaster recovery", "DR sites in Karachi and Islamabad, metro DR in Lahore"),
        ],
        use_cases=[
            "Growth-stage enterprises avoiding large upfront infrastructure capex",
            "Data-heavy institutions (banks, universities) needing dedicated capacity",
            "Mid-to-large organisations planning multi-year technology roadmaps",
            "Businesses needing remote hands & smarts support without on-site staff",
        ],
        related="Hispar engineered and installed the biggest Tier-3 data centre in Pakistan's private sector — "
                "the second largest in the country overall.",
    ),
    dict(
        slug="software-defined-networking", nav="Software-Defined Networking",
        icon="🧭", title="Software-Defined Networking",
        lede="Programmable, policy-driven network management on Pakistan's first purpose-built Greenfield SDN fabric.",
        overview="Programmable, policy-driven network management with centralised visibility and automated "
                 "provisioning across your entire estate. Our SDN foundation on Cisco ACI enables "
                 "micro-segmentation, automated policy enforcement, and consistent control across data centre, "
                 "cloud, and connectivity layers — reducing manual configuration errors and giving your IT "
                 "team a single pane of glass over the network.",
        specs=[
            ("Fabric", "100Gbps Cisco ACI switching fabric"),
            ("Provisioning", "Automated, policy-driven, centrally managed"),
            ("Visibility", "Single pane of glass across data centre, cloud, and connectivity"),
            ("Segmentation", "Micro-segmentation for workload-level isolation"),
            ("Distinction", "Pakistan's first purpose-built greenfield SDN data centre"),
        ],
        use_cases=[
            "Enterprises needing consistent policy across DC, cloud, and WAN",
            "IT teams looking to reduce manual configuration errors",
            "Organisations deploying IoT, WAN, and SD-WAN at scale",
            "Businesses consolidating infrastructure management under one console",
        ],
        related="This fabric underpins Hispar's infrastructure enablement and commissioning work, including "
                "IoT, high-speed WAN, SD-WAN, and cloud hosting/storage/backup deployments.",
    ),
    dict(
        slug="real-time-analytics", nav="Real-Time Analytics",
        icon="📈", title="Real-Time Analytics",
        lede="A live, Splunk-powered SNOC giving you instant insight into performance, capacity, and security posture, 24/7.",
        overview="Deep telemetry and observability tools give you instant insight into performance, capacity, "
                 "and security posture, 24/7. Our automated Security & Network Operations Centre continuously "
                 "tracks uptime, threat signals, and infrastructure health, correlating over 350 detection "
                 "rules mapped to the MITRE ATT&CK framework — so issues are surfaced and addressed before "
                 "they become incidents.",
        specs=[
            ("Monitoring", "24/7 automated SNOC — Security & Network Operations Centre"),
            ("Platform", "Splunk SIEM with automated alerting and playbooks"),
            ("Correlation", "350+ detection rules mapped to MITRE ATT&CK"),
            ("Training", "Pakistan's only certified Splunk training facility"),
            ("Reporting", "Real-time dashboards for performance, capacity, and security posture"),
        ],
        use_cases=[
            "Proactive threat hunting across large endpoint estates",
            "Capacity planning for growing data centre and cloud tenants",
            "Compliance reporting for regulated banking and government clients",
            "Round-the-clock infrastructure health monitoring",
        ],
        related="This is the same SNOC that supports Bank of Punjab and University of Lahore's fully managed "
                "security estates today.",
    ),
]

NEWS_ARTICLES = [
    dict(
        slug="ai-ready-engineering-teams",
        title="Inside Hispar's Approach to Building AI-Ready Engineering Teams",
        date="January 28, 2026", reading="6 minutes", category="Company News",
        excerpt="Understanding model limitations, data pipelines, and evaluation frameworks is no longer "
                "optional — it's essential for shipping AI features that actually work in production.",
        body=[
            "Across the infrastructure industry, engineering teams are being asked to do something genuinely "
            "new: not just operate networks and data centres, but build and support the AI-driven tooling that "
            "increasingly sits on top of them. At Hispar Networks, that shift is already underway inside our "
            "own engineering organisation.",
            "Understanding model limitations, data pipelines, and evaluation frameworks is no longer optional "
            "— it's essential for shipping AI features that actually work in production. Our engineers "
            "supporting the SNOC and SOC increasingly work alongside automated correlation and anomaly-detection "
            "systems layered on top of Splunk, which means the team needs fluency not just in networking and "
            "security, but in how these systems reason about data.",
            "We've restructured parts of our internal training curriculum — building on our existing status as "
            "Pakistan's only certified Splunk training provider — to include a stronger grounding in how "
            "detection rules are built, tuned, and evaluated over time, rather than treated as static configuration.",
            "The result, we believe, is a team that can keep pace with a threat landscape and infrastructure "
            "estate that are both growing more complex every year, without losing the operational discipline "
            "that regulated clients like banks, universities, and government bodies depend on.",
        ],
    ),
    dict(
        slug="sustainable-tech-green-infrastructure",
        title="Sustainable Tech: How Green Infrastructure is Becoming a Competitive Advantage",
        date="January 25, 2026", reading="5 minutes", category="Industry Insights",
        excerpt="Energy consumption from data centers is projected to double by 2030. Forward-thinking "
                "companies are adapting their infrastructure strategy accordingly.",
        body=[
            "Energy consumption from data centers is projected to double by 2030. Forward-thinking companies "
            "are adapting — not simply to reduce cost, but because energy efficiency has become a genuine "
            "differentiator when clients evaluate infrastructure partners.",
            "At our own facility, this shift has already paid off in measurable terms: 45% energy efficiency "
            "achieved, alongside a 73% reduction in maintenance overhead year on year and an 80% reduction in "
            "hardware replacement. These aren't abstract sustainability metrics — they translate directly into "
            "lower total cost of ownership for the banks, hospitals, universities, and government bodies we serve.",
            "Much of this comes down to design decisions made early: N+1 redundancy that avoids over-provisioning, "
            "a Greenfield SDN architecture that reduces the physical footprint per unit of throughput, and "
            "power infrastructure — including APC (Schneider Electric) UPS systems — chosen specifically for "
            "long service life rather than short replacement cycles.",
            "As more regulated industries begin asking infrastructure vendors for energy and efficiency data "
            "alongside uptime SLAs, we expect this to become a standard line item in procurement conversations "
            "across Pakistan, not a differentiator reserved for global hyperscalers.",
        ],
    ),
    dict(
        slug="path-to-pakistans-first-ixp",
        title="Pakistan's Path to a Privately-Owned Internet Exchange Point",
        date="January 20, 2026", reading="4 minutes", category="Industry Insights",
        excerpt="Hispar Networks is on the path to becoming Pakistan's first privately owned Internet "
                "Exchange Point (IXP) — here's what that means for local connectivity.",
        body=[
            "Hispar Networks is on the path to becoming Pakistan's first privately owned Internet Exchange "
            "Point (IXP). For a country where most inter-carrier traffic still routes through a limited number "
            "of interconnection points, a privately operated, carrier-neutral exchange changes the economics "
            "of local connectivity meaningfully.",
            "Today, Hispar already operates a true carrier-neutral exchange: ISPs and carriers connect directly "
            "to our facility rather than routing through a third party, and our data centre is connected to "
            "all Tier-1 submarine cable landing stations in Pakistan. Becoming a formally recognised IXP is the "
            "next step in that direction.",
            "The practical benefit for enterprise, banking, education, and government clients is straightforward: "
            "lower latency for domestic traffic that would otherwise route unnecessarily through international "
            "hops, more resilient failover paths during outages, and a genuinely neutral point where carriers "
            "compete on service rather than gatekeeping access.",
            "This initiative sits alongside our existing Rated-3 TIA-942 certification and Greenfield SDN fabric "
            "as part of a broader thesis: that Pakistan's digital backbone should be built, owned, and operated "
            "domestically, to the same standards the rest of the world holds itself to.",
        ],
    ),
]

CLIENT_LOGOS = ["Bank of Punjab", "University of Lahore", "Wafaqi Mohtasib", "Fatima Memorial Hospital",
                "ICAP", "NUTECH", "Frequency Allocation Board", "Punjab Land Record Authority"]

PARTNER_LOGOS = ["Kaspersky", "Dell", "Cisco", "Huawei", "Fortinet", "VMware", "Veeam", "Ruckus",
                 "H3C", "Red Hat", "Vinchin", "Severalnines", "APC / Schneider", "Sangfor", "HP"]

def logo_strip(label="Trusted by leading technology brands"):
    pills = "\n".join(f'<span class="logo-pill">{n}</span>' for n in PARTNER_LOGOS)
    return f'''<section class="logo-strip">
  <div class="wrap">
    <div class="label">{label}</div>
    <div class="logo-row">{pills}</div>
  </div>
</section>'''

def cta_band(base, heading="Ready to Upgrade your infrastructure?",
             sub="Join industry leaders who trust Hispar Networks to power their most demanding applications.",
             cta_label="Get In Touch", cta_href=None):
    href = cta_href if cta_href else f"{base}contact.html"
    return f'''<div class="cta-band">
  <h2>{heading}</h2>
  <p>{sub}</p>
  <a href="{href}" class="btn btn-primary">{cta_label}</a>
</div>'''

print("Content blocks ready.")

# ============================================================
# PAGE BUILDERS
# ============================================================

def solution_card(base, sol):
    return f'''<a class="card clickable" href="{base}solutions/{sol['slug']}.html">
  <div class="icon">{sol['icon']}</div>
  <h3>{sol['title']}</h3>
  <p>{sol['lede']}</p>
  <span class="goto">Learn more &rarr;</span>
</a>'''

def client_pill_row():
    pills = "\n".join(f'<span class="logo-pill">{n}</span>' for n in CLIENT_LOGOS)
    return f'<div class="logo-row">{pills}</div>'

def article_card(base, art):
    return f'''<div class="article-card">
  <div class="article-thumb">{art['category'].upper()}</div>
  <div>
    <div class="article-meta">{art['date']} &middot; {art['reading']} read &middot; {art['category']}</div>
    <h3><a href="{base}news/{art['slug']}.html">{art['title']}</a></h3>
    <p>{art['excerpt']}</p>
    <a href="{base}news/{art['slug']}.html" class="btn btn-ghost btn-sm">Read More</a>
  </div>
</div>'''

# ---------- HOME ----------
def build_home():
    base = ""
    solution_cards = "\n".join(solution_card(base, s) for s in SOLUTIONS)
    articles = "\n".join(article_card(base, a) for a in NEWS_ARTICLES[:2])
    body = f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <div class="eyebrow">Next-Gen Networking Infrastructure</div>
      <h1>Architecting the <span style="color:var(--teal)">Digital Backbone</span> of Tomorrow.</h1>
      <p class="lede">HISPAR Networks is an enterprise technology and power solutions provider, operating
      Pakistan's own TIA-942 Rated-3 certified data centre, a true carrier-neutral exchange, and a live
      24/7 cybersecurity operations centre — all under one roof.</p>
      <div class="hero-ctas">
        <a href="{base}contact.html" class="btn btn-primary">Get In Touch</a>
        <a href="{base}about.html" class="btn btn-ghost">Explore More</a>
      </div>
    </div>
    <div>{NODE_ART}</div>
  </div>
</section>

{logo_strip()}

<section class="section">
  <div class="wrap">
    <div class="text-center" style="max-width:760px; margin:0 auto 56px;">
      <div class="eyebrow" style="justify-content:center;">Enterprise Performance at Scale</div>
      <h2>Engineered for Uncompromised Security, Reliability, and Speed</h2>
      <p style="color:var(--slate-500);">Six pillars underpin every deployment we run — from a single dedicated
      rack to a nationwide carrier interconnect.</p>
    </div>
    <div class="grid grid-3">
      {solution_cards}
    </div>
  </div>
</section>

<div class="stat-band">
  <div class="wrap">
    <div class="stat-grid">
      <div class="stat"><div class="num">100Gbps</div><div class="lbl">Cisco ACI switching fabric</div></div>
      <div class="stat"><div class="num">24/7</div><div class="lbl">Automated SNOC, Splunk-powered</div></div>
      <div class="stat"><div class="num">3</div><div class="lbl">Cities with DR coverage</div></div>
      <div class="stat"><div class="num">15+</div><div class="lbl">Global OEM partnerships</div></div>
    </div>
  </div>
</div>

<section class="section">
  <div class="wrap">
    <div class="eyebrow">Trusted By</div>
    <h2 style="margin-bottom:28px;">Proven Across Pakistan's Most Regulated Sectors</h2>
    {client_pill_row()}
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    {cta_band(base)}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="eyebrow">Latest News</div>
    <h2 style="margin-bottom:32px;">Stay Up to Date</h2>
    {articles}
    <div style="margin-top:8px;"><a href="{base}news/index.html" class="btn btn-ghost btn-sm">More News &rarr;</a></div>
  </div>
</section>
'''
    write("index.html", page(
        "Home", "HISPAR Networks — Pakistan's certified data centre operator, carrier-neutral exchange, "
        "and 24/7 managed cybersecurity practice.", base, "home", body))

# ---------- ABOUT ----------
def build_about():
    base = ""
    body = f'''
<section class="page-head">
  <div class="wrap">
    {crumb(base, [("Home","index.html"),("About Us", None)])}
    <div class="eyebrow">About Hispar Networks</div>
    <h1>Creating Networks and Power Systems That Evolve</h1>
    <p class="lede">IT infrastructure grows continuously within every enterprise. Too often in Pakistan, that
    growth happens without a long-term roadmap — and capital investment turns into unnecessary overhead. Hispar
    Networks exists to give companies a technology roadmap that scales with them, not against them.</p>
  </div>
</section>

<section class="section" id="story">
  <div class="wrap two-col">
    <div>
      <div class="eyebrow">Our Story</div>
      <h2>From a Single Vision to Pakistan's Own Rated-3 Data Centre</h2>
      <p>Hispar Networks was founded on a simple observation: Pakistani enterprises were investing heavily in
      IT infrastructure without a roadmap, turning long-term capital into short-term overhead. We set out to
      build the alternative — infrastructure designed to evolve alongside the businesses it serves.</p>
      <p>Today, Hispar is Pakistan's only organisation that owns and operates a certified data centre, delivers
      true carrier-neutral multi-ISP exchange services, and runs a live 24/7 cybersecurity operations centre —
      all under one roof, under one SLA.</p>
    </div>
    <div class="tl">
      <div class="tl-item"><div class="yr">2019</div><h3>Founded in Lahore</h3><p>Hispar Networks established, headquartered in Lahore with a vision for enterprise technology and power solutions built on long-term roadmaps.</p></div>
      <div class="tl-item"><div class="yr">Data Centre</div><h3>Pakistan's Largest Private Tier-3 Facility</h3><p>Engineered and installed the biggest Tier-3 data centre in the private sector — the second largest in Pakistan overall, later EPI-certified to ANSI/TIA-942-B Rated-3.</p></div>
      <div class="tl-item"><div class="yr">Security</div><h3>Kaspersky Platinum Partnership</h3><p>Became one of very few Kaspersky Platinum Partners in Pakistan and the country's only certified Splunk training provider.</p></div>
      <div class="tl-item"><div class="yr">Today</div><h3>Regional Expansion</h3><p>Operating from Lahore HQ with regional offices in Karachi and Islamabad, plus Hispar International (FZC) in UAE's SAIF Zone.</p></div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="eyebrow">What We Are</div>
    <h2 style="margin-bottom:36px;">Four Practices, One Accountable Partner</h2>
    <div class="grid grid-4">
      <div class="card"><div class="icon">🏢</div><h3>Data Centre Operator</h3><p>Pakistan's own TIA-942 Rated-3 certified DC. Greenfield SDN on Cisco ACI. 100Gbps fabric. True carrier-neutral exchange.</p></div>
      <div class="card"><div class="icon">🔧</div><h3>Technology Integrator</h3><p>End-to-end design, supply, deployment and support of enterprise infrastructure — networking, compute, storage, power, structured cabling.</p></div>
      <div class="card"><div class="icon">🛡</div><h3>Cybersecurity Practice</h3><p>Kaspersky Platinum Partner. Pakistan's only certified Splunk training provider. XDR, NDR, MDR, SOC/SIEM — managed or co-managed.</p></div>
      <div class="card"><div class="icon">☁️</div><h3>Managed &amp; Cloud Services</h3><p>IaaS, PaaS, DRaaS, Firewall aaS, SNOC aaS. SLA-backed, 24/7 monitored, GPU-ready infrastructure for regulated sectors.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="eyebrow">Certifications &amp; Standing</div>
    <h2 style="margin-bottom:32px;">Independently Verified, Globally Benchmarked</h2>
    <div class="grid grid-4">
      <div class="card text-center"><div class="badge">Certified</div><h3 style="margin-top:14px;">ANSI/TIA-942-B Rated-3</h3><p>EPI Certification, Singapore</p></div>
      <div class="card text-center"><div class="badge">Platinum</div><h3 style="margin-top:14px;">Kaspersky Security Partner</h3><p>One of very few in Pakistan</p></div>
      <div class="card text-center"><div class="badge">Certified</div><h3 style="margin-top:14px;">Splunk Training Provider</h3><p>Pakistan's only certified trainer</p></div>
      <div class="card text-center"><div class="badge">Gold</div><h3 style="margin-top:14px;">Dell Infrastructure Partner</h3><p>15+ OEM partnerships overall</p></div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="eyebrow">Regulated Sectors</div>
    <h2 style="margin-bottom:28px;">Built for Compliance-Grade Environments</h2>
    <div class="grid grid-3">
      <div class="card"><h3>Banking &amp; Finance</h3><p>Commercial banks, DFIs, microfinance institutions — including a 12,000-node deployment for Bank of Punjab.</p></div>
      <div class="card"><h3>Healthcare</h3><p>Hospitals and healthcare networks running compliance-grade data protection around the clock.</p></div>
      <div class="card"><h3>Higher Education</h3><p>Universities including University of Lahore, with 7,500 endpoints and 500 servers/VMs fully managed.</p></div>
      <div class="card"><h3>Federal Government</h3><p>Ministries and regulators, including a live deployment for Wafaqi Mohtasib (Federal Ombudsman).</p></div>
      <div class="card"><h3>Telecom &amp; ISP</h3><p>Carriers and internet service providers interconnecting at Hispar's carrier-neutral exchange.</p></div>
      <div class="card"><h3>Enterprise</h3><p>Manufacturing, logistics and services businesses relying on mission-critical uptime SLAs.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">{cta_band(base)}</div>
</section>
'''
    write("about.html", page(
        "About Us", "Learn about Hispar Networks — Pakistan's certified data centre operator, technology "
        "integrator, and cybersecurity practice.", base, "about", body))

# ---------- SOLUTIONS INDEX ----------
def build_solutions_index():
    base = "../"
    cards = "\n".join(solution_card(base, s) for s in SOLUTIONS)
    body = f'''
<section class="page-head">
  <div class="wrap">
    {crumb(base, [("Home","index.html"),("Solutions", None)])}
    <div class="eyebrow">Solutions</div>
    <h1>Six Pillars of Enterprise-Grade Infrastructure</h1>
    <p class="lede">From sub-millisecond latency to a live, Splunk-powered analytics centre, every Hispar
    solution is built on the same TIA-942 Rated-3 data centre and 100Gbps Cisco ACI fabric — so your
    infrastructure roadmap never becomes an overhead.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="grid grid-3">
      {cards}
    </div>
  </div>
</section>
<section class="section section-alt"><div class="wrap">{cta_band(base)}</div></section>
'''
    write("solutions/index.html", page(
        "Solutions", "Explore Hispar Networks' solutions: ultra-low latency, enterprise security, global "
        "connectivity, scalable infrastructure, SDN, and real-time analytics.", base, "solutions", body))

# ---------- SOLUTION DETAIL PAGES ----------
def build_solution_detail(sol, idx):
    base = "../"
    side_links = "\n      ".join(
        f'<a href="{base}solutions/{s["slug"]}.html" class="{"active" if s["slug"]==sol["slug"] else ""}">{s["nav"]}</a>'
        for s in SOLUTIONS
    )
    specs_html = "\n".join(
        f'<div class="spec-row"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in sol["specs"]
    )
    use_cases_html = "\n".join(f'<li>{u}</li>' for u in sol["use_cases"])

    layers_html = ""
    if "layers" in sol:
        layers_html = '<h2 style="margin-top:48px;">Four-Layer Defense Architecture</h2>' + "\n".join(
            f'<div class="layer"><div class="idx">{n}</div><div class="body"><b>{t}</b><br>{d}</div></div>'
            for n, t, d in sol["layers"]
        )

    prev_idx = (idx - 1) % len(SOLUTIONS)
    next_idx = (idx + 1) % len(SOLUTIONS)

    body = f'''
<section class="page-head">
  <div class="wrap">
    {crumb(base, [("Home","index.html"),("Solutions","solutions/index.html"),(sol["title"], None)])}
    <div class="eyebrow">Solution</div>
    <h1>{sol["icon"]} {sol["title"]}</h1>
    <p class="lede">{sol["lede"]}</p>
  </div>
</section>

<section class="section">
  <div class="wrap two-col">
    <div>
      <h2>Overview</h2>
      <p>{sol["overview"]}</p>

      {layers_html}

      <h2 style="margin-top:48px;">Technical Specifications</h2>
      <div class="spec-list">{specs_html}</div>

      <h2 style="margin-top:48px;">Use Cases</h2>
      <ul>{use_cases_html}</ul>

      <h2 style="margin-top:48px;">Proven in the Field</h2>
      <p>{sol["related"]}</p>

      <div style="display:flex; justify-content:space-between; margin-top:48px; border-top:1px solid var(--line); padding-top:24px;">
        <a href="{base}solutions/{SOLUTIONS[prev_idx]['slug']}.html" class="btn btn-ghost btn-sm">&larr; {SOLUTIONS[prev_idx]['nav']}</a>
        <a href="{base}solutions/{SOLUTIONS[next_idx]['slug']}.html" class="btn btn-ghost btn-sm">{SOLUTIONS[next_idx]['nav']} &rarr;</a>
      </div>
    </div>
    <aside class="side-nav">
      <div class="h">All Solutions</div>
      {side_links}
      <div style="margin-top:20px; padding-top:16px; border-top:1px solid var(--line);">
        <a href="{base}contact.html" class="btn btn-primary btn-sm" style="width:100%; justify-content:center;">Talk to an Engineer</a>
      </div>
    </aside>
  </div>
</section>

<section class="section section-alt"><div class="wrap">{cta_band(base, heading="See it running in your environment", sub="Our engineers will walk through a deployment plan specific to your infrastructure.")}</div></section>
'''
    write(f"solutions/{sol['slug']}.html", page(
        sol["title"], sol["lede"], base, "solutions", body))

# ---------- NEWS INDEX ----------
def build_news_index():
    base = "../"
    articles = "\n".join(article_card(base, a) for a in NEWS_ARTICLES)
    body = f'''
<section class="page-head">
  <div class="wrap">
    {crumb(base, [("Home","index.html"),("News", None)])}
    <div class="eyebrow">News &amp; Insights</div>
    <h1>Company News and Industry Insights</h1>
    <p class="lede">Updates from inside Hispar Networks, alongside our perspective on the infrastructure and
    cybersecurity trends shaping enterprise technology in Pakistan.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    {articles}
  </div>
</section>
'''
    write("news/index.html", page(
        "News", "Company news and industry insights from Hispar Networks.", base, "news", body))

# ---------- NEWS ARTICLE PAGES ----------
def build_news_article(art):
    base = "../"
    body_html = "\n".join(f'<p>{p}</p>' for p in art["body"])
    others = [a for a in NEWS_ARTICLES if a["slug"] != art["slug"]][:2]
    others_html = "\n".join(article_card(base, a) for a in others)
    body = f'''
<section class="page-head">
  <div class="wrap">
    {crumb(base, [("Home","index.html"),("News","news/index.html"),(art["title"], None)])}
    <div class="eyebrow">{art["category"]}</div>
    <h1 style="max-width:22ch;">{art["title"]}</h1>
    <p class="article-meta" style="font-size:.85rem;">{art["date"]} &middot; {art["reading"]} read</p>
  </div>
</section>
<section class="section">
  <div class="wrap" style="max-width:760px;">
    {body_html}
  </div>
</section>
<section class="section section-alt">
  <div class="wrap">
    <div class="eyebrow">More Reading</div>
    <h2 style="margin-bottom:28px;">Related Articles</h2>
    {others_html}
  </div>
</section>
'''
    write(f"news/{art['slug']}.html", page(
        art["title"], art["excerpt"], base, "news", body))

# ---------- CAREERS ----------
def build_careers():
    base = ""
    jobs = [
        ("Network Operations Engineer (SNOC)", "Lahore, PK", "Full-time", ["Cisco ACI", "Splunk", "24/7 Shift"]),
        ("Cybersecurity Analyst — SOC", "Lahore, PK", "Full-time", ["Kaspersky", "SIEM", "Threat Hunting"]),
        ("Data Centre Facilities Engineer", "Lahore, PK", "Full-time", ["TIA-942", "Power Systems", "On-site"]),
        ("Enterprise Account Manager", "Karachi, PK", "Full-time", ["B2B Sales", "Banking Sector", "Travel"]),
        ("Cloud Infrastructure Engineer", "Islamabad, PK", "Full-time", ["IaaS/PaaS", "VMware", "Automation"]),
    ]
    job_rows = "\n".join(f'''<div class="job-row">
  <div>
    <h3 style="margin-bottom:4px;">{title}</h3>
    <div class="tags"><span class="tag">{loc}</span><span class="tag">{ftype}</span>{"".join(f'<span class="tag">{t}</span>' for t in tags)}</div>
  </div>
  <a href="{base}careers.html#apply" class="btn btn-ghost btn-sm">Apply Now</a>
</div>''' for title, loc, ftype, tags in jobs)

    body = f'''
<section class="page-head">
  <div class="wrap">
    {crumb(base, [("Home","index.html"),("Careers", None)])}
    <div class="eyebrow">Careers</div>
    <h1>Build the Infrastructure Pakistan Runs On</h1>
    <p class="lede">We're a team of engineers, analysts, and operators running the country's own Rated-3
    data centre, a live 24/7 SOC, and a true carrier-neutral exchange. If you want your work to sit under
    banks, hospitals, universities, and federal institutions, we'd like to hear from you.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="eyebrow">Why Hispar</div>
    <h2 style="margin-bottom:32px;">What It's Like to Work Here</h2>
    <div class="grid grid-3">
      <div class="card"><div class="icon">🎓</div><h3>Certified Training</h3><p>Access to Pakistan's only certified Splunk training programme, plus Kaspersky and Cisco certification paths.</p></div>
      <div class="card"><div class="icon">🏗</div><h3>Real Infrastructure</h3><p>Work hands-on with Pakistan's largest private Tier-3 data centre and a 100Gbps Cisco ACI fabric.</p></div>
      <div class="card"><div class="icon">🌍</div><h3>Regional Reach</h3><p>Teams across Lahore, Karachi, Islamabad, and our UAE head office in SAIF Zone.</p></div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="eyebrow">Open Roles</div>
    <h2 style="margin-bottom:28px;">Current Openings</h2>
    {job_rows}
    <p style="margin-top:20px; color:var(--slate-500); font-size:.9rem;">Don't see the right fit? Send your CV to <a href="mailto:careers@hispar.net">careers@hispar.net</a> and we'll reach out when something opens up.</p>
  </div>
</section>

<section class="section" id="apply">
  <div class="wrap" style="max-width:640px;">
    <div class="eyebrow">Apply</div>
    <h2>Send Us Your Application</h2>
    <form id="apply-form" class="form-grid">
      <div><label for="apply-name">Full Name *</label><input id="apply-name" name="name" type="text" required placeholder="Your full name"></div>
      <div><label for="apply-email">Email *</label><input id="apply-email" name="email" type="email" required placeholder="you@example.com"></div>
      <div><label for="apply-role">Role You're Applying For *</label><input id="apply-role" name="role" type="text" required placeholder="e.g. SOC Analyst"></div>
      <div><label for="apply-msg-input">Cover Note</label><textarea id="apply-msg-input" name="message" rows="4" placeholder="Tell us about your experience..."></textarea></div>
      <button type="submit" class="btn btn-primary">Submit Application</button>
      <div id="apply-msg" class="form-msg"></div>
    </form>
  </div>
</section>
'''
    write("careers.html", page(
        "Careers", "Careers at Hispar Networks — join the team behind Pakistan's own Rated-3 data centre "
        "and 24/7 cybersecurity operations.", base, "careers", body))

# ---------- CONTACT ----------
def build_contact():
    base = ""
    body = f'''
<section class="page-head">
  <div class="wrap">
    {crumb(base, [("Home","index.html"),("Contact", None)])}
    <div class="eyebrow">Contact</div>
    <h1>Get in Touch, Send Us an Inquiry</h1>
    <p class="lede">Whether you need a certified data centre, managed cybersecurity, cloud infrastructure, or
    true carrier-neutral connectivity — our team responds within one business day.</p>
  </div>
</section>

<section class="section">
  <div class="wrap two-col">
    <form id="inquiry-form" class="form-grid">
      <div class="grid grid-2" style="gap:18px;">
        <div><label for="first-name">First Name *</label><input id="first-name" name="first-name" type="text" required placeholder="Usama"></div>
        <div><label for="last-name">Last Name *</label><input id="last-name" name="last-name" type="text" required placeholder="Ahmed"></div>
      </div>
      <div><label for="email">Email *</label><input id="email" name="email" type="email" required placeholder="usama@example.com"></div>
      <div><label for="company">Company</label><input id="company" name="company" type="text" placeholder="Your company name"></div>
      <div><label for="interest">I'm interested in</label>
        <select id="interest" name="interest">
          <option>Data Centre &amp; Colocation</option>
          <option>Cybersecurity Services</option>
          <option>Cloud &amp; Hosting</option>
          <option>Connectivity &amp; Network</option>
          <option>Managed Services</option>
          <option>Other</option>
        </select>
      </div>
      <div><label for="message">Message *</label><textarea id="message" name="message" rows="5" required placeholder="Tell us about your project..."></textarea></div>
      <button type="submit" class="btn btn-primary">Submit Inquiry</button>
      <div id="form-msg" class="form-msg"></div>
    </form>

    <div>
      <div class="card" style="margin-bottom:20px;">
        <h3>Lahore — Headquarters</h3>
        <p>2nd Floor, C-31/10, Commercial Zone<br>Main Blvd Lake City, Raiwind Road<br>+92 42 32303230</p>
      </div>
      <div class="card" style="margin-bottom:20px;">
        <h3>Karachi — Regional Office</h3>
        <p>8th Floor, Business Center, 19/1A<br>Shahra-e-Faisal, Block 6, PECHS</p>
      </div>
      <div class="card" style="margin-bottom:20px;">
        <h3>Islamabad — Regional Office</h3>
        <p>Plot 94, Street 96, I-8/4, Islamabad</p>
      </div>
      <div class="card">
        <h3>Head Office (UAE)</h3>
        <p>Hispar International (FZC)<br>SAIF Zone, P.O. Box 122933, UAE<br>+97 156 3081426</p>
      </div>
    </div>
  </div>
</section>
'''
    write("contact.html", page(
        "Contact", "Contact Hispar Networks — Lahore HQ, Karachi, Islamabad, and UAE offices.", base,
        "", body))

# ---------- PRIVACY / TERMS ----------
def build_legal():
    base = ""
    privacy_body = f'''
<section class="page-head">
  <div class="wrap">{crumb(base, [("Home","index.html"),("Privacy Policy", None)])}
  <div class="eyebrow">Legal</div><h1>Privacy Policy</h1>
  <p class="lede">Last updated January 2026. This policy explains how Hispar Networks Pvt Ltd collects, uses,
  and protects information submitted through this website.</p></div>
</section>
<section class="section">
  <div class="wrap" style="max-width:760px;">
    <h2>Information We Collect</h2>
    <p>We collect information you provide directly through our contact and careers forms, including your name,
    email address, company, and any message content you submit.</p>
    <h2>How We Use It</h2>
    <p>Information submitted is used solely to respond to your inquiry, evaluate a job application, or provide
    requested information about Hispar Networks' services. We do not sell or rent personal information to
    third parties.</p>
    <h2>Data Security</h2>
    <p>As a cybersecurity practice ourselves, we apply the same data-handling discipline to our own systems
    that we recommend to our clients — including access controls and monitored infrastructure.</p>
    <h2>Contact Us</h2>
    <p>For questions about this policy, contact us at <a href="mailto:info@hispar.net">info@hispar.net</a>.</p>
  </div>
</section>
'''
    write("privacy.html", page("Privacy Policy", "Hispar Networks privacy policy.", base, "", privacy_body))

    terms_body = f'''
<section class="page-head">
  <div class="wrap">{crumb(base, [("Home","index.html"),("Terms and Conditions", None)])}
  <div class="eyebrow">Legal</div><h1>Terms and Conditions</h1>
  <p class="lede">Last updated January 2026. Please read these terms carefully before using this website.</p></div>
</section>
<section class="section">
  <div class="wrap" style="max-width:760px;">
    <h2>Use of This Website</h2>
    <p>This website is provided for informational purposes about Hispar Networks Pvt Ltd's services. Content
    may be updated without notice.</p>
    <h2>Service Agreements</h2>
    <p>Any services described on this website are subject to separate signed service agreements and SLAs
    between Hispar Networks and the client. Nothing on this website constitutes a binding offer.</p>
    <h2>Intellectual Property</h2>
    <p>All content, trademarks, and logos on this website are the property of Hispar Networks Pvt Ltd unless
    otherwise noted.</p>
    <h2>Contact Us</h2>
    <p>For questions about these terms, contact us at <a href="mailto:info@hispar.net">info@hispar.net</a>.</p>
  </div>
</section>
'''
    write("terms.html", page("Terms and Conditions", "Hispar Networks terms and conditions.", base, "", terms_body))

# ============================================================
# RUN
# ============================================================
if __name__ == "__main__":
    build_home()
    build_about()
    build_solutions_index()
    for i, s in enumerate(SOLUTIONS):
        build_solution_detail(s, i)
    build_news_index()
    for a in NEWS_ARTICLES:
        build_news_article(a)
    build_careers()
    build_contact()
    build_legal()
    print("\nDone. Site generated at", ROOT)
