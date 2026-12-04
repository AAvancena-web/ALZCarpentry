# -*- coding: utf-8 -*-
"""All site copy and data for alzcarpentrymelb.com.au.
Edit text here, then run `python3 _src/build.py` to regenerate the HTML pages."""

SITE = {
    "domain": "https://www.alzcarpentrymelb.com.au",
    "name": "ALZ Carpentry",
    "owner": "Ali",
    "phone": "0403 302 608",
    "phone_tel": "+61403302608",
    "email": "alzcarpentry187@gmail.com",
    "street": "14 St Helena Rd",
    "suburb": "Greensborough",
    "state": "VIC",
    "postcode": "3088",
    "abn": "30 790 160 074",
    "years": 14,
    "hours": [("Mon – Fri", "7:00am – 5:00pm"), ("Saturday", "9:00am – 5:00pm"), ("Sunday", "By appointment")],
    "google": "https://share.google/35vnPt1LGswoudLhk",
    "instagram": "https://www.instagram.com/alz_carpentry/",
    "facebook": "https://www.facebook.com/p/ZAAS-Carpentry-100063519822829",
    "reviews_url": "https://www.trustindex.io/reviews/alzcarpentry.com.au",
    "rating_label": "Excellent",
    "review_count": 28,
    "rating": "4.8",
    # Quote form handler. FormSubmit emails each enquiry to the address below
    # (the first submission sends a one-off activation email to that inbox).
    # Swap for Web3Forms / Formspree / your host's form handler if preferred.
    "form_action": "https://formsubmit.co/alzcarpentry187@gmail.com",
}

