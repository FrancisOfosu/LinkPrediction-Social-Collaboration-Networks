# Link Prediction in Social and Collaboration Networks Using Common Neighbors and Jaccard Similarity

## Overview

This project investigates link prediction in social and collaboration networks using two neighborhood-based algorithms:

- Common Neighbors
- Jaccard Similarity

The objective is to predict missing links in a network using existing graph structure and evaluate prediction performance using Precision@K and Recall@K.

---

## Datasets

Datasets were obtained from the Stanford SNAP repository:

1. Facebook Social Network
2. CA-GrQc Collaboration Network
3. CA-HepTh Collaboration Network

### Dataset Statistics

| Dataset | Nodes | Relationships |
|----------|----------|----------|
| Facebook | 4,039 | 88,234 |
| CA-GrQc | 5,241 | 14,484 |
| CA-HepTh | 9,875 | 25,973 |
| **Total** | **19,155** | **128,691** |

---

## Project Workflow

1. Dataset Acquisition
2. Data Cleaning and Preprocessing
3. Synthetic Profile Generation
4. Edge Hiding (5%)
5. Common Neighbors Prediction
6. Jaccard Similarity Prediction
7. Precision@K Evaluation
8. Recall@K Evaluation
9. Neo4j Visualization
10. Streamlit Dashboard Development

---

## Technologies Used

- Python
- Pandas
- NetworkX
- Neo4j
- Streamlit
- PyVis

---

## Repository Structure

```text
dashboard/
datasets/
neo4j_queries/
presentation/
results/
screenshots/
scripts/
streamlit_app.py
```

## Running the Dashboard

```bash
pip install -r requirements.txt

streamlit run streamlit_app.py
```

## Evaluation Metrics

### Precision@K

Measures how many of the top K predicted links are correct.

### Recall@K

Measures how many hidden links were successfully recovered.

## Neo4j

Neo4j was used to:

- Store graph data
- Visualize predicted links
- Analyze mutual neighbors
- Validate prediction evidence

## Results Summary

- Common Neighbors achieved the strongest top-ranked predictions.
- Jaccard Similarity remained competitive at larger K values.
- Neo4j successfully visualized prediction evidence.
- Streamlit provided interactive exploration and analysis.

## Author

Francis Ofosu Aboagye

Master's Program
Department of Computer Science and Artificial Intelligence
University of Palermo