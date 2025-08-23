# data_similarity
Compare the similarity of two data objects by comparing the sizes of the compressed data (based 
on the NCD algorithm according to ChatGPT).

I got the basic idea from [this](https://github.com/thokut86/data_similarity.git) YouTube video on the 
Computerphile channel.


## Normalized Compression Distance (NCD)
Compute the NCD:
`NCD(x,y) = (C(xy) − min(C(x), C(y))) / max(C(x), C(y))`

### Interpretation:
- Values near 0 → high similarity.
- Values near 1 → low similarity.