# ---------------------------------------------------------------- Services
# Order = navigation order. main=True marks the four headline services.
SERVICES = [
    {
        "slug": "home-extensions", "name": "Home Extensions", "main": True,
        "short": "Single and double-storey additions that blend with your existing home.",
        "img": "https://images.unsplash.com/photo-1572534382964-664044795b84?w=1600&q=80&auto=format&fit=crop",
        "meta_title": "Home Extensions Melbourne | Single & Double Storey | ALZ Carpentry",
        "meta_desc": "Need more space? ALZ Carpentry builds single and double-storey home extensions across Melbourne's north and north-east. Permits handled. Free quotes.",
        "tagline": "Love your location. Need more room.",
        "h1": "Home Extensions in Melbourne",
        "intro": "Love your location but running out of room? An extension gives you the space you need without the cost and stress of moving. We design and build extensions that look like they've always been part of your home.",
        "points": ["Single and double-storey extensions", "Help with permits and approvals", "Seamless match to your existing home"],
        "body": [
            ("Types of Extensions We Build", [("defs", [
                ("Rear extensions", "Open-plan kitchen, living and dining areas that open onto the backyard."),
                ("Bedroom and ensuite additions", "Extra room for growing families or guests."),
                ("Second-storey additions", "Double your space without losing yard."),
                ("Kitchen extensions", "More bench space, storage and natural light."),
            ])]),
            ("Blending Old and New", [("p", "A good extension shouldn't look like an add-on. We match rooflines, cladding, window styles and floor levels so the new space flows naturally from the old, whether your home is a period weatherboard or a modern brick build.")]),
            ("Our Extension Process", [("steps", [
                ("Site visit and consultation", "We look at your home, discuss your ideas and budget."),
                ("Design and quote", "A clear scope, timeline and fixed quote."),
                ("Permits and approvals", "We guide you through council and building permits."),
                ("Construction", "Framing, roofing, cladding, plastering and finishing, all by one team."),
                ("Handover", "Final inspection and walkthrough before we hand over the keys."),
            ])]),
            ("Add Value as Well as Space", [("p", "A well-designed extension improves day-to-day living and can add significant value to your property. We help you plan an addition that suits your needs now and into the future.")]),
        ],
        "cta": "Talk to us about your extension",
        "gallery": [29, 30, 38],
        "faqs": ["ext-time", "ext-code", "permits", "design"],
    },
    {
        "slug": "house-renovations", "name": "House Renovations", "main": True,
        "short": "Kitchens, living areas and whole-home makeovers.",
        "img": "services/house-renovations.jpg",
        "meta_title": "House Renovations Melbourne | Renovation Carpenters | ALZ Carpentry",
        "meta_desc": "Kitchen, living area and whole-home renovations across Melbourne's north and north-east. One team from design to handover. Free quotes: 0403 302 608.",
        "tagline": "Creating spaces you'll love to live in",
        "h1": "House Renovations in Melbourne",
        "intro": "If your home no longer suits the way you live, a renovation can change that without the cost of moving. From a single room to a full makeover, we manage the whole job with one team and one point of contact.",
        "points": ["Kitchens, living areas and bedrooms", "Whole-home renovations", "Heritage and modern homes"],
        "body": [
            ("What We Renovate", [("defs", [
                ("Kitchens", "New layouts, cabinetry, benchtops and better storage."),
                ("Living and dining areas", "Open-plan conversions and wall removals."),
                ("Bedrooms", "Built-in robes, new flooring and finishes."),
                ("Whole homes", "Complete interior updates, inside and out."),
            ])]),
            ("Modern Updates, Respect for Character", [("p", "Melbourne is full of period homes with features worth keeping. We can restore original details such as fretwork, skirting and fireplaces while bringing kitchens, bathrooms and living spaces up to date.")]),
            ("How We Keep Renovations on Track", [("steps", [
                ("Consultation", "We listen to your goals, budget and timeframe."),
                ("Clear scope and quote", "No surprises later."),
                ("Planned build", "Trades scheduled in the right order to keep disruption low."),
                ("Regular updates", "You always know what's happening and what's next."),
                ("Final walkthrough", "We fix any last details before handover."),
            ])]),
            ("Live In While We Work?", [("p", "Many clients stay home during their renovation. We plan the work in stages where possible, keep areas sealed off and clean up at the end of every day.")]),
        ],
        "cta": "Start planning your renovation",
        "gallery": [23, 24, 25],
        "faqs": ["budget", "qc", "cleanup", "cabinetry"],
    },
    {
        "slug": "decks-pergolas", "name": "Decks & Pergolas", "main": True,
        "short": "Custom timber and composite outdoor areas built for Melbourne weather.",
        "img": "services/decks-pergolas.jpg", "img2": "services/pergolas.jpg",
        "meta_title": "Decks & Pergolas Melbourne | Custom Deck Carpenters | ALZ Carpentry",
        "meta_desc": "Custom timber and composite decks and pergolas built to handle Melbourne weather. Local, licensed deck carpenters. Free quotes: 0403 302 608.",
        "tagline": "From concept to completion",
        "h1": "Decks & Pergolas in Melbourne",
        "intro": "A well-built deck gives you a second living room, outdoors. We design and build custom timber and composite decks, often paired with a pergola, that suit the way you actually use your backyard.",
        "points": ["Custom designs for any size or slope", "Timber, composite and PVC options", "Built to handle Melbourne's weather"],
        "body": [
            ("Decks Designed Around How You Live", [
                ("p", "Some clients want a quiet spot for a morning coffee. Others want room for a barbecue, an outdoor table and the whole family. We start by asking how you'll use the space, then design the layout, height, steps and balustrades to match."),
                ("p", "Tight or sloping block? That's where good design matters most. We make the most of awkward spaces with multi-level decks, built-in seating and clever step layouts."),
            ]),
            ("Choosing Your Decking Material", [
                ("defs", [
                    ("Hardwood timber", "Natural look and warmth. Needs oiling to stay at its best."),
                    ("Composite", "Low maintenance, fade and splinter resistant, consistent colour."),
                    ("PVC", "Lightweight and moisture resistant, good for wet or shaded areas."),
                ]),
                ("p", "We'll talk you through the cost and upkeep of each so you can choose what suits your budget and lifestyle."),
            ]),
            ("Add a Pergola for Shade and Shelter", [
                ("p", "A pergola turns a deck into a space you can use year-round. We build open-slat, louvred and roofed pergolas that tie in with your deck and home."),
                ("p", "A pergola gives you shade, shelter and a defined outdoor space you'll use all year round. We design and build custom pergolas for patios, decks, gardens and pool areas."),
                ("ul", ["Custom designs to suit your space", "Open, louvred and roofed options", "Premium quality at a fair price"]),
                ("h3", "Pergola Types"),
                ("defs", [
                    ("Open-slat timber", "Classic look with dappled shade, ideal for climbing plants."),
                    ("Louvred", "Adjustable blades so you control sun and rain."),
                    ("Roofed", "Polycarbonate or Colorbond roofing for full weather protection."),
                    ("Freestanding or attached", "Next to the house, over a deck, or as a feature in the garden."),
                ]),
                ("h3", "Designed to Fit Your Outdoor Space"),
                ("p", "We start with a consultation to understand how you'll use the area, whether that's dining, lounging, a poolside cabana or a spot for the barbecue. Then we design the size, height and finish to suit your home and yard."),
                ("h3", "Pair It With a Deck"),
                ("p", "Many clients combine a pergola with a new deck for a complete outdoor living area. Because we build both, it all comes together as one job."),
            ]),
            ("After Your Deck Is Built", [("p", "We'll show you how to care for your new deck, from cleaning to re-oiling or sealing, so it looks good for years. If you ever have a question, just call.")]),
        ],
        "cta": "Plan your new deck or pergola",
        "gallery": [15, 17, 33, 6, 13, 16],
        "faqs": ["deck-materials", "deck-custom", "deck-maint", "warranty"],
    },
    {
        "slug": "bathroom-laundry-renovations", "name": "Bathroom & Laundry Renovations", "main": True,
        "short": "Waterproofed, practical spaces you'll enjoy using.",
        "img": "services/bathroom-laundry.jpg",
        "meta_title": "Bathroom & Laundry Renovations Melbourne | ALZ Carpentry",
        "meta_desc": "Bathroom and laundry renovations in Melbourne, from design to waterproofing and finishes. Practical, stylish spaces. Free quotes: 0403 302 608.",
        "tagline": "Crafting modern comforts in every corner",
        "h1": "Bathroom & Laundry Renovations in Melbourne",
        "intro": "Your bathroom and laundry get used every single day, so they should work well and feel good to be in. We renovate tired, cramped spaces into practical, modern rooms built to last.",
        "points": ["Full renovations from strip-out to finish", "Waterproofing included", "Smart storage and layout planning"],
        "body": [
            ("Bathrooms That Work for You", [("p", "Whether it's a family bathroom, an ensuite or a powder room, we plan the layout around how you use it. That includes walk-in showers, double vanities, extra storage, better lighting and ventilation that keeps mould away.")]),
            ("Laundries With More Room to Move", [("p", "A well-planned laundry saves time every week. We fit bench space, overhead and under-bench storage, hanging space and room for your appliances, even in small areas.")]),
            ("Our Renovation Process", [("steps", [
                ("Consultation", "We look at the space and talk through your ideas and budget."),
                ("Design options", "Layout, fixtures and finishes to choose from."),
                ("Strip-out and preparation", "Removal of old fittings and preparation of the room."),
                ("Plumbing, electrical and waterproofing", "Done properly, to code."),
                ("Tiling, fixtures and finishing", "Then a full clean before handover."),
            ])]),
            ("Small Space? No Problem", [("p", "Small bathrooms and laundries are our speciality. Wall-hung vanities, niches, sliding doors and clever storage make even the tightest room feel bigger.")]),
        ],
        "cta": "Start your bathroom or laundry renovation",
        "gallery": [],
        "faqs": ["waterproof", "bath-process", "cabinetry", "budget"],
    },
    {
        "slug": "carpentry-framing", "name": "Carpentry & Framing",
        "short": "Framing, lock-up, fixing and carports by licensed carpenters.",
        "img": "https://images.unsplash.com/photo-1676802037786-3697d60497ae?w=1600&q=80&auto=format&fit=crop",
        "meta_title": "Carpenters Melbourne | Framing, Lock-Up, Fixing & Carports | ALZ Carpentry",
        "meta_desc": "Licensed carpenters in Greensborough for framing, lock-up, fix-out and carports across Melbourne's north and north-east. Free quotes: 0403 302 608.",
        "tagline": "The structure everything else depends on",
        "h1": "Carpentry Services in Melbourne",
        "intro": "Carpentry is where ALZ started, and it's still the backbone of every job we do. From wall frames and roof trusses to the final skirting board, our carpenters build it square, plumb and to code.",
        "points": ["Framing and lock-up stages", "Fix-out: doors, skirting, architraves, built-ins", "Carports, gates and screens"],
        "body": [
            ("What We Build", [("defs", [
                ("Framing", "Wall frames, floor framing and roof trusses for extensions, renovations and new builds."),
                ("Lock-up", "External cladding, windows and external doors fitted so the build is secure and weathertight."),
                ("Fixing (fix-out)", "Internal doors, skirting, architraves, shelving, wardrobes and built-in joinery."),
                ("Carports", "Timber and steel carports designed to suit your home and your block."),
                ("Gates, fences and screens", "Feature timber gates, privacy screens and side-access fencing."),
            ])]),
            ("For Homeowners and Builders", [
                ("p", "We work directly for homeowners and as the carpentry trade for builders and developers. Either way you get the same thing: a crew that turns up on time, reads the plans properly and leaves the frame ready for the next trade."),
            ]),
            ("Done Right the First Time", [
                ("p", "Accurate set-out saves money at every later stage. Straight walls make plastering easier, square openings make doors hang properly, and a level floor frame means your flooring goes down flat. That's why we take the time to get the carpentry right."),
            ]),
        ],
        "cta": "Get a carpentry quote",
        "gallery": [38, 20, 8],
        "faqs": ["licensed", "insured", "cabinetry", "quote"],
    },
    {
        "slug": "timber-flooring", "name": "Timber Flooring",
        "short": "Hardwood, engineered and laminate floors, installed and refinished.",
        "img": "services/timber-flooring.jpg",
        "meta_title": "Timber Flooring Melbourne | Installation & Refinishing | ALZ Carpentry",
        "meta_desc": "Hardwood, engineered and laminate timber flooring installed, repaired and refinished across Melbourne. Transparent pricing, free quotes.",
        "tagline": "Timeless elegance, lasting quality",
        "h1": "Timber Flooring in Melbourne",
        "intro": "Timber floors bring warmth and character to any room, and they last for decades when laid properly. We supply, install, repair and refinish timber floors for homes and businesses across Melbourne.",
        "points": ["Hardwood, engineered and laminate", "Installation, repairs and refinishing", "Transparent, upfront pricing"],
        "body": [
            ("Flooring Options", [
                ("defs", [
                    ("Solid hardwood", "Classic, durable and can be sanded back many times over its life."),
                    ("Engineered timber", "A real timber top layer over a stable core. Great for most rooms and quicker to install."),
                    ("Laminate", "Budget-friendly, scratch resistant and low maintenance."),
                ]),
                ("p", "We'll help you weigh up look, durability and cost to find the right fit."),
            ]),
            ("Installation Done Right", [("p", "A great floor starts underneath. We check and level the subfloor, choose the right underlay and fixing method, and allow for expansion so your floor stays flat and quiet for years.")]),
            ("Repairs and Refinishing", [("p", "Scratched, worn or damaged boards? We replace damaged sections and sand and re-coat existing floors to bring them back to life.")]),
            ("How Long Does It Take?", [("p", "Most rooms are done in a few days. The exact timing depends on the area, the flooring type and any subfloor work. We'll give you a timeline with your quote.")]),
        ],
        "cta": "Get a free flooring quote",
        "gallery": [33, 23],
        "faqs": ["floor-types", "floor-time", "qc", "quote"],
    },
    {
        "slug": "weatherboards-fascia", "name": "Weatherboards & Fascia Replacement", "nav": "Weatherboards & Fascia",
        "short": "Replacements that protect your home and lift its street appeal.",
        "img": "services/weatherboards-fascia.jpg",
        "meta_title": "Weatherboard & Fascia Replacement Melbourne | ALZ Carpentry",
        "meta_desc": "Weatherboard and fascia replacement in Melbourne. Protect your home from the weather and lift its street appeal. Licensed carpenters, free quotes.",
        "tagline": "Quality replacements, lasting impressions",
        "h1": "Weatherboard & Fascia Replacement in Melbourne",
        "intro": "Your weatherboards and fascias are your home's first line of defence against the weather, and the first thing people notice from the street. When they're cracked, warped or rotting, we replace them properly.",
        "points": ["Full or partial weatherboard replacement", "Timber and fibre cement fascias", "Matched to your home's existing profile"],
        "body": [
            ("Signs It's Time to Replace", [("ul", [
                "Boards that are cracked, split, warped or soft",
                "Paint that won't stay on",
                "Gaps letting in draughts or water",
                "Sagging gutters caused by rotten fascia boards",
            ])]),
            ("Weatherboard Replacement", [("p", "We replace damaged boards with new ones that match your existing profile, or re-clad the whole house for a fresh look. Options include timber and low-maintenance fibre cement. New weatherboards also improve insulation and weatherproofing.")]),
            ("Fascia Replacement", [("p", "Fascia boards hold your gutters and protect your roof edge. Rotten fascias can cause gutters to sag and water to get into your roof space. We remove damaged fascia, check the rafter ends, and fit new boards ready for gutters and paint.")]),
            ("Selling Soon?", [("p", "Fresh weatherboards and fascias are one of the quickest ways to boost street appeal before going to market.")]),
        ],
        "cta": "Get a free weatherboard or fascia quote",
        "gallery": [2, 3, 11],
        "faqs": ["heritage", "insured", "warranty", "quote"],
    },
    {
        "slug": "timber-restoration", "name": "Timber Restoration",
        "short": "Repairs and refinishing for weathered or rotting timber.",
        "img": "https://images.unsplash.com/photo-1788399629860-042a6c4a0ff6?w=1600&q=80&auto=format&fit=crop",
        "meta_title": "Timber Restoration Melbourne | Rot Repairs & Refinishing | ALZ Carpentry",
        "meta_desc": "Timber rot repairs, restoration and refinishing for weatherboards, fascias, windows, fences and cladding across Melbourne. Free quotes.",
        "tagline": "Restore timber's natural beauty",
        "h1": "Timber Restoration in Melbourne",
        "intro": "Rotting or weathered timber looks tired, and over time it becomes unsafe. We repair, restore and protect the timber in and around your home, bringing it back as close to original as possible.",
        "points": ["Rot and decay repairs", "Sanding, staining and sealing", "Structural timber maintenance"],
        "body": [
            ("What We Restore", [("ul", [
                "Weatherboards", "Timber fascias", "Window frames and doors", "Timber fencing", "Timber cladding", "Posts, beams, balconies and pergolas",
            ])]),
            ("Our Restoration Process", [("steps", [
                ("Inspect and repair", "We find the damage, replace rotten sections and fix cracks and splits."),
                ("Clean and prepare", "Old coatings, dirt and grime are stripped back to sound timber."),
                ("Protect and finish", "Stains, oils, varnishes or paint, matched to the look you want and sealed against moisture, UV and insects."),
                ("Structural care", "Load-bearing posts and beams are checked and reinforced where needed."),
            ])]),
            ("Why Acting Early Matters", [
                ("p", "Timber rot starts when wood stays damp and can't dry out. Once it takes hold, it spreads faster and weakens the structure. Early signs are easy to miss, so look out for:"),
                ("ul", ["Discoloured or darkened timber", "Soft or spongy spots", "Flaking paint or swelling", "Damage on exposed ends such as fascias, balcony beams and pergola rafters"]),
                ("p", "Catching it early means a repair, not a full replacement."),
            ]),
        ],
        "cta": "Book a timber inspection",
        "gallery": [5, 16, 10],
        "faqs": ["insured", "warranty", "references", "quote"],
    },
    {
        "slug": "doors-windows", "name": "Doors & Windows Replacement", "nav": "Doors & Windows",
        "short": "Energy-efficient replacements, including for heritage homes.",
        "img": "https://images.unsplash.com/photo-1506636366880-b083d2cb2f34?w=1600&q=80&auto=format&fit=crop",
        "meta_title": "Doors & Windows Replacement Melbourne | ALZ Carpentry",
        "meta_desc": "Energy-efficient door and window replacement across Melbourne, including heritage homes. Precise installation by licensed carpenters. Free quotes.",
        "tagline": "Warmer, quieter, more secure",
        "h1": "Doors & Windows Replacement in Melbourne",
        "intro": "Draughty windows or a front door that sticks? We supply and install energy-efficient doors and windows that improve insulation, security and street appeal, with the precise fitting and finishing that makes them work properly for years.",
        "points": ["Energy-efficient options", "Heritage-sympathetic replacements", "Precise installation and finishing"],
        "body": [
            ("What We Replace", [("defs", [
                ("Front and entry doors", "Solid timber, glazed and feature doors, hung and hardware fitted."),
                ("Internal doors", "Hinged, cavity sliding and barn-style doors, including new frames and architraves."),
                ("Windows", "Timber and aluminium windows, double glazing and full frame replacements."),
                ("Sliding and stacker doors", "Open your living area up to the deck or backyard."),
            ])]),
            ("Tailored to Your Home", [("p", "Every home is different. We measure carefully, recommend options that suit your home's style and budget, and use quality materials for durability, energy efficiency and security.")]),
            ("Heritage Homes", [("p", "In period homes we match replacements to the character of the property, from sash windows to panelled doors, so the upgrade doesn't look out of place.")]),
            ("From Assessment to Installation", [("steps", [
                ("Assessment", "We check the existing openings, frames and any rot or movement."),
                ("Options and quote", "Styles, glazing and hardware explained, with a clear price."),
                ("Installation", "Old units removed, openings repaired, new doors and windows fitted and sealed."),
                ("Finishing", "Architraves, flashing and trims completed, ready for paint."),
            ])]),
        ],
        "cta": "Get a free doors and windows quote",
        "gallery": [40, 24],
        "faqs": ["dw-eco", "heritage", "warranty", "quote"],
    },
    {
        "slug": "plastering", "name": "Plastering",
        "short": "New plaster, patching and decorative finishes for walls and ceilings.",
        "img": "https://images.unsplash.com/photo-1733431772808-82d878e59000?w=1600&q=80&auto=format&fit=crop",
        "meta_title": "Plastering Services Melbourne | Repairs & New Plaster | ALZ Carpentry",
        "meta_desc": "Plaster repairs, new installations and decorative finishes for walls and ceilings across Melbourne. Smooth, durable results. Free quotes.",
        "tagline": "Transforming spaces, one coat at a time",
        "h1": "Plastering Services in Melbourne",
        "intro": "Smooth walls and ceilings make the whole room look finished. Our plasterers handle everything from patching cracks to full new installs and decorative work, for homes and commercial spaces.",
        "points": ["Repairs, patching and crack fixes", "New plasterboard installation", "Cornices and decorative finishes"],
        "body": [
            ("What We Do", [("defs", [
                ("Plaster repairs", "Cracks, holes, water damage and sagging ceilings fixed and blended in."),
                ("New plasterboard", "Walls and ceilings for extensions, renovations and new rooms."),
                ("Cornices and mouldings", "Modern square-set or classic decorative profiles."),
                ("Heritage plaster", "Sympathetic repairs for older homes."),
            ])]),
            ("A Finish That Lasts", [("p", "Good plastering is all in the prep. We set out properly, use quality compounds and take care with joints and corners, so your walls are ready to paint and stay crack-free for years.")]),
            ("Part of a Bigger Project?", [("p", "Because we also handle carpentry, extensions and renovations, your plastering fits straight into the build. No waiting on another trade or chasing schedules.")]),
        ],
        "cta": "Get a free plastering quote",
        "gallery": [32, 26],
        "faqs": ["plaster", "cleanup", "qc", "quote"],
    },
    {
        "slug": "painting", "name": "Painting",
        "short": "Interior and exterior painting for homes and businesses.",
        "img": "https://images.unsplash.com/photo-1511822148790-e7b58ba14c72?w=1600&q=80&auto=format&fit=crop",
        "meta_title": "Painters Melbourne | Interior & Exterior Painting | ALZ Carpentry",
        "meta_desc": "Local Melbourne painters for interior and exterior residential and commercial painting. Thorough prep, quality paints, tidy finish. Free quotes.",
        "tagline": "Your trusted choice for painting excellence",
        "h1": "Local Painters in Melbourne",
        "intro": "A fresh coat of paint changes how a home looks and feels. Our painters handle interior and exterior work for homes, rentals and commercial properties, with the prep work that makes a finish last.",
        "points": ["Interior and exterior painting", "Residential and commercial", "Premium paints, tidy work sites"],
        "body": [
            ("Interior Painting", [("p", "Walls, ceilings, doors, trims and skirting boards. We fill, sand and prime before painting, protect your floors and furniture, and leave clean, sharp lines.")]),
            ("Exterior Painting", [("p", "Melbourne's weather is hard on exterior paint. We wash, scrape, repair and prime surfaces before applying exterior-grade paints that resist peeling, fading and flaking. Weatherboards, fascias, eaves, fences and decks are all covered.")]),
            ("Who We Paint For", [("ul", [
                "Homeowners refreshing or renovating", "Landlords and property managers between tenants", "Agents and vendors preparing for sale",
                "Builders and developers needing a finishing trade", "Shops, offices and commercial spaces",
            ])]),
            ("Carpentry and Painting, One Team", [("p", "Because we're carpenters too, we can repair rotten timber, replace boards and patch plaster before we paint. You don't need to book a separate trade.")]),
        ],
        "cta": "Get a free painting quote",
        "gallery": [11, 5],
        "faqs": ["insured", "cleanup", "budget", "quote"],
    },
    {
        "slug": "verandahs", "name": "Verandahs",
        "short": "Covered outdoor spaces designed to suit your home's style.",
        "img": "services/verandahs.jpg",
        "meta_title": "Verandahs Melbourne | Verandah Carpenters | ALZ Carpentry",
        "meta_desc": "Custom timber and modern verandahs built to suit your home's style and Melbourne's weather. Local, licensed carpenters. Free quotes.",
        "tagline": "Create your perfect outdoor retreat",
        "h1": "Verandah Carpentry in Melbourne",
        "intro": "A verandah adds covered outdoor living and instant street appeal. Whether you want to restore a classic period verandah or add a sleek modern one, we design and build it to suit your home.",
        "points": ["Period and contemporary designs", "Timber and steel options", "Roofing to suit your home"],
        "body": [
            ("Verandah Styles", [("defs", [
                ("Traditional", "Turned posts, decorative brackets and fretwork for Victorian, Edwardian and Federation homes."),
                ("Contemporary", "Clean lines, flat or skillion roofs and minimal detailing."),
                ("Wraparound", "Covered outdoor space along multiple sides of the house."),
            ])]),
            ("Built for Melbourne Weather", [("p", "We use quality, weather-resistant materials and roofing so your verandah holds up through hot summers and wet winters. We can add lighting, ceiling fans and weather screens to make it a true outdoor room.")]),
            ("Restoring an Old Verandah?", [("p", "If your existing verandah is sagging, rotting or missing details, we can repair or rebuild it to match the original character of your home.")]),
        ],
        "cta": "Get a free verandah quote",
        "gallery": [18, 19, 22],
        "faqs": ["heritage", "permits", "warranty", "quote"],
    },
    {
        "slug": "building-restructuring", "name": "Building Restructuring & Wall Removal", "nav": "Wall Removal & Restructuring",
        "short": "Wall removals, layout changes and structural upgrades.",
        "img": "services/building-restructuring.jpg",
        "meta_title": "Wall Removal & Structural Changes Melbourne | ALZ Carpentry",
        "meta_desc": "Load-bearing wall removal, layout changes and structural upgrades for homes and commercial buildings across Melbourne. Safe, compliant work.",
        "tagline": "Precision restructuring for safety and function",
        "h1": "Building Restructuring & Wall Removal in Melbourne",
        "intro": "Want to open up a closed-in floor plan, or fix a structural problem? We handle wall removals, layout changes and structural upgrades for homes and commercial buildings, done safely and to code.",
        "points": ["Load-bearing and non-load-bearing wall removal", "Floor plan reconfiguration", "Structural repairs and reinforcement"],
        "body": [
            ("What We Do", [("defs", [
                ("Open-plan conversions", "Remove walls to join kitchen, living and dining areas."),
                ("Layout changes", "Move or add walls to create new rooms or better flow."),
                ("Structural reinforcement", "Install new beams and supports, and repair sagging or damaged framing."),
                ("Adaptive reuse", "Convert older buildings or spaces to a new purpose."),
                ("Compliance upgrades", "Bring buildings up to current safety and accessibility standards."),
            ])]),
            ("Safety First", [("p", "Structural work needs to be done right. We work with engineers where required, use correctly sized beams and supports, and make sure everything is permitted and compliant before we pull out a single stud.")]),
            ("Residential and Commercial", [("p", "From opening up a family home to reconfiguring an office for better workflow, we plan the work around your space and keep disruption to a minimum.")]),
        ],
        "cta": "Discuss your restructuring project",
        "gallery": [26, 27, 28],
        "faqs": ["permits", "ext-code", "licensed", "quote"],
    },
]

