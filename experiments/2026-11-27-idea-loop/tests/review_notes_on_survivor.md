# Moderator notes: points the pre-commit review raised on the surviving idea's protocol

Recorded for the final report, not edited into either side's text (2026-11-27, review of the
Round 3 commit).

1. K2 drops the idea on a correlation comparison, but the stated win is an AUC difference. The
   pilot decision should use the paired AUC difference on the same binary human-flip labels.
2. K1 applies thresholds to "flip rates" without defining a simulator flip (any drop in yes rate,
   or a drop of at least 25 points as for humans) or the denominators. With 10 samples per version
   the choice can decide K1.
