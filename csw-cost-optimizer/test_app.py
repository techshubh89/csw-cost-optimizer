#!/usr/bin/env python3
"""
Test script for CSW Cost Optimizer Dashboard
This script tests the core calculation functions to ensure they work correctly.
"""

import sys
import os

# Add the current directory to the path so we can import from app.py
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_calculate_costs():
    """Test the calculate_costs function with sample data"""
    
    # Import the function from app.py
    from app import calculate_costs
    
    # Test parameters
    mc = 1000000
    mc_pf = 200000
    uc = 908891369
    uc_pf = 1685067563
    marketing_price = 0.80
    utility_price = 0.12
    mc_csw_fee = 0.00
    uc_csw_fee = 0.00
    marketing_csw_pct = 50
    utility_csw_pct = 50
    
    # Calculate results
    results = calculate_costs(mc, mc_pf, uc, uc_pf, marketing_price, utility_price,
                            mc_csw_fee, uc_csw_fee, marketing_csw_pct, utility_csw_pct)
    
    # Print test results
    print("🧪 Testing CSW Cost Optimizer Calculations")
    print("=" * 50)
    
    print(f"Input Parameters:")
    print(f"  MC: {mc:,}")
    print(f"  MC_PF: {mc_pf:,}")
    print(f"  UC: {uc:,}")
    print(f"  UC_PF: {uc_pf:,}")
    print(f"  Marketing Price: ₹{marketing_price}")
    print(f"  Utility Price: ₹{utility_price}")
    print(f"  MC CSW Fee: ₹{mc_csw_fee}")
    print(f"  UC CSW Fee: ₹{uc_csw_fee}")
    print(f"  Marketing CSW %: {marketing_csw_pct}%")
    print(f"  Utility CSW %: {utility_csw_pct}%")
    print()
    
    print("📊 Results:")
    print(f"  CBP Total Cost: ₹{results['cbp']['total_cost']:,.2f}")
    print(f"  PMP (No CSW) Total Cost: ₹{results['pmp_no_csw']['total_cost']:,.2f}")
    print(f"  PMP (With CSW) Total Cost: ₹{results['pmp_with_csw']['total_cost']:,.2f}")
    print()
    
    # Calculate savings
    pmp_savings = results['pmp_no_csw']['total_cost'] - results['pmp_with_csw']['total_cost']
    pmp_savings_pct = (pmp_savings / results['pmp_no_csw']['total_cost']) * 100
    
    print("💡 Savings Analysis:")
    print(f"  PMP (No CSW) vs PMP (With CSW) Savings: ₹{pmp_savings:,.2f}")
    print(f"  Percentage Reduction: {pmp_savings_pct:.2f}%")
    print()
    
    print("📦 Volume Analysis:")
    print(f"  Marketing CSW Volume: {results['volumes']['marketing_csw_volume']:,.0f}")
    print(f"  Utility CSW Volume: {results['volumes']['utility_csw_volume']:,.0f}")
    print()
    
    # Verify calculations
    expected_marketing_csw_volume = mc_pf * (marketing_csw_pct / 100)
    expected_utility_csw_volume = uc_pf * (utility_csw_pct / 100)
    
    assert abs(results['volumes']['marketing_csw_volume'] - expected_marketing_csw_volume) < 0.01, "Marketing CSW volume calculation error"
    assert abs(results['volumes']['utility_csw_volume'] - expected_utility_csw_volume) < 0.01, "Utility CSW volume calculation error"
    
    print("✅ All tests passed!")
    print("🚀 Ready to run: streamlit run app.py")

if __name__ == "__main__":
    test_calculate_costs() 