# ---------------------------------------------------------------- Reviews (Google, via Trustindex)
REVIEWS = [
    ("David Jin", "Highly recommend Ali and ALZ Carpentry! Professional, reliable, and excellent workmanship with great attention to detail. Ali is honest, friendly, and takes real pride in his work. A pleasure to deal with. Keep up the great work, Ali!"),
    ("Ahmet Tekeci", "Highly recommend Alz Carpentry! Professional, reliable and great attention to detail. Quality workmanship and a pleasure to deal with."),
    ("Rizan Ramadan", "We recently used ALZ Carpentry for our home renovation in Lalor and couldn’t be happier with the results. Ali and his team were professional, reliable and easy to deal with from start to finish. The quality of the workmanship was excellent, with great attention to detail throughout the renovation. Communication was always clear, the team kept us updated along the way, and they took pride in making sure everything was completed properly and to a high standard. Our home looks completely transformed and the finished result exceeded our expectations. It’s refreshing to deal with a tradesman who is honest, knowledgeable and genuinely cares about the quality of his work. We would highly recommend ALZ Carpentry to anyone looking for quality carpentry or home renovation work. We’ll definitely be using Ali and his team again in the future. Thank you, ALZ Carpentry, for an amazing job!"),
    ("Jodie Peel", "We’re so grateful to Ali from ALZ Carpentry for the beautiful work he did on our ceiling. He was punctual, respectful, and explained everything clearly. The repair is flawless, and he left everything tidy. It’s rare to find someone who cares this much about their work. Absolutely five stars."),
    ("Khodar Assaad", "I had a great experience with ALZ Carpentry. The workmanship was excellent and the attention to detail really stood out. Everything was done professionally, on time, and the communication throughout the job was clear and easy. The final result looked amazing and you can tell they take pride in their work. I’d definitely recommend ALZ Carpentry to anyone looking for reliable and high-quality carpentry services."),
    ("Hussein Zelif", "Highly recommend ALZ Carpentry. They did an amazing job on my house renovation with great attention to detail and professional workmanship. Reliable, friendly, and the final result looked perfect."),
    ("Safar Sami", "I’m really happy with the carpentry work that was completed by ALZ Carpentry. The craftsmanship is excellent, and the attention to detail really shows in the final result. Everything was done neatly, on time, and exactly as discussed."),
    ("Lyndon T", "Al did a great job replacing my rotted post in my house eaves. Thanks Al for the help."),
    ("a0tv", "Top quality work, very professional and reliable. Highly recommended Ali and his team."),
    ("Shadi Khalil", "Awesome crew. Honest, reliable and a heart of gold."),
    ("Yusef Sarary", "Great job on my house, really happy with the results. Definitely recommend."),
    ("Naomi Soumaya", "What really stood out to me was Ali's exceptional attention to detail. Whether it was the perfect alignment of shelves, the smoothness of the finish, or the way everything was perfectly measured and installed, it was clear that he truly cares about the quality of his work. Ali was respectful of my home, always keeping the work area tidy and cleaning up thoroughly at the end of each day."),
    ("Hisham Al Souss", "I recently had an extension built by ALZ Carpentry, and I am very happy with the results. From the initial design to the final finishing touches, everything was handled professionally and efficiently."),
    ("Vimukthi Liyanaarachchi", "Superb service by Ali. The job was done perfectly. Very easy dealing with him as well. His follow-ups are amazing and he always makes sure to communicate diligently."),
    ("Zak Chehade", "Lovely service, fast and efficient. Done a great job on my house renovation, very satisfied!"),
    ("Md Sourov Hossain", "Really pleased with the service from ALZ Carpentry, who replaced our carport. Quote came within a week as promised and really happy with the result. Thanks!"),
    ("Pro Landscaping Services & Designs", "ALZ Carpentry is one of the best in business. Reliable, punctual and very professional. I highly recommend them."),
    ("Rohallah Masoomi", "I recently had the pleasure of working with ALZ Carpentry, and I couldn't be more satisfied with the results. From start to finish, the team demonstrated exceptional craftsmanship and professionalism."),
    ("Rory Karafilaj", "Very satisfied with the end result and quote. Professional job from beginning to end. I totally recommend them."),
    ("Ali Ibrahim", "I use Ali for all my jobs, always professional and on time. And by far the best price!"),
]
TESTIMONIAL = ("Gin Fleming", "Ali, Dylan and the guys have been great. I had the weatherboard and windows replaced at my house. They were always on time, friendly, and hard workers. I would recommend them for people looking to renovate or do a home extension.")

# ---------------------------------------------------------------- FAQs (24)
FAQ_GROUPS = [
    ("Decks & Outdoor", [
        ("deck-materials", "What materials do you use for decking?", "We build custom decks in hardwood timber, composite and PVC. Each has a different look, cost and level of upkeep, and we'll walk you through the options at your consultation."),
        ("deck-custom", "Can you design and build custom decks?", "Yes. Every deck we build is designed around your space, your block and how you want to use it, from small courtyard decks to multi-level entertaining areas."),
        ("deck-maint", "Do you provide deck maintenance?", "Our focus is building new decks, but we give every client practical advice on cleaning, oiling and sealing, and we're always happy to answer questions after the job."),
    ]),
    ("Extensions & Renovations", [
        ("ext-time", "How long does a home extension take?", "It depends on the size and complexity of the extension. We give you a realistic timeline at the consultation and keep you updated as the build progresses."),
        ("ext-code", "Are your extensions compliant with local building codes?", "Yes. All of our work meets Victorian building regulations and the relevant permits and inspections."),
        ("permits", "Can you help with building permits?", "Yes. We guide you through the permits and approvals your project needs and work with building surveyors and engineers where required."),
        ("design", "Do you offer design services?", "We're a construction-focused team. For projects that need drawings, we can refer you to designers and architects we trust and work with them through the build."),
        ("budget", "Can you work to a budget?", "Yes. Tell us what you'd like to spend and we'll recommend materials and approaches that get the most out of it, with no surprises later."),
    ]),
    ("Bathrooms, Plaster & Interiors", [
        ("waterproof", "Do you include waterproofing in bathroom and laundry renovations?", "Yes. Waterproofing is included in every bathroom and laundry renovation and is done to Australian Standards."),
        ("bath-process", "What's the process for a bathroom or laundry renovation?", "Consultation, design options, strip-out, plumbing and electrical, waterproofing, then tiling, fixtures and finishing, followed by a full clean before handover."),
        ("plaster", "What plastering services do you offer?", "Plaster repairs, new plasterboard installation, cornices and decorative finishes for walls and ceilings."),
        ("cabinetry", "Do you build custom cabinetry and shelving?", "Yes. We build bespoke cabinetry, shelving, wardrobes and storage to suit your space."),
    ]),
    ("Flooring, Doors & Windows", [
        ("floor-types", "What types of timber flooring do you install?", "Solid hardwood, engineered timber and laminate."),
        ("floor-time", "How long does timber flooring installation take?", "Most rooms take a few days. It depends on the area, the type of flooring and any subfloor preparation. We'll give you an estimate at your consultation."),
        ("dw-eco", "Do you offer energy-efficient doors and windows?", "Yes. We can supply and install energy-efficient options, including double glazing, that help keep your home warmer in winter and cooler in summer."),
        ("heritage", "Can you work on heritage homes?", "Yes. We replace doors, windows, weatherboards and verandah details in a way that respects the character of period homes."),
    ]),
    ("About Working With Us", [
        ("licensed", "Are your carpenters licensed and experienced?", "Yes. Our team is licensed and has 14 years of experience across carpentry, extensions and renovations."),
        ("insured", "Are you insured?", "Yes, we're fully insured on every job."),
        ("warranty", "Do you offer a warranty?", "Yes. All of our work is backed by a workmanship warranty."),
        ("qc", "How do you ensure quality on every job?", "Ali oversees every stage of the project personally, checking set-out, framing and finishes as the work goes, so problems are caught before they're covered up."),
        ("cleanup", "Do you clean up after the job?", "Yes. We keep the site tidy while we work and leave it clean at the end of every day and at handover."),
        ("references", "Can you provide references from past clients?", "Yes, on request. You can also read our Google reviews and see our project gallery."),
        ("areas", "What areas do you service?", "We're based in Greensborough and work across Melbourne's north and north-east, plus the wider north and east. Projects outside these areas are considered case by case."),
        ("quote", "How do I get a quote?", "Call Ali on 0403 302 608, email alzcarpentry187@gmail.com or fill in the quote form on this site. Quotes are free."),
    ]),
]
# Home page shows the seven questions from the original homepage
HOME_FAQ_ITEMS = [
    ("h-decking", "What types of decking do you offer?", "We build custom decks in hardwood timber, composite and PVC, often paired with a pergola. We'll talk you through the look, cost and upkeep of each so you can choose what suits your budget and lifestyle."),
    ("h-size", "Can you handle both small and large renovation projects?", "Yes. We take on everything from repairs and single-room updates to whole-home renovations and extensions, with one team and one point of contact from start to finish."),
    ("h-custom", "Do you provide custom carpentry solutions?", "Yes. From framing and fix-out to bespoke cabinetry, shelving, built-in robes, screens and gates, we build to suit your space and the way you use it."),
    ("h-ext-process", "What is the process for getting a home extension?", "We start with a site visit and consultation, then give you a clear scope, timeline and fixed quote. We guide you through permits and approvals, build the extension with one team, and finish with a final inspection and walkthrough."),
    ("h-floor-quality", "How do you ensure the quality of your timber flooring installations?", "A great floor starts underneath. We check and level the subfloor, choose the right underlay and fixing method, and allow for expansion so your floor stays flat and quiet for years."),
    ("h-design", "Can you assist with the design phase of my renovation project?", "Yes. We'll help you plan layouts, materials and finishes. For projects that need drawings, we can refer you to designers and architects we trust and work with them through the build."),
    ("h-deck-time", "How long does a typical decking installation take?", "It depends on the size and design of the deck, the materials and the site. We'll give you a realistic timeline with your quote and keep you updated as the build progresses."),
]
HOME_FAQS = [k for k, _, _ in HOME_FAQ_ITEMS]

