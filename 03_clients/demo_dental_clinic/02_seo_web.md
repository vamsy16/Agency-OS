# SEO & Web Deliverable

- Date: 2026-05-05
- Agent: 08 SEO & Web Architect
- Client: SmileCraft Dental Studio
- Status: QA Review
- Version: 1.0

## 1. Keyword Strategy (10 Clusters)
| # | Cluster | Primary Keyword | Secondary Keywords | Intent | Target Page | CTA |
|---|---|---|---|---|---|---|
| 1 | Local dentist core | dentist in indiranagar | dental clinic indiranagar, best dentist near indiranagar, dentist near me indiranagar | Local/Transactional | Home / Location page | Book Free Consultation |
| 2 | Root canal | root canal treatment in indiranagar | painless rct bengaluru, root canal dentist near me, rct cost indiranagar [CONFIRM] | Transactional | Root Canal service page | Call for Appointment |
| 3 | Teeth whitening | teeth whitening in bengaluru | professional teeth whitening indiranagar, smile whitening dentist, teeth cleaning and whitening | Commercial | Cosmetic Dentistry page | Book Smile Assessment |
| 4 | Invisalign/aligners | invisalign dentist in bengaluru | clear aligners indiranagar, braces alternative bengaluru, teeth alignment consultation | Commercial | Invisalign page | Book Aligners Consult |
| 5 | Kids dentist | kids dentist in indiranagar | pediatric dental clinic bengaluru, child dentist near me, painless dental care for kids | Local/Transactional | Pediatric Dentistry page | Book Kids Checkup |
| 6 | Dental implants | dental implants in bengaluru | tooth implant clinic indiranagar, missing tooth replacement bengaluru, implant dentist near me | High-intent transactional | Implants page | Book Implant Consultation |
| 7 | Emergency dental | emergency dentist in indiranagar | tooth pain dentist near me, urgent dental clinic bengaluru, dental emergency open now | Urgent/Transactional | Emergency page / GBP | Call Now |
| 8 | Smile makeover | smile makeover in bengaluru | cosmetic dentist indiranagar, smile design bengaluru, veneer consultation | Commercial | Cosmetic page | Book Smile Assessment |
| 9 | Teeth cleaning | teeth cleaning in indiranagar | dental cleaning near me, scaling and polishing bengaluru, gum cleaning dentist | Transactional | Preventive care page | Book Cleaning |
| 10 | Trust/brand | smilecraft dental studio reviews | smilecraft dental studio indiranagar, dentist dr priya menon bengaluru [CONFIRM] | Branded/Navigational | About/Reviews page | Read Reviews / Book |

## 2. On-Page Meta Tags
| Page | Meta Title | Meta Description | Primary Keyword | Notes |
|---|---|---|---|---|
| Home | Dentist in Indiranagar, Bengaluru | SmileCraft Dental Studio | Gentle, modern dental care in Indiranagar. Book a free consultation for family, cosmetic, and emergency dentistry at SmileCraft Dental Studio. | dentist in indiranagar | Keep CTA clear; add LocalBusiness schema |
| Root Canal Service | Root Canal Treatment in Indiranagar | SmileCraft Dental | Comfortable root canal care with clear guidance and modern equipment. Book your consultation at SmileCraft Dental Studio, Indiranagar. | root canal treatment in indiranagar | Add FAQ schema if FAQs added |
| Cosmetic/Whitening | Teeth Whitening in Bengaluru | SmileCraft Dental Studio | Brighten your smile with professional teeth whitening in Bengaluru. Safe, dentist-supervised care. Book a smile assessment today. | teeth whitening in bengaluru | Avoid unrealistic before/after claims |
| Contact/Booking | Book a Dental Appointment | SmileCraft Dental Studio | Book your dental consultation in Indiranagar, Bengaluru. Call, WhatsApp, or submit the form. Mon-Sat 10 AM-8 PM. | dental appointment indiranagar | Include click-to-call and WhatsApp tracking |

