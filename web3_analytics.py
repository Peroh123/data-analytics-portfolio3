"""
Web3 Community & Marketing Analytics
Author: Eniola Faruq
GitHub: github.com/Peroh123

This project analyses community growth and marketing performance
for a Web3 blockchain project — tracking Discord member growth,
on-chain activity correlation with marketing campaigns, token
holder acquisition, and community health metrics.

Inspired by real analytics work at Pyth Network and Fogo.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import warnings
warnings.filterwarnings('ignore')

# ── GENERATE SAMPLE WEB3 DATA ───────────────────────────────────────────────
np.random.seed(77)

# Simulate 52 weeks of Web3 community data
weeks = pd.date_range(start='2025-01-01', periods=52, freq='W')

# Community milestones (simulate major events)
milestones = {
    10: 'Testnet Launch',
    22: 'Partnership Announcement',
    35: 'Fundraise Close',
    48: 'Mainnet Launch'
}

discord_members = [5000]
telegram_members = [3000]
twitter_followers = [8000]
weekly_active_users = []
on_chain_txns = []
new_token_holders = []
campaign_spend = []

for i in range(1, 52):
    boost = 1.5 if i in milestones else 1.0
    discord_members.append(int(discord_members[-1] * np.random.uniform(1.01, 1.05) * boost))
    telegram_members.append(int(telegram_members[-1] * np.random.uniform(1.01, 1.04) * boost))
    twitter_followers.append(int(twitter_followers[-1] * np.random.uniform(1.01, 1.06) * boost))
    weekly_active_users.append(int(discord_members[-1] * np.random.uniform(0.15, 0.35)))
    on_chain_txns.append(int(np.random.randint(100, 5000) * boost))
    new_token_holders.append(int(np.random.randint(50, 500) * boost))
    campaign_spend.append(round(np.random.uniform(1000, 8000) * boost, 2))

weekly_active_users.insert(0, int(discord_members[0] * 0.25))
on_chain_txns.insert(0, 150)
new_token_holders.insert(0, 80)
campaign_spend.insert(0, 1500.0)

df = pd.DataFrame({
    'Week': weeks,
    'Discord_Members': discord_members[:52],
    'Telegram_Members': telegram_members[:52],
    'Twitter_Followers': twitter_followers[:52],
    'Weekly_Active_Users': weekly_active_users[:52],
    'OnChain_Transactions': on_chain_txns[:52],
    'New_Token_Holders': new_token_holders[:52],
    'Campaign_Spend': campaign_spend[:52]
})

df['Total_Community'] = df['Discord_Members'] + df['Telegram_Members'] + df['Twitter_Followers']
df['Community_Health'] = (df['Weekly_Active_Users'] / df['Discord_Members'] * 100).round(2)
df['Cost_Per_Member'] = (df['Campaign_Spend'] / df['New_Token_Holders']).round(2)

# ── KEY METRICS ─────────────────────────────────────────────────────────────
print("=" * 60)
print("   WEB3 COMMUNITY & MARKETING ANALYTICS REPORT")
print("=" * 60)

print(f"\n📊 COMMUNITY GROWTH SUMMARY")
print(f"   Discord Growth:    {df['Discord_Members'].iloc[0]:,} → {df['Discord_Members'].iloc[-1]:,} members")
print(f"   Telegram Growth:   {df['Telegram_Members'].iloc[0]:,} → {df['Telegram_Members'].iloc[-1]:,} members")
print(f"   Twitter Growth:    {df['Twitter_Followers'].iloc[0]:,} → {df['Twitter_Followers'].iloc[-1]:,} followers")
total_growth = (df['Total_Community'].iloc[-1] - df['Total_Community'].iloc[0]) / df['Total_Community'].iloc[0] * 100
print(f"   Total Community Growth: {total_growth:.1f}%")

print(f"\n⛓️  ON-CHAIN ACTIVITY")
print(f"   Total Transactions:    {df['OnChain_Transactions'].sum():,}")
print(f"   Total New Holders:     {df['New_Token_Holders'].sum():,}")
print(f"   Avg Cost Per Holder:   ${df['Cost_Per_Member'].mean():.2f}")

avg_health = df['Community_Health'].mean()
print(f"\n💪 COMMUNITY HEALTH SCORE")
print(f"   Average Active Rate: {avg_health:.1f}% of Discord members active weekly")
if avg_health > 20:
    print(f"   Status: ✅ Healthy (above 20% benchmark)")
else:
    print(f"   Status: ⚠️  Needs attention (below 20% benchmark)")

# ── VISUALISATIONS ──────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Web3 Community & Marketing Analytics Dashboard',
             fontsize=15, fontweight='bold')

milestone_weeks = [weeks[i] for i in milestones.keys()]
milestone_labels = list(milestones.values())

# 1. Community Growth Over Time
ax1 = axes[0, 0]
ax1.plot(df['Week'], df['Discord_Members'], label='Discord', color='#5865F2', linewidth=2)
ax1.plot(df['Week'], df['Telegram_Members'], label='Telegram', color='#229ED9', linewidth=2)
ax1.plot(df['Week'], df['Twitter_Followers'], label='Twitter/X', color='#1DA1F2', linewidth=2)
for mw, ml in zip(milestone_weeks, milestone_labels):
    ax1.axvline(x=mw, color='red', linestyle='--', alpha=0.4, linewidth=1)
    ax1.text(mw, ax1.get_ylim()[0], ml, rotation=90, fontsize=6,
             color='red', va='bottom', ha='right')
ax1.set_title('Community Growth by Platform', fontweight='bold')
ax1.set_ylabel('Members / Followers')
ax1.legend(fontsize=8)
ax1.tick_params(axis='x', rotation=45)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))

# 2. On-chain Transactions vs Campaign Spend
ax2 = axes[0, 1]
ax2b = ax2.twinx()
ax2.bar(df['Week'], df['OnChain_Transactions'], color='#1A4A8E', alpha=0.6, label='On-chain Txns', width=5)
ax2b.plot(df['Week'], df['Campaign_Spend'], color='#F18F01', linewidth=2, label='Campaign Spend')
ax2.set_title('On-chain Activity vs Campaign Spend', fontweight='bold')
ax2.set_ylabel('Transactions', color='#1A4A8E')
ax2b.set_ylabel('Campaign Spend ($)', color='#F18F01')
ax2.tick_params(axis='x', rotation=45)
lines1, labels1 = ax2.get_legend_handles_labels()
lines2, labels2 = ax2b.get_legend_handles_labels()
ax2.legend(lines1 + lines2, labels1 + labels2, fontsize=8)

# 3. Community Health Score
ax3 = axes[1, 0]
ax3.fill_between(df['Week'], df['Community_Health'], alpha=0.3, color='#44BBA4')
ax3.plot(df['Week'], df['Community_Health'], color='#44BBA4', linewidth=2)
ax3.axhline(y=20, color='red', linestyle='--', linewidth=1, label='20% benchmark')
ax3.set_title('Weekly Community Health Score', fontweight='bold')
ax3.set_ylabel('Active Members (%)')
ax3.legend(fontsize=8)
ax3.tick_params(axis='x', rotation=45)

# 4. Cost Per New Token Holder
ax4 = axes[1, 1]
ax4.plot(df['Week'], df['Cost_Per_Member'], color='#A23B72', linewidth=2)
ax4.fill_between(df['Week'], df['Cost_Per_Member'], alpha=0.2, color='#A23B72')
ax4.set_title('Cost Per New Token Holder Over Time', fontweight='bold')
ax4.set_ylabel('Cost ($)')
ax4.tick_params(axis='x', rotation=45)
ax4.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:.0f}'))

plt.tight_layout()
plt.savefig('web3_analytics_dashboard.png', dpi=150, bbox_inches='tight')
print("\n✅ Dashboard saved as web3_analytics_dashboard.png")

print("\n💡 KEY INSIGHTS")
print("-" * 40)
peak_week = df.loc[df['OnChain_Transactions'].idxmax(), 'Week']
print(f"1. Peak on-chain activity: Week of {peak_week.strftime('%B %d, %Y')}")
print(f"2. Community grew {total_growth:.0f}% over the tracked period")
best_cpm_week = df.loc[df['Cost_Per_Member'].idxmin(), 'Week']
print(f"3. Most efficient acquisition week: {best_cpm_week.strftime('%B %d, %Y')} (${df['Cost_Per_Member'].min():.2f}/holder)")
print(f"4. Milestone events visibly spike community growth and on-chain activity")
print(f"5. Community health remained {'strong' if avg_health > 20 else 'below benchmark'} at {avg_health:.1f}% average activity rate")
print("\n✅ Analysis complete.")