# ---------------------------------------------------------------- Service areas
AREAS_PRIMARY = ["Greensborough", "Eltham", "Diamond Creek", "Watsonia", "Bundoora", "Montmorency", "Rosanna",
                 "Macleod", "Reservoir", "Preston", "Doncaster", "Templestowe", "Lower Plenty"]
AREAS_SECONDARY = ["Northcote", "Thornbury", "Box Hill", "Ringwood", "Epping", "South Morang"]
AREAS_ALSO = ["Watsonia North", "Briar Hill", "Yallambie", "Viewbank", "Eltham North", "Plenty", "Bulleen",
              "Doncaster East", "Warrandyte", "Mitcham", "Vermont", "Croydon", "Lilydale", "Montrose", "Doreen",
              "Lalor", "Thomastown", "Fawkner", "Coburg", "Brunswick", "Campbellfield"]

# ---------------------------------------------------------------- Gallery (project photos from Drive /04-Project-Gallery)
GALLERY_CATS = {
    "decks": "Decks & Pergolas",
    "extensions": "Extensions & Framing",
    "renovations": "Renovations",
    "exteriors": "Weatherboards & Exteriors",
    "carports": "Carports & Verandahs",
    "carpentry": "Gates & Screens",
}
GALLERY = {
    1: ("decks", "Side path and pergola walkway, before and after"),
    2: ("exteriors", "Weatherboard repairs, before and after"),
    3: ("exteriors", "Weatherboard replacement, before and after"),
    5: ("exteriors", "Exterior weatherboard refresh, before and after"),
    6: ("decks", "Courtyard deck and pergola, before and after"),
    7: ("carpentry", "Timber side gate and screen"),
    8: ("carpentry", "Hardwood slat gate"),
    9: ("carpentry", "Timber screen and gate install"),
    10: ("carpentry", "Side-access gate, before and after"),
    11: ("exteriors", "Brick and weatherboard facade, before and after"),
    12: ("decks", "Pergola walkway along the side of the house"),
    13: ("decks", "Raised deck with balustrade"),
    14: ("renovations", "Ceiling repair, before and after"),
    15: ("decks", "Merbau deck under a pergola"),
    16: ("decks", "Deck restoration, before and after"),
    17: ("decks", "Courtyard deck, before and after"),
    18: ("carports", "Carport with lattice screening"),
    19: ("carports", "Carport and entry steps"),
    20: ("carports", "Lattice enclosure and door"),
    21: ("carports", "Timber lattice enclosure"),
    22: ("carports", "Entry steps and lattice, before and after"),
    23: ("renovations", "Interior doorway and flooring"),
    24: ("renovations", "Bedroom renovation, before and after"),
    25: ("renovations", "Kitchen fit-out"),
    26: ("extensions", "Wall framing during a renovation"),
    27: ("extensions", "Extension framing and subfloor"),
    28: ("extensions", "Roof framing for an extension"),
    29: ("extensions", "Extension frame and roof structure"),
    30: ("extensions", "Framing stage of a home extension"),
    31: ("carpentry", "Building a timber screen"),
    32: ("renovations", "New internal wall and doorway"),
    33: ("decks", "New timber deck off the living area"),
    35: ("extensions", "Floor framing on site"),
    36: ("decks", "Pergola framing on a brick home"),
    37: ("extensions", "Fixing work on site"),
    38: ("extensions", "Roof trusses going up"),
    39: ("extensions", "Roof truss framing"),
    40: ("renovations", "Barn-style sliding door"),
}

