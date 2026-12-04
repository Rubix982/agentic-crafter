# Machine-learning project hygiene (Géron)

Source, from the user's library, cited by printed page:
- geron: Aurélien Géron, *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow*, 2nd ed. (2019).

Evaluation of LLM features is in the applied.* and llm.* cards; ranking evaluation in the ir.* cards. These cards cover models a team trains itself (churn, fraud, scoring, classification).

### geron.test-set-before-looking
- phase: what-working-means
- ask: Is the test set split off and put away before anyone explores the data or chooses a model, and is it as close as possible to the data the model will see in production?
- drives: When and how the split is made (random, stratified, by time or by user); a train-dev set when training data differs from production data; a rule that the test set is used once, at the end.
- branches:
  - if people explore the full dataset before splitting -> patterns noticed in what becomes the test set steer the choice of model, and the test score comes out too optimistic: data snooping bias (geron p. 54).
  - if training data is plentiful but unlike production data (web images for a phone-camera app) -> make the validation and test sets purely of production-like data, and hold out a "train-dev" set from the training data (geron p. 33).
  - if a model does well on train-dev but badly on validation -> the problem is data mismatch, not overfitting; make the training data look more like production (geron p. 33).
  - if it does badly on train-dev -> it is overfitting; simplify or regularise the model, or get more and cleaner data (geron p. 33).
- skip when: [inferred] Using a pre-trained model only through prompts, with no training; see the LLM evaluation cards instead.
- story: Géron's flower app: millions of web photos are easy to get, but only about 10,000 pictures actually taken with the app represent production (geron p. 33).
- source: Géron, "Hands-On Machine Learning", 2nd ed., ch. 2 "End-to-End Machine Learning Project", p. 54 (also ch. 1, p. 33)
- evidence: "This is called data snooping bias."

### geron.accuracy-on-skewed-classes
- phase: what-working-means
- ask: When one outcome is rare (fraud, churn, a defect), what measure will judge the model, and would a model that always predicts the common outcome already look good on it?
- drives: The metric reported (precision, recall, the confusion matrix, precision/recall curves rather than accuracy); the baseline that always predicts the majority class; which error costs more for this product.
- branches:
  - if classes are skewed -> accuracy misleads: a classifier that always answers "not a 5" is right about 90% of the time on MNIST, because only about 10% of the images are 5s (geron p. 92).
  - if you need a fuller picture -> look at the confusion matrix, counting how often each class is mistaken for each other class (geron p. 92).
  - if false positives and false negatives cost differently -> choose the precision/recall balance from the product's costs, not from the default threshold. [inferred from the book's treatment of the precision/recall trade-off]
- skip when: [inferred] Classes are roughly balanced and errors cost the same.
- story: The "Never5Classifier", which never predicts a 5 and scores over 90% accuracy (geron p. 92).
- source: Géron, "Hands-On Machine Learning", 2nd ed., ch. 3 "Classification", p. 92
- evidence: "This demonstrates why accuracy is generally not the preferred performance measure for classifiers"

### geron.models-rot
- phase: operate
- ask: Once a model is live, how will you know when its predictions get worse, and who checks a sample of them against reality?
- drives: Monitoring of live performance with alerts; a human evaluation pipeline that samples predictions; retraining on fresh data; keeping earlier models and datasets so you can roll back. [inferred: the rollback point is the book's wider launch advice, not this page]
- branches:
  - if only uptime and errors are monitored -> sudden breakage is caught, but slow decay is not; monitor the quality of predictions at regular intervals and alert when it drops (geron p. 84).
  - if the data changes over time (seasons, new customers, new products) -> expect the model to rot unless it is retrained on fresh data (geron p. 84).
  - if quality can only be judged by people -> plug a human evaluation pipeline into the system: field experts or crowd workers rating sampled predictions (geron p. 84).
- skip when: [inferred] A model used once for a one-off analysis.
- story: Géron's launch advice: monitoring must catch "not only sudden breakage, but also performance degradation", which is common because data evolves (geron p. 84).
- source: Géron, "Hands-On Machine Learning", 2nd ed., ch. 2 "End-to-End Machine Learning Project", p. 84
- evidence: "models tend to “rot” as data evolves over time"
