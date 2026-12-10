# Machine- and Deep learning application for battery degradation dataset

Assignment for university course on machine learning.
The goal is to predict the ```degradation_status``` labels based on the other features, and excluding   ```remaining_useful_cycles```, ```remaining_useful_efc``` and ```state_of_health_pct```

## Reports

The shortened report is included in the document (report.pdf).
The full-length report is included in the document (report_long_version.pdf)

## File structure and layout

#### Images

This refers to the folder ```images```.
This just stores all images related to this project

\ŧexttt{data\_vis} stores images related to the data analysis section, and the other folders images relating to the respective model class (performance plots and confusion matrices).

#### Saved data to img

This refers to the folder ```saved_data_to_img```.
This folder stores notebooks for the evaluation of the models (post-training) and can show plots for the performance of all the considered models.

#### Saves

This refers to the folder ```saves```.
This folder stores the output data (in .npy format) which is produced after model construction and training.

#### Actual models

The actual models are saved directly in the project root.
The models used and tested are:

###### k-means

```kmeans.ipynb```

###### Decision trees

```decision_trees.ipynb```

###### k-nearest neighbors

```knn.ipynb```

###### Logistic regression

```logreg.ipynb```

###### XGBoost model

```xgboost.ipynb```

###### Autoencoder model

```autoencoder.ipynb```

###### MLP model

```supervised_DL.ipynb```

###### Teacher-student MLP model

```teacher-student_DL.ipynb```

#### Other

```pc1_loadings.ipynb``` analyses the contents of the first principal component of the PCA transformation.

```compare_all_models.ipynb``` compares the best models from each class according to one or more specified scoring metrics.