# ---------------------------------------------------------------- Strategy-driven content
TAGLINE = "Building Better Homes"
POSITIONING = "Quality Carpentry, Home Extensions & Renovations Across Melbourne's North and North-East"

# The five things customers worry about when hiring a builder, and how ALZ answers each one.
PROMISES = [
    ("Poor workmanship", "Craftsmanship you can see",
     "Licensed carpenters, quality materials and a workmanship warranty on every job. If something isn't right, we come back and fix it."),
    ("Unexpected costs", "A fixed, written quote",
     "You get a clear scope and price before we start. If anything needs to change, we talk to you first. No surprise invoices."),
    ("Project delays", "Realistic timelines",
     "We give you an honest schedule up front, plan the trades in the right order, and tell you early if the weather or council moves anything."),
    ("Unreliable contractors", "We turn up when we say",
     f"{14} years of carpentry in Melbourne's north-east, and most of our new work comes from referrals. Our reputation lives in your street."),
    ("Poor communication", "One point of contact: Ali",
     "You deal with Ali from the first visit to handover. Calls get returned, and you always know what's happening next."),
]

# Who ALZ works with (from the target audience brief), with the services that matter to each.
AUDIENCES = [
    ("Established homeowners", "Extend, renovate or finally fix what's been bugging you for years. We help you love the home you're already in.",
     ["home-extensions", "house-renovations", "bathroom-laundry-renovations"]),
    ("Growing families", "Another bedroom, an open-plan living area or a second storey, without the cost and upheaval of moving.",
     ["home-extensions", "building-restructuring", "house-renovations"]),
    ("Outdoor entertainers", "Decks, pergolas and verandahs built for Melbourne summers and long weekends with friends.",
     ["decks-pergolas", "verandahs", "timber-restoration"]),
    ("Property investors", "Repairs, refreshes and upgrades that protect your asset and help it rent or sell for more.",
     ["weatherboards-fascia", "painting", "timber-flooring"]),
    ("Builders & contractors", "Reliable carpentry crew for framing, lock-up and fix-out. We read the plans and keep your schedule on track.",
     ["carpentry", "building-restructuring", "doors-windows"]),
]

