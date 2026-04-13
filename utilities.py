from scripts.utilities import calculate_risk_score

# Test Case 1: Default values (should be low risk)
risk1 = calculate_risk_score(50, 7, 5, 8000, 70, 8, 2, 30)
print(f"Test 1 - Default Healthy Values:")
print(f"  Age=50, Sleep=7h, Screen=5h, Steps=8k, HR=70, Work=8h, Caffeine=2mg, Exercise=30m")
print(f"  Risk Score: {risk1:.2f}/10")
print(f"  Stress Level: ", end="")
if risk1 < 3:
    print("No Stress ✅\n")
elif risk1 <= 5:
    print("Low Stress\n")
elif risk1 < 7:
    print("High Stress\n")
else:
    print("Extreme Stress\n")

# Test Case 2: Poor parameters (should be high risk)
risk2 = calculate_risk_score(45, 4, 12, 2000, 110, 14, 8, 5)
print(f"Test 2 - Unhealthy Values:")
print(f"  Age=45, Sleep=4h, Screen=12h, Steps=2k, HR=110, Work=14h, Caffeine=8mg, Exercise=5m")
print(f"  Risk Score: {risk2:.2f}/10")
print(f"  Stress Level: ", end="")
if risk2 < 3:
    print("No Stress\n")
elif risk2 <= 5:
    print("Low Stress\n")
elif risk2 < 7:
    print("High Stress\n")
else:
    print("Extreme Stress ✅\n")

# Test Case 3: Moderate issues (should be moderate risk)
risk3 = calculate_risk_score(50, 6, 8, 5000, 85, 10, 3, 20)
print(f"Test 3 - Moderate Issues:")
print(f"  Age=50, Sleep=6h, Screen=8h, Steps=5k, HR=85, Work=10h, Caffeine=3mg, Exercise=20m")
print(f"  Risk Score: {risk3:.2f}/10")
print(f"  Stress Level: ", end="")
if risk3 < 3:
    print("No Stress\n")
elif risk3 <= 5:
    print("Low Stress ✅\n")
elif risk3 < 7:
    print("High Stress\n")
else:
    print("Extreme Stress\n")
