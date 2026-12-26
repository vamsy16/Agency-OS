# SEO & Web Deliverable

- Date: YYYY-MM-DD
- Agent: 08 SEO & Web Architect
- Client: [Client Name]
- Status: Draft
- Version: 1.0

## 1. Keyword Strategy (10 Clusters)
| # | Cluster | Primary Keyword | Secondary Keywords | Intent | Target Page | CTA |
|---|---|---|---|---|---|---|
| 1 |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |
| 4 |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |
| 6 |  |  |  |  |  |  |
| 7 |  |  |  |  |  |  |
| 8 |  |  |  |  |  |  |
| 9 |  |  |  |  |  |  |
| 10 |  |  |  |  |  |  |

## 2. On-Page Meta Tags
| Page | Meta Title | Meta Description | Primary Keyword | Notes |
|---|---|---|---|---|
| Home |  |  |  |  |
| Service |  |  |  |  |
| Location/Booking |  |  |  |  |
| Contact |  |  |  |  |

## 3. JSON-LD Schema
### LocalBusiness
```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "[Business Name]",
  "url": "[Website URL]",
  "telephone": "[Phone]",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "[Street Address]",
    "addressLocality": "[City]",
    "addressRegion": "[State]",
    "postalCode": "[Postal Code]",
    "addressCountry": "[Country]"
  },
  "areaServed": "[Service Area]",
  "openingHours": "[Opening Hours]"
}
```

### Service
```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "[Service Type]",
  "provider": {
    "@type": "LocalBusiness",
    "name": "[Business Name]"
  },
  "areaServed": "[City/Area]",
  "description": "[Service description]"
}
```

## 4. Google Business Profile Posts (4)
### Post 1
- **Type:** Update
- **Headline:** 
- **Body:** 
- **CTA:** 
- **Image guidance:** 
- **UTM/tag:** 

### Post 2
- **Type:** Offer
- **Headline:** 
- **Body:** 
- **CTA:** 
- **Image guidance:** 
- **UTM/tag:** 

### Post 3
- **Type:** Update
- **Headline:** 
- **Body:** 
- **CTA:** 
- **Image guidance:** 
- **UTM/tag:** 

### Post 4
- **Type:** Event/Update
- **Headline:** 
- **Body:** 
- **CTA:** 
- **Image guidance:** 
- **UTM/tag:** 

## 5. Landing Page
- **File:** `03_clients/<client>/assets/<client_slug>_landing_page.html`
- **Template used:** `02_templates/landing_page.html`
- **Sections included:** Hero, Pain Points, Services, Social Proof, FAQ, Lead Form
- **Primary CTA:** 
- **Form fields:** Name, Phone, Service, Message
- **Customization notes:** 

## 6. Implementation Notes
- **Tracking:** GA4 events, Meta Pixel, form conversion, call click
- **Technical SEO:** Canonical tag, OG tags, robots/indexing, image compression, mobile checks
- **Accessibility:** Labels on inputs, alt text, contrast-safe colors, keyboard-friendly FAQ
- **Next steps:** 
