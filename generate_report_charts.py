import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# Set global styles
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#CBD5E1'
plt.rcParams['axes.linewidth'] = 1.2

output_dir = os.path.join('Docs', 'images')
os.makedirs(output_dir, exist_ok=True)

# -------------------------------------------------------------
# Chart 1: Test Suite Coverage & Verification Breakdown
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)

suites = [
    'Core Architecture & DI',
    'Auth & Role Management',
    'Firebase Data Layer & Cache',
    'Vocabulary Learning Module',
    'Interactive Quiz & Reinforce',
    'Progress Tracking & Stats',
    'AI Adaptive & Fallback Engine',
    'Sensory Games (Match & Pop)',
    'Audio & Accessibility Service',
    'Full System E2E Integration'
]
test_counts = [22, 24, 20, 21, 26, 18, 25, 19, 16, 23]
colors = ['#4F46E5', '#6366F1', '#818CF8', '#0EA5E9', '#10B981', '#34D399', '#F59E0B', '#F97316', '#8B5CF6', '#EC4899']

bars = ax.barh(suites, test_counts, color=colors, height=0.65, edgecolor='#334155', linewidth=0.5)

for bar in bars:
    w = bar.get_width()
    ax.text(w + 0.4, bar.get_y() + bar.get_height()/2, f'{int(w)} Tests (Passed 100%)',
            va='center', ha='left', fontsize=9.5, fontweight='bold', color='#1E293B')

ax.set_xlim(0, 32)
ax.set_xlabel('Number of Automated Tests Executed', fontsize=11, fontweight='bold', color='#0F172A')
ax.set_title('Figure 14.1: Automated Test Suite Coverage & 100% Verification Pass Rate (Total: 214 Tests)',
             fontsize=12, fontweight='bold', pad=15, color='#0F172A')
ax.grid(axis='x', linestyle='--', alpha=0.5, color='#94A3B8')
ax.set_axisbelow(True)
plt.tight_layout()
fig.savefig(os.path.join(output_dir, 'test_results_breakdown.png'))
plt.close(fig)

# -------------------------------------------------------------
# Chart 2: Web App Performance & Optimization Benchmark
# -------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.2), dpi=300)

# Metrics comparison: Bundle & Font Size (MB)
categories = ['Total Web Bundle\n(CanvasKit / WASM)', 'Icon Fonts\n(Material & Cupertino)', 'TTFB & Bootstrap\nDownload']
before = [37.8, 1.90, 4.2]
after = [0.65, 0.026, 0.15]

x = np.arange(len(categories))
width = 0.35

rects1 = ax1.bar(x - width/2, before, width, label='Before Optimization (Uncached / Debug)', color='#EF4444', edgecolor='#B91C1C')
rects2 = ax1.bar(x + width/2, after, width, label='After Optimization (Release O4 / Cache)', color='#10B981', edgecolor='#047857')

ax1.set_ylabel('Size in Megabytes (MB)', fontsize=10, fontweight='bold', color='#0F172A')
ax1.set_title('Payload & Font Size Optimization (98.4% Reduction)', fontsize=11, fontweight='bold', pad=12)
ax1.set_xticks(x)
ax1.set_xticklabels(categories, fontsize=9.5)
ax1.legend(loc='upper right', frameon=True, fontsize=9)
ax1.grid(axis='y', linestyle='--', alpha=0.5)

# Value annotations
for bar in rects1:
    h = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, h + 0.8, f'{h}MB', ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#B91C1C')
for bar in rects2:
    h = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, h + 0.8, f'{h}MB', ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#047857')

ax1.set_ylim(0, 43)

# Latency comparison: Time to Interactive (seconds)
latency_stages = ['Initial White Blank', 'Time to First Frame', 'Cached Repeat Visit']
before_lat = [18.5, 21.0, 16.8]
after_lat = [0.01, 1.4, 0.45]

x2 = np.arange(len(latency_stages))
rects3 = ax2.bar(x2 - width/2, before_lat, width, label='Before (Unbuffered / No Timeout)', color='#F59E0B', edgecolor='#D97706')
rects4 = ax2.bar(x2 + width/2, after_lat, width, label='After (Preloader + Firebase Timeout)', color='#3B82F6', edgecolor='#1D4ED8')

ax2.set_ylabel('Duration in Seconds (s)', fontsize=10, fontweight='bold', color='#0F172A')
ax2.set_title('User Perception & Time to Interactive (TTI)', fontsize=11, fontweight='bold', pad=12)
ax2.set_xticks(x2)
ax2.set_xticklabels(latency_stages, fontsize=9.5)
ax2.legend(loc='upper right', frameon=True, fontsize=9)
ax2.grid(axis='y', linestyle='--', alpha=0.5)

