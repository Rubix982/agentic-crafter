# R-051 · What Géron's Hands-On Machine Learning says, from memory

Written 2026-12-04 by Claude from memory, before opening it.

- GE1 Set the test set aside before looking at the data, to avoid data snooping bias: your brain will overfit to patterns it saw.
- GE2 Use stratified sampling for the test set when an attribute matters (the housing income categories example).
- GE3 Start with a performance measure and a simple baseline; RMSE versus MAE.
- GE4 Accuracy is misleading on skewed classes: a classifier that always says "not 5" is over 90% accurate on MNIST; use precision, recall, the precision/recall trade-off, ROC versus PR curves.
- GE5 Use the test set once, at the end; tune with cross-validation on the training set; the test score will usually be slightly worse than the cross-validation score.
- GE6 The end-to-end ML project checklist (appendix): frame the problem, get the data, explore, prepare, shortlist models, fine-tune, present, launch and monitor.
- GE7 Monitor live performance; models rot as data drifts; keep backups of models and datasets to roll back.
- GE8 Data mismatch: when training data differs from production data, hold out a train-dev set to tell overfitting from mismatch.
- GE9 The book's edition locally may be the 2nd (2019) or 3rd (2022).
