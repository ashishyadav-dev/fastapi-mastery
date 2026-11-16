# List of recognized Tier 1 and Tier 2 Colleges
# If a college is not found in either list, it automatically defaults to Tier 3.

TIER_1_KEYWORDS = [
    "iit", "indian institute of technology",
    "bits pilani", "bits goa", "bits hyderabad",
    "iiit hyderabad", "iiit bangalore", "iiit delhi",
    "nit trichy", "nit surathkal", "nit warangal", "nit rourkela",
    "dtu", "delhi technological university", "nsut", "jadavpur university"
]

TIER_2_KEYWORDS = [
    "vit", "vellore institute of technology",
    "thapar",
    "manipal", "mit manipal",
    "srm",
    "rvce", "rv college of engineering",
    "bms college", "msrit", "ramaiah",
    "nit calicut", "nit kurukshetra", "nit silchar", "nit durgapur",
    "iiit allahabad", "iiit gwalior", "iiit jabalpur",
    "pec chandigarh", "coep pune", "vjti mumbai"
]

def get_college_tier(college_name: str) -> int:
    """
    Given a college name:
    - Returns 1 if matched with Tier 1
    - Returns 2 if matched with Tier 2
    - Returns 3 for all other/unrecognized colleges (Tier 3)
    """
    clean_name = college_name.strip().lower()
    
    for kw in TIER_1_KEYWORDS:
        if kw in clean_name:
            return 1
            
    for kw in TIER_2_KEYWORDS:
        if kw in clean_name:
            return 2
            
    return 3
