import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np

# Page configuration
st.set_page_config(
    page_title="CSW Cost Optimizer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .savings-positive {
        color: #28a745;
        font-weight: bold;
    }
    .savings-negative {
        color: #dc3545;
        font-weight: bold;
    }
    .stSlider > div > div > div > div {
        background-color: #1f77b4;
    }
</style>
""", unsafe_allow_html=True)

def calculate_costs(mc, mc_pf, uc, uc_pf, marketing_price, utility_price, 
                   mc_csw_fee, uc_csw_fee, marketing_csw_pct, utility_csw_pct):
    """
    Calculate costs for different pricing models
    """
    # Volume routed via CSW
    marketing_csw_volume = mc_pf * (marketing_csw_pct / 100)
    utility_csw_volume = uc_pf * (utility_csw_pct / 100)
    
    # Non-CSW volumes
    marketing_non_csw_volume = mc_pf - marketing_csw_volume
    utility_non_csw_volume = uc_pf - utility_csw_volume
    
    # CBP Costs (PF not billed)
    cbp_marketing_cost = mc * marketing_price
    cbp_utility_cost = uc * utility_price
    cbp_total_cost = cbp_marketing_cost + cbp_utility_cost
    
    # PMP Costs (No CSW)
    pmp_no_csw_marketing_cost = (mc + mc_pf) * marketing_price
    pmp_no_csw_utility_cost = (uc + uc_pf) * utility_price
    pmp_no_csw_total_cost = pmp_no_csw_marketing_cost + pmp_no_csw_utility_cost
    
    # PMP Costs (With CSW)
    pmp_with_csw_marketing_cost = (mc * marketing_price + 
                                  marketing_non_csw_volume * marketing_price + 
                                  marketing_csw_volume * mc_csw_fee)
    pmp_with_csw_utility_cost = (uc * utility_price + 
                                utility_non_csw_volume * utility_price + 
                                utility_csw_volume * uc_csw_fee)
    pmp_with_csw_total_cost = pmp_with_csw_marketing_cost + pmp_with_csw_utility_cost
    
    # Total messages for effective cost calculation
    total_messages = mc + mc_pf + uc + uc_pf
    
    return {
        'cbp': {
            'marketing_cost': cbp_marketing_cost,
            'utility_cost': cbp_utility_cost,
            'total_cost': cbp_total_cost,
            'effective_cost_per_msg': cbp_total_cost / total_messages
        },
        'pmp_no_csw': {
            'marketing_cost': pmp_no_csw_marketing_cost,
            'utility_cost': pmp_no_csw_utility_cost,
            'total_cost': pmp_no_csw_total_cost,
            'effective_cost_per_msg': pmp_no_csw_total_cost / total_messages
        },
        'pmp_with_csw': {
            'marketing_cost': pmp_with_csw_marketing_cost,
            'utility_cost': pmp_with_csw_utility_cost,
            'total_cost': pmp_with_csw_total_cost,
            'effective_cost_per_msg': pmp_with_csw_total_cost / total_messages
        },
        'volumes': {
            'marketing_csw_volume': marketing_csw_volume,
            'utility_csw_volume': utility_csw_volume,
            'marketing_non_csw_volume': marketing_non_csw_volume,
            'utility_non_csw_volume': utility_non_csw_volume
        }
    }

def format_currency(amount):
    """Format amount as Indian Rupees"""
    return f"₹{amount:,.2f}"

def format_percentage(amount):
    """Format amount as percentage"""
    return f"{amount:.2f}%"

def main():
    # Header
    st.markdown('<h1 class="main-header">📊 CSW Cost Optimization Dashboard</h1>', unsafe_allow_html=True)
    
    # Sidebar for inputs
    with st.sidebar:
        st.header("📋 Input Parameters")
        
        st.subheader("Message Volume Inputs")
        mc = st.number_input("MC (Marketing first sends)", value=1000000, step=100000, format="%d")
        mc_pf = st.number_input("MC_PF (Marketing repeat in 24h)", value=200000, step=10000, format="%d")
        uc = st.number_input("UC (Utility first sends)", value=908891369, step=1000000, format="%d")
        uc_pf = st.number_input("UC_PF (Utility repeat in 24h)", value=1685067563, step=1000000, format="%d")
        
        st.subheader("Pricing Inputs")
        marketing_price = st.number_input("Meta Price - Marketing (PMP) - ₹", value=0.80, step=0.01, format="%.2f")
        utility_price = st.number_input("Meta Price - Utility (PMP) - ₹", value=0.12, step=0.01, format="%.2f")
        
        # Gupshup CSW Fee Options
        st.subheader("Gupshup CSW Fee Options")
        csw_fee_option = st.selectbox(
            "Select CSW Fee Type",
            ["UC Only", "MC Only", "Mix (UC + MC)"],
            help="Choose which message types to apply Gupshup CSW fee to"
        )
        
        if csw_fee_option == "UC Only":
            uc_csw_fee = st.number_input("Gupshup CSW Fee for UC - ₹", value=0.00, step=0.01, format="%.2f")
            mc_csw_fee = 0.00
        elif csw_fee_option == "MC Only":
            mc_csw_fee = st.number_input("Gupshup CSW Fee for MC - ₹", value=0.00, step=0.01, format="%.2f")
            uc_csw_fee = 0.00
        else:  # Mix
            uc_csw_fee = st.number_input("Gupshup CSW Fee for UC - ₹", value=0.00, step=0.01, format="%.2f")
            mc_csw_fee = st.number_input("Gupshup CSW Fee for MC - ₹", value=0.00, step=0.01, format="%.2f")
        
        st.subheader("Optimization Inputs")
        marketing_csw_pct = st.slider("% of Marketing Messages in CSW", 0, 100, 50, help="Percentage of marketing repeat messages to route via CSW")
        utility_csw_pct = st.slider("% of Utility Messages in CSW", 0, 100, 50, help="Percentage of utility repeat messages to route via CSW")
    
    # Calculate costs
    results = calculate_costs(mc, mc_pf, uc, uc_pf, marketing_price, utility_price, 
                            mc_csw_fee, uc_csw_fee, marketing_csw_pct, utility_csw_pct)
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("📈 Cost Comparison Dashboard")
        
        # Create comparison table
        comparison_data = {
            'Category': ['Marketing Cost', 'Utility Cost', 'Total Cost', 'Effective Cost/Msg'],
            'CBP Cost (PF not billed)': [
                format_currency(results['cbp']['marketing_cost']),
                format_currency(results['cbp']['utility_cost']),
                format_currency(results['cbp']['total_cost']),
                format_currency(results['cbp']['effective_cost_per_msg'])
            ],
            'PMP Cost (No CSW)': [
                format_currency(results['pmp_no_csw']['marketing_cost']),
                format_currency(results['pmp_no_csw']['utility_cost']),
                format_currency(results['pmp_no_csw']['total_cost']),
                format_currency(results['pmp_no_csw']['effective_cost_per_msg'])
            ],
            'PMP Cost (With CSW)': [
                format_currency(results['pmp_with_csw']['marketing_cost']),
                format_currency(results['pmp_with_csw']['utility_cost']),
                format_currency(results['pmp_with_csw']['total_cost']),
                format_currency(results['pmp_with_csw']['effective_cost_per_msg'])
            ]
        }
        
        df_comparison = pd.DataFrame(comparison_data)
        st.dataframe(df_comparison, use_container_width=True)
        
        # Cost visualization
        st.subheader("💰 Cost Comparison Chart")
        
        cost_categories = ['CBP', 'PMP (No CSW)', 'PMP (With CSW)']
        total_costs = [
            results['cbp']['total_cost'],
            results['pmp_no_csw']['total_cost'],
            results['pmp_with_csw']['total_cost']
        ]
        
        fig = go.Figure(data=[
            go.Bar(
                x=cost_categories,
                y=total_costs,
                text=[format_currency(cost) for cost in total_costs],
                textposition='auto',
                marker_color=['#1f77b4', '#ff7f0e', '#2ca02c']
            )
        ])
        
        fig.update_layout(
            title="Total Cost Comparison",
            xaxis_title="Pricing Model",
            yaxis_title="Total Cost (₹)",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.header("📊 Key Metrics")
        
        # Volume metrics
        st.subheader("📦 Volume Routed via CSW")
        col_a, col_b = st.columns(2)
        
        with col_a:
            st.metric(
                "Marketing in CSW",
                f"{results['volumes']['marketing_csw_volume']:,.0f}",
                f"{marketing_csw_pct}% of {mc_pf:,.0f}"
            )
        
        with col_b:
            st.metric(
                "Utility in CSW",
                f"{results['volumes']['utility_csw_volume']:,.0f}",
                f"{utility_csw_pct}% of {uc_pf:,.0f}"
            )
        
        # Savings calculations
        st.subheader("💡 Savings Analysis")
        
        # PMP (No CSW) vs PMP (With CSW)
        pmp_savings = results['pmp_no_csw']['total_cost'] - results['pmp_with_csw']['total_cost']
        pmp_savings_pct = (pmp_savings / results['pmp_no_csw']['total_cost']) * 100 if results['pmp_no_csw']['total_cost'] > 0 else 0
        
        savings_class = "savings-positive" if pmp_savings >= 0 else "savings-negative"
        st.markdown(f"""
        <div class="metric-card">
            <h4>PMP (No CSW) vs PMP (With CSW)</h4>
            <p class="{savings_class}">Savings: {format_currency(pmp_savings)}</p>
            <p class="{savings_class}">Reduction: {format_percentage(pmp_savings_pct)}</p>
        </div>
        """, unsafe_allow_html=True)
        

        
        # Effective cost improvement
        cost_improvement = ((results['pmp_no_csw']['effective_cost_per_msg'] - results['pmp_with_csw']['effective_cost_per_msg']) / 
                           results['pmp_no_csw']['effective_cost_per_msg']) * 100 if results['pmp_no_csw']['effective_cost_per_msg'] > 0 else 0
        
        improvement_class = "savings-positive" if cost_improvement >= 0 else "savings-negative"
        st.markdown(f"""
        <div class="metric-card">
            <h4>Effective Cost Improvement</h4>
            <p class="{improvement_class}">{format_percentage(cost_improvement)}</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Detailed breakdown
    st.header("🔍 Detailed Cost Breakdown")
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("Marketing Cost Breakdown")
        
        marketing_data = {
            'Model': ['CBP', 'PMP (No CSW)', 'PMP (With CSW)'],
            'Cost (₹)': [
                results['cbp']['marketing_cost'],
                results['pmp_no_csw']['marketing_cost'],
                results['pmp_with_csw']['marketing_cost']
            ]
        }
        
        df_marketing = pd.DataFrame(marketing_data)
        df_marketing['Cost (₹)'] = df_marketing['Cost (₹)'].apply(format_currency)
        st.dataframe(df_marketing, use_container_width=True)
    
    with col4:
        st.subheader("Utility Cost Breakdown")
        
        utility_data = {
            'Model': ['CBP', 'PMP (No CSW)', 'PMP (With CSW)'],
            'Cost (₹)': [
                results['cbp']['utility_cost'],
                results['pmp_no_csw']['utility_cost'],
                results['pmp_with_csw']['utility_cost']
            ]
        }
        
        df_utility = pd.DataFrame(utility_data)
        df_utility['Cost (₹)'] = df_utility['Cost (₹)'].apply(format_currency)
        st.dataframe(df_utility, use_container_width=True)
    
    # Volume distribution chart
    st.header("📊 Volume Distribution")
    
    volume_data = {
        'Category': ['Marketing CSW', 'Marketing Non-CSW', 'Utility CSW', 'Utility Non-CSW'],
        'Volume': [
            results['volumes']['marketing_csw_volume'],
            results['volumes']['marketing_non_csw_volume'],
            results['volumes']['utility_csw_volume'],
            results['volumes']['utility_non_csw_volume']
        ]
    }
    
    df_volume = pd.DataFrame(volume_data)
    
    fig_volume = px.pie(
        df_volume, 
        values='Volume', 
        names='Category',
        title="Message Volume Distribution"
    )
    
    fig_volume.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig_volume, use_container_width=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>CSW Cost Optimization Dashboard | Built with Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main() 