# Licensing / insurance / warranty block. Add the licence number when Ali confirms it and it will appear on the site.
CREDENTIALS = {
    "licence_no": "",   # e.g. "DB-U 12345" — shown on the site when filled in
}

# Home page service cards (12), in the client's order with the original site's taglines.
# (title, tagline, service slug the card links to, image under assets/img/)
HOME_CARDS = [
    ("Decks & Pergolas", "Custom timber and composite outdoor areas built for Melbourne weather.", "decks-pergolas", "services/decks-pergolas.jpg"),
    ("Home Extensions", "Single and double-storey additions that blend with your existing home.", "home-extensions", "https://images.unsplash.com/photo-1572534382964-664044795b84?w=1600&q=80&auto=format&fit=crop"),
    ("House Renovations", "Kitchens, living areas and whole-home makeovers.", "house-renovations", "services/house-renovations.jpg"),
    ("Bathroom & Laundry Renovations", "Waterproofed, practical spaces you'll enjoy using.", "bathroom-laundry-renovations", "services/bathroom-laundry.jpg"),
    ("Timber Flooring", "Hardwood, engineered and laminate floors, installed and refinished.", "timber-flooring", "services/timber-flooring.jpg"),
    ("Weatherboards & Fascia", "Replacements that protect your home and lift its street appeal.", "exterior-carpentry#weatherboards-fascia", "services/weatherboards-fascia.jpg"),
    ("Timber Restoration", "Repairs and refinishing for weathered or rotting timber.", "exterior-carpentry#timber-restoration", "https://images.unsplash.com/photo-1788399629860-042a6c4a0ff6?w=1600&q=80&auto=format&fit=crop"),
    ("Plastering", "New plaster, patching and decorative finishes for walls and ceilings.", "interior-improvements#plastering", "https://images.unsplash.com/photo-1733431772808-82d878e59000?w=1600&q=80&auto=format&fit=crop"),
    ("Painting", "Interior and exterior painting for homes and businesses.", "interior-improvements#painting", "https://images.unsplash.com/photo-1511822148790-e7b58ba14c72?w=1600&q=80&auto=format&fit=crop"),
    ("Building Restructuring", "Wall removals, layout changes and structural upgrades.", "interior-improvements#building-restructuring", "services/building-restructuring.jpg"),
    ("Verandahs", "Covered outdoor spaces designed to suit your home's style.", "exterior-carpentry#verandahs", "services/verandahs.jpg"),
    ("Doors & Windows", "Energy-efficient replacements, including for heritage homes.", "exterior-carpentry#doors-windows", "https://images.unsplash.com/photo-1506636366880-b083d2cb2f34?w=1600&q=80&auto=format&fit=crop"),
]

