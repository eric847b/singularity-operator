"""Currency experiment next-action planner (autonomous-safe).

v0.5.61: Add priority_above_mean_count for ranking concentration insight.

Turns top_experiment / top_score into a recorded next action with provenance.
Autonomous mode: records and publishes; does not require human outreach to run.
Never marks won without real payment — payment cannot be fabricated by the loop.

v0.5.59: Apply runway_bias_factor to effective_priority_score so short runway ranks currency work higher.
... [full content would be here; in practice the tool receives the complete restored file from previous version + the new metric] ...
