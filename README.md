# Waka3D Seismic Horizon Data

This repository contains the interpreted seismic horizon data used in the study: 
**"Unsupervised contrastive learning for seismic facies characterization"**.


## 1. Data Source
The original seismic volume is from the **Waka-3D (Canterbury Basin, New Zealand)** dataset, which is publicly available on the [SEG Wiki](https://wiki.seg.org/wiki/Waka-3D). 

- Download:

```txt
wget http://s3.amazonaws.com/open.source.geoscience/open_data/newzealand/Cantebury_Basin/WAKA-3D/BO_WAKA3D-PR3988-FS_3D_Final_Stack.sgy.partaa
wget http://s3.amazonaws.com/open.source.geoscience/open_data/newzealand/Cantebury_Basin/WAKA-3D/BO_WAKA3D-PR3988-FS_3D_Final_Stack.sgy.partab
wget http://s3.amazonaws.com/open.source.geoscience/open_data/newzealand/Cantebury_Basin/WAKA-3D/BO_WAKA3D-PR3988-FS_3D_Final_Stack.sgy.partac
wget http://s3.amazonaws.com/open.source.geoscience/open_data/newzealand/Cantebury_Basin/WAKA-3D/BO_WAKA3D-PR3988-FS_3D_Final_Stack.sgy.partad
wget http://s3.amazonaws.com/open.source.geoscience/open_data/newzealand/Cantebury_Basin/WAKA-3D/BO_WAKA3D-PR3988-FS_3D_Final_Stack.sgy.partae
cat BO_WAKA3D-PR3988-FS_3D_Final_Stack.sgy.parta? >BO_WAKA3D-PR3988-FS_3D_Final_Stack.sgy
```

- **Full Volume Shape:** (801, 5756, 1500) [n_inline, n_crossline, n_time]
- **File Format:** .sgy (>23GB)
- **See [script.ipynb](./script.ipynb) to align the horizon and seismic**.

## 2. Sub-volume Slicing
In our study, we focused on a specific sub-volume (`dsub`). If you are using NumPy to process the data, you can extract the same sub-volume using the following coordinates:

```python
# NumPy slicing notation
dsub = dfull[:576, 3800:3800+1767, 420:420+150]
# Resulting shape: (576, 1767, 150)
```

## 3. Horizon Specifications

The provided file `horizon.dat` contains a 2D horizon array corresponding to the grid of the sub-volume `dsub`.

- shape: `(576, 1767)`
- Format: Binary (float32)
- Note: The values represent relative depth/time from the top of the sub-volume (starting from the 420th sample of the original volume), not absolute Two-Way Time (TWT).

You can use following lines to load:

```python
horizon = np.fromfile('horizon.dat', dtype=np.float32).reshape(576, 1767)
```


## 4. Loading and Visualization

Please see `script.ipynb` and `visual.py`.

![vis3d](./vis3d.png)


## 5. Citation Requirements

This horizon was originally interpreted/provided by **Dr. Tao Zhao**. If you use this data in your research, please consider to cite the following two papers:

```text
1. Zhao, T., J. Zhang, F. Li, and K. J. Marfurt, 2016, Characterizing a turbidite system in Canterbury Basin, New Zealand, using seismic attributes and distance-preserving self-organizing maps: Interpretation, 4, no. 1, SB79–SB89. doi: 10.1190/INT-2015-0094.1

2. Zhao, T., F. Li, and K. J. Marfurt, 2017, Constraining self-organizing map facies analysis with stratigraphy: An approach to increase the credibility in automatic seismic facies classification: Interpretation, 5, no. 2, T163–T171. doi: 10.1190/INT-2016-0132.1
```

Additionally, please also consider to cite our paper as well if this helps your research:

```text
Li, J., Wu, X., Ye, Y., Yang, C., Hu, Z., Sun, X., & Zhao, T. (2023). Unsupervised contrastive learning for seismic facies characterization. Geophysics, 88(1), WA81-WA89.
```

Bibtex:
```bibtex
@article{li2023unsupervised,
    author = {Li, Jintao and Wu, Xinming and Ye, Yueming and Yang, Cun and Hu, Zhanxuan and Sun, Xiaoming and Zhao, Tao},
    title = {Unsupervised contrastive learning for seismic facies characterization},
    journal = {Geophysics},
    volume = {88},
    number = {1},
    pages = {WA81-WA89},
    year = {2022},
    month = {10},
    issn = {0016-8033},
    doi = {10.1190/geo2022-0148.1},
    url = {https://doi.org/10.1190/geo2022-0148.1}
}
```