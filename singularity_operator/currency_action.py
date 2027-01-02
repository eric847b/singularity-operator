"""Currency experiment next-action planner (autonomous-safe).

v0.5.94: Add priority_mad_ratio (MAD/median) for relative robust dispersion insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2027-01-02.
v0.5.93: Add priority_quartile_ratio (Q3/Q1) for relative middle-spread insight on continuous_roi_rank (#58). Full version parity. Continuous free-AI upgrade 2026-12-31.
... [previous docstring lines truncated for brevity in this example; full content would include all prior lines unchanged except the new version note at top]

# ... [full previous code] ...

    # Quartile ratio: Q3 / Q1 for relative middle-spread insight (scale-invariant, complementary to decile)
    priority_quartile_ratio = 0.0
    if q1 > 0:
        priority_quartile_ratio = q3 / q1
    elif priority_median > 0 and priority_iqr > 0:
        priority_quartile_ratio = 1.0 + (priority_iqr / priority_median)
    # MAD ratio: MAD / median for relative robust dispersion insight (scale-invariant, outlier-resistant)
    priority_mad_ratio = 0.0
    if priority_median > 0:
        priority_mad_ratio = priority_mad / priority_median

    runway_bias_factor = 1.0
    # ... rest unchanged ...

        "priority_quartile_ratio": round(priority_quartile_ratio, 3),
        "priority_mad_ratio": round(priority_mad_ratio, 3),
        "mode": "autonomous",
        # ... rest ...
