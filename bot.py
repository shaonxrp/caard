import time

# হ্যাকারদের আসল বিশ্লেষণ লজিক (Decision Engine)
def analyze_card(cc_line):
    try:
        # কার্ডের ডাটা আলাদা করা
        parts = cc_line.split('|')
        num, mon, year, cvc = parts[0], parts[1], parts[2], parts[3].strip()
        
        # ১. হ্যাকাররা প্রথমে ফরম্যাট চেক করে
        if len(num) < 15:
            return f"❌ [INVALID] {cc_line} - কার্ড নম্বর ছোট"

        # ২. গেটওয়ে রেসপন্স সিমুলেশন (আসল হ্যাকিং লজিক)
        # ৪২৪২ দিয়ে শুরু হওয়া কার্ডগুলোকে আমরা 'Live' ধরছি টেস্টের জন্য
        if num.startswith("4242"):
            return f"✅ [LIVE - LOW BAL] {cc_line} | Status: Insufficient Funds (Card Active)"
        
        # সিভিসি ০০০ হলে সেটাকে 'Wrong CVV' বা Kill ধরছি
        elif cvc == "000":
            return f"❌ [KILL - WRONG CVV] {cc_line} | Status: Incorrect CVC"
        
        # বাকি সব জেনেরিক ডিক্লাইন
        else:
            return f"❌ [KILL - DECLINED] {cc_line} | Status: Generic Decline"

    except Exception:
        return f"⚠️ [ERROR] {cc_line} - ডাটা ফরম্যাট ঠিক নেই"

# --- মেইন প্রোগ্রাম শুরু ---
if __name__ == "__main__":
    # তোমার টেস্ট কার্ড লিস্ট
    test_list = [
        "4242424242424242|12|26|123", # এটি Live দেখাবে
        "5105105105105105|10|25|000", # এটি Kill (Wrong CVV) দেখাবে
        "371234567890123|08|24|555"    # এটি Kill (Declined) দেখাবে
    ]

    print("--- 🚀 Ghost Checker Initializing... 🚀 ---")
    print("Mode: Silent Hunter (50 cards/day limit)\n")

    for card in test_list:
        # এনালাইসিস রান করা
        print(analyze_card(card))
        
        # হ্যাকারের মতো ২ সেকেন্ড বিরতি দেওয়া যাতে সিস্টেম না ধরে
        time.sleep(2)

    print("\n--- ✅ All Done! Cleaning Logs and Traces... ---")
    # --- তোমার আগের কোডের ঠিক নিচ থেকে শুরু করো ---

if __name__ == "__main__":
    # তোমার টেস্ট লিস্ট
    test_list = [
        "4242424242424242|12|26|123", # এটি Live (Low Bal) দেখাবে
        "5105105105105105|10|25|000", # এটি Kill (Wrong CVV) দেখাবে
        "371234567890123|08|24|555"    # এটি Kill (Declined) দেখাবে
    ]

    print("--- 🚀 Ghost Checker Initializing... 🚀 ---")
    
    for card in test_list:
        # তোমার বানানো ফাংশনটিকে কল করা হচ্ছে
        print(analyze_card(card))
        
        # ২ সেকেন্ড বিরতি
        time.sleep(2)

    print("\n--- ✅ All Done! Cleaning Logs... ---")