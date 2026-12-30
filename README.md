# Can Language Reveal Depression?
## Explainable Machine Learning for Self-Reported Depression in Polish Social Media

Repository for code used in the following research project. 

### Abstract
**Introduction**: Diagnosing depression in Poland is challenging, with long waiting times for mental health care. Since language use changes with mental health, machine learning models may help to identify people with depression. However, research on Polish is scarce, and clinicians need predictions that are not only accurate but also explainable.

**Methods**: We collected 5861 Polish posts from 296 users of the social media platform X. Depressed users were identified through self-reported diagnoses, assessed by three native speakers. Logistic Regression and Support Vector Machines using sentence embeddings or 14 linguistic features were compared with AutoGluon ensembles. Predictions were explained with feature importance, SHAP values, and counterfactuals. In a user study, 11 participants with varying expertise in psychology evaluated SHAP, counterfactual, and textual explanations on understandability, trust, and influence on decision-making.

**Results**: Ensembles achieved the highest accuracy (0.72, ROC-AUC 0.74). Optimizing for F1-score instead of accuracy increased recall for depressed posts from 0.42 to 0.85, but lowered accuracy to 0.62. Self-focused language was among the most important linguistic indicators of depression across most models. Participants of all expertise levels preferred textual explanations, but trust was limited, particularly among those with advanced knowledge of psychology.

**Discussion**: Linguistic markers of depression known from English, especially self-focus, also appear in Polish social media posts and can support explainable predictions. However, understandable explanations did not guarantee trust. Such models should assist, not replace, clinical diagnosis, and larger studies with clinicians are needed to determine how they can be integrated into practice.

_Keywords_: depression detection, explainable AI, Polish language, social media, linguistic features, self-focused language, SHAP, counterfactual explanations, user study