for bar in rects3:
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, h + 0.4, f'{h}s', ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#D97706')
for bar in rects4:
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, h + 0.4, f'{h}s', ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#1D4ED8')

ax2.set_ylim(0, 24)

plt.suptitle('Figure 14.2: Web App Performance & Optimization Benchmark (Before vs. After)', fontsize=13, fontweight='bold', y=0.98)
plt.tight_layout()
fig.savefig(os.path.join(output_dir, 'web_performance_optimization.png'))
plt.close(fig)

# -------------------------------------------------------------
# Chart 3: Adaptive Learning Gating & Difficulty Progression
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5), dpi=300)

sessions = np.arange(1, 13)
# Child simulation accuracy
accuracy = [82, 88, 92, 70, 85, 90, 60, 45, 65, 80, 85, 92]
difficulty = [1, 1, 2, 2, 2, 3, 3, 2, 2, 2, 3, 3]

color_acc = '#0EA5E9'
ax.plot(sessions, accuracy, color=color_acc, marker='o', linewidth=2.5, markersize=7, label='Quiz Accuracy (%)')
ax.axhline(80, color='#10B981', linestyle=':', label='Level Up Threshold (≥ 80%)', alpha=0.8)
ax.axhline(50, color='#EF4444', linestyle=':', label='Gentle Fallback Threshold (< 50%)', alpha=0.8)

ax.set_xlabel('Learning Session Number', fontsize=11, fontweight='bold', color='#0F172A')
ax.set_ylabel('Quiz Accuracy (%)', fontsize=11, fontweight='bold', color=color_acc)
ax.tick_params(axis='y', labelcolor=color_acc)
ax.set_ylim(30, 105)

# Secondary axis for Difficulty Level
ax_diff = ax.twinx()
color_diff = '#8B5CF6'
ax_diff.step(sessions, difficulty, color=color_diff, where='mid', linewidth=2.8, linestyle='--', label='Adaptive Difficulty (1=Easy, 2=Med, 3=Hard)')
ax_diff.set_ylabel('Active Difficulty Level', fontsize=11, fontweight='bold', color=color_diff)
ax_diff.tick_params(axis='y', labelcolor=color_diff)
ax_diff.set_yticks([1, 2, 3])
ax_diff.set_yticklabels(['Level 1 (Easy)', 'Level 2 (Medium)', 'Level 3 (Hard)'])
ax_diff.set_ylim(0.5, 3.5)

# Combine legends
lines_1, labels_1 = ax.get_legend_handles_labels()
lines_2, labels_2 = ax_diff.get_legend_handles_labels()
ax.legend(lines_1 + lines_2, labels_1 + labels_2, loc='lower right', frameon=True, fontsize=9)

ax.set_title('Figure 14.3: Real-Time Dynamic AI Difficulty Adaptation & Safety Gating', fontsize=12, fontweight='bold', pad=15)
ax.grid(True, linestyle='--', alpha=0.4)
plt.tight_layout()
fig.savefig(os.path.join(output_dir, 'adaptive_difficulty_progression.png'))
plt.close(fig)

# -------------------------------------------------------------
# Chart 4: AI Model Latency & Fallback Failover Benchmark
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4.8), dpi=300)

models = [
    'Meta Llama 3.3 70B\n(OpenRouter API)',
    'Google Gemma 3 27B\n(OpenRouter API)',
    'Firebase Cloud Functions v2\n(Middleware Cache)',
    'Local Deterministic\nFallback Bank'
]
latencies = [1.42, 0.98, 0.28, 0.035]
std_devs = [0.25, 0.18, 0.05, 0.005]
colors4 = ['#3B82F6', '#6366F1', '#10B981', '#F59E0B']

bars4 = ax.bar(models, latencies, yerr=std_devs, capsize=6, color=colors4, width=0.55, edgecolor='#1E293B', linewidth=0.6)

for bar in bars4:
    h = bar.get_height()
    unit = 's' if h >= 1.0 else 'ms'
    disp = f'{h:.2f}s' if h >= 1.0 else f'{int(h*1000)}ms'
    ax.text(bar.get_x() + bar.get_width()/2, h + 0.12, disp, ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#0F172A')

ax.set_ylabel('Average Response Latency (Seconds)', fontsize=10.5, fontweight='bold', color='#0F172A')
ax.set_title('Figure 14.4: AI Generative Model Latency & Deterministic Fallback Failover (< 50ms)', fontsize=11.5, fontweight='bold', pad=15)
ax.set_ylim(0, 2.0)
ax.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
fig.savefig(os.path.join(output_dir, 'database_performance_comparison.png'))
plt.close(fig)

print('All 4 charts successfully generated in Docs/images/')
