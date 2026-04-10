import math

# ১. মেইন ফাংশন: যা সিগন্যাল ক্যালকুলেট করবে
def calculate_jala_burner(highs, lows, closes, volumes):
    """
    Yasin's Jala-Burner AI Logic
    এটি বর্তমান মার্কেটের হাই, লো এবং ক্লোজ প্রাইস দেখে বাই বা সেল সিগন্যাল দেয়।
    """
    
    # সেটিংস
    sensitivity = 2  # স্যাম্পল ডেটা কম বলে সেনসিটিভিটি কমিয়ে ২ করা হয়েছে (এমনিতে ৯ থাকে)
    rr_ratio = 3.0   # রিস্ক রিওয়ার্ড রেশিও
    
    # বর্তমান ক্যান্ডেলের ডেটা
    current_close = closes[-1]
    current_high = highs[-1]
    current_low = lows[-1]
    
    # ২. সাম্প্রতিক হাই এবং লো নির্ধারণ করা
    # আমরা লিস্টের শেষ থেকে 'sensitivity' সংখ্যক ক্যান্ডেল চেক করছি
    highest_recent = max(highs[-sensitivity:])
    lowest_recent = min(lows[-sensitivity:])
    
    print("--- Market Analysis ---")
    print(f"Current Price: {current_close}")
    print(f"Recent High: {highest_recent}")
    print(f"Recent Low: {lowest_recent}")
    print("-----------------------")

    # ৩. সিগন্যাল লজিক (Jala-Burner Logic)
    is_buy = current_low <= lowest_recent
    is_sell = current_high >= highest_recent
    
    # ৪. আউটপুট জেনারেট করা
    if is_buy:
        # স্টপ লস এবং টেক প্রফিট ক্যালকুলেশন
        sl = current_low * 0.998 # ০.২% নিচে স্টপ লস (উদাহরণ)
        risk = abs(current_close - sl)
        tp = current_close + (risk * rr_ratio)
        
        print(f"🚀 AI BUY NOW")
        print(f"✅ Entry: {current_close:.5f}")
        print(f"🔴 Stop Loss: {sl:.5f}")
        print(f"🎯 Take Profit: {tp:.5f}")
        
    elif is_sell:
        sl = current_high * 1.002 # ০.২% উপরে স্টপ লস
        risk = abs(current_close - sl)
        tp = current_close - (risk * rr_ratio)
        
        print(f"🔥 AI SELL NOW")
        print(f"✅ Entry: {current_close:.5f}")
        print(f"🔴 Stop Loss: {sl:.5f}")
        print(f"🎯 Take Profit: {tp:.5f}")
    else:
        print("⏳ Waiting for Jala-Burner Signal...")

# --- রান করার জন্য ইনপুট ডেটা ---
# এখানে আপনি আপনার রিয়েল টাইম বা ডামি ডেটা দিতে পারেন
# মনে রাখবেন: অন্তত 'sensitivity' পিরিয়ডের সমান ডেটা লিস্টে থাকতে হবে।

h = [1.0850, 1.0860, 1.0855, 1.0870] # হাই প্রাইস লিস্ট
l = [1.0840, 1.0845, 1.0835, 1.0865] # লো প্রাইস লিস্ট
c = [1.0845, 1.0855, 1.0840, 1.0868] # ক্লোজ প্রাইস লিস্ট
v = [1000, 1100, 1200, 1300]         # ভলিউম লিস্ট

# ফাংশনটি কল করা
if __name__ == "__main__":
    calculate_jala_burner(h, l, c, v)
