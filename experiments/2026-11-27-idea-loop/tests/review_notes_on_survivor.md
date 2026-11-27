# Moderator notes: points the pre-commit review raised on the surviving idea's protocol

Recorded for the final report, not edited into either side's text (2026-11-27, review of the
Round 3 commit).

1. K2 drops the idea on a correlation comparison, but the stated win is an AUC difference. The
   pilot decision should use the paired AUC difference on the same binary human-flip labels.
2. K1 applies thresholds to "flip rates" without defining a simulator flip (any drop in yes rate,
   or a drop of at least 25 points as for humans) or the denominators. With 10 samples per version
   the choice can decide K1.
3. Team A's Round 4 "agreement bound" uses a Spearman rho >= 0.9 shortcut. That can wrongly skip
   the human pilot: with 30 pairs and 5 positives, an AUROC gap of 0.12 is possible at rho of about
   0.973. The bound should be exact and tie-aware: for each positive count, take the pairs with the
   largest replay-minus-judge midrank differences.
4. The same 30-pair screen kills the idea "if any K1 condition fails", but K1 needs at least 60
   qualifying pairs. A 30-pair screen therefore always fails as written. The 60-pair condition
   belongs to the full run, or the screen needs its own threshold.
(Items 3-4: review of the final-report commit.)