## 3. JSON-LD Schema
### LocalBusiness
```json
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "name": "SmileCraft Dental Studio",
  "url": "https://smilecraftdental.in",
  "telephone": "+91-98765-43210",
  "email": "hello@smilecraftdental.in",
  "description": "Family and cosmetic dental clinic in Indiranagar, Bengaluru offering gentle, modern dental care.",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "12th Main Road, Indiranagar [CONFIRM full street address]",
    "addressLocality": "Bengaluru",
    "addressRegion": "Karnataka",
    "postalCode": "560038",
    "addressCountry": "IN"
  },
  "areaServed": [
    "Indiranagar",
    "Koramangala",
    "Domlur",
    "HAL 2nd Stage",
    "CV Raman Nagar"
  ],
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday"
      ],
      "opens": "10:00",
      "closes": "20:00"
    }
  ],
  "sameAs": [
    "https://www.instagram.com/smilecraftdentalstudio",
    "https://www.facebook.com/smilecraftdentalstudio"
  ],
  "priceRange": "₹₹"
}
```

### Service
```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Dental Consultation and Cosmetic Dentistry",
  "provider": {
    "@type": "Dentist",
    "name": "SmileCraft Dental Studio",
    "telephone": "+91-98765-43210",
    "url": "https://smilecraftdental.in"
  },
  "areaServed": {
    "@type": "City",
    "name": "Bengaluru"
  },
  "description": "Dental consultations, teeth cleaning, root canal treatment, teeth whitening, aligner consultations, and family dental care.",
  "offers": {
    "@type": "Offer",
    "description": "Free 10-minute dental consultation and digital smile assessment for first-time visitors. Terms apply.",
    "priceCurrency": "INR",
    "availability": "https://schema.org/InStock"
  }
}
```

## 4. Google Business Profile Posts (4)
### Post 1
- **Type:** Update
- **Headline:** Gentle Dental Care in Indiranagar
- **Body:** Looking for a dentist in Indiranagar who takes time to explain your options? At SmileCraft Dental Studio, we focus on comfortable, clear, and patient-first care for families and professionals. Book your visit today.
- **CTA:** Book
- **Image guidance:** Bright clinic reception or dentist-patient consultation photo (with consent).
- **UTM/tag:** `utm_source=gbp&utm_medium=organic&utm_campaign=brand_update`

### Post 2
- **Type:** Offer
- **Headline:** Free 10-Minute Dental Consultation
- **Body:** Not sure what treatment you need? Start with a free 10-minute dental consultation and digital smile assessment at SmileCraft Dental Studio, Indiranagar. Get a clear next step before you decide. [CONFIRM offer terms/validity].
- **CTA:** Call now
- **Image guidance:** Clean smile close-up or consultation visual with offer overlay.
- **UTM/tag:** `utm_source=gbp&utm_medium=organic&utm_campaign=free_consult_offer`

### Post 3
- **Type:** Update
- **Headline:** Tooth Pain? Don’t Wait It Out
- **Body:** Tooth sensitivity or pain can get worse when ignored. Our team in Indiranagar offers careful evaluations and clear treatment plans so you know exactly what to expect. Call or WhatsApp to book.
- **CTA:** Call now
- **Image guidance:** Educational graphic: "3 signs you should see a dentist".
- **UTM/tag:** `utm_source=gbp&utm_medium=organic&utm_campaign=tooth_pain_awareness`

### Post 4
- **Type:** Update
- **Headline:** Family-Friendly Dentist Near You
- **Body:** From kids' checkups to routine cleaning and smile care, SmileCraft Dental Studio makes dental visits simple and comfortable. Conveniently located in Indiranagar, Bengaluru. Book an appointment this week.
- **CTA:** Book
- **Image guidance:** Family-friendly clinic photo or kid-smile visual (with consent).
- **UTM/tag:** `utm_source=gbp&utm_medium=organic&utm_campaign=family_dentist`

## 5. Landing Page
- **File:** `03_clients/demo_dental_clinic/assets/smilecraft_landing_page.html`
- **Template used:** `02_templates/landing_page.html`
- **Sections included:** Hero, Pain Points, Services, Social Proof, FAQ, Lead Form
- **Primary CTA:** Book Free Consultation
- **Form fields:** Name, Phone, Service, Message
- **Customization notes:** Teal/white palette, WhatsApp/call CTAs, dental compliance disclaimer in FAQ/footer area.

## 6. Implementation Notes
- **Tracking:** Set up GA4 events (`generate_lead`, `click_to_call`, `whatsapp_click`), Meta Pixel Lead event, and GTM container.
- **Technical SEO:** Add canonical URL, OG tags, compress hero images, ensure mobile LCP < 2.5s target, submit sitemap in GSC.
- **Accessibility:** Form labels present, tap targets > 44px, contrast-safe teal/white buttons, FAQ keyboard accessible.
- **Next steps:** Confirm full address, ratings, and offer terms before publishing schema and landing page claims.