# Before/after photos grouped by layout (used to order the photo grids)
BA_HORIZONTAL = [1, 2, 3, 5, 14, 24]    # before and after side by side
BA_VERTICAL = [6, 10, 11, 16, 17, 22]   # before and after stacked top/bottom


# ---------------------------------------------------------------- Grouped service pages
# Exterior Carpentry and Interior Improvements combine several smaller services on one page each.
# The child services' copy (in SERVICES above) becomes a section on the group page, and their old
# URLs forward to the matching section.
SERVICE_GROUPS = [
    {
        "slug": "exterior-carpentry", "name": "Exterior Carpentry",
        "children": ["weatherboards-fascia", "timber-restoration", "verandahs", "doors-windows"],
        "short": "Weatherboards, fascias, timber restoration, verandahs, doors and windows.",
        "img": "services/weatherboards-fascia.jpg",
        "meta_title": "Exterior Carpentry Melbourne | Weatherboards, Verandahs, Doors & Windows | ALZ Carpentry",
        "meta_desc": "Weatherboard and fascia replacement, timber restoration, verandahs, and door and window replacement across Melbourne's north and north-east. Free quotes.",
        "tagline": "Protect and lift the outside of your home",
        "h1": "Exterior Carpentry in Melbourne",
        "intro": "Your home's exterior takes the brunt of Melbourne's weather. We replace, repair and build the timber outside your home properly, so it keeps the weather out and looks good from the street.",
        "points": ["Weatherboard and fascia replacement", "Timber restoration and rot repairs", "Verandahs, doors and windows"],
        "cta": "Get a free exterior carpentry quote",
        "gallery": [2, 3, 11, 5, 18, 22],
        "faqs": ["heritage", "insured", "warranty", "quote"],
    },
    {
        "slug": "interior-improvements", "name": "Interior Improvements",
        "children": ["plastering", "painting", "building-restructuring"],
        "short": "Plastering, painting, wall removal and layout changes.",
        "img": "https://images.unsplash.com/photo-1575517112311-c371a9d614a8?w=1600&q=80&auto=format&fit=crop",
        "meta_title": "Interior Improvements Melbourne | Plastering, Painting & Wall Removal | ALZ Carpentry",
        "meta_desc": "Plastering, interior and exterior painting, wall removal and layout changes across Melbourne's north and north-east. One team, tidy work, free quotes.",
        "tagline": "Better rooms, without the runaround",
        "h1": "Interior Improvements in Melbourne",
        "intro": "From patching and painting to opening up a closed-in floor plan, we handle the inside work that makes a home feel new, with one team and no chasing separate trades.",
        "points": ["Plaster repairs and new plasterboard", "Interior and exterior painting", "Wall removal and layout changes"],
        "cta": "Get a free interior improvements quote",
        "gallery": [32, 26, 24, 23, 25, 40],
        "faqs": ["plaster", "cabinetry", "cleanup", "quote"],
    },
]

# The four most persuasive reviews, shown on the home page and service pages.
TOP_REVIEWS = ["Rizan Ramadan", "Jodie Peel", "Naomi Soumaya", "Khodar Assaad"]
