# Choosing Data Sources: Repositories and Licenses

Two short projects about deciding where data should come from.

## Three-repository comparison (computer vision for robotics)
**The question:** Which repository should a robotics team use to train an object-detection model?
I compared Roboflow Universe, TensorFlow Datasets (COCO) and KITTI on license, provenance, quality, coverage and maintenance, and **recommended TFDS/COCO** as the baseline. One key point: the TFDS software license and the COCO data license are different things and must be recorded separately.
→ [`Three_Repository_Comparison.pdf`](Three_Repository_Comparison.pdf)

## License trail: Common Crawl web-graph embeddings
**The question:** What are you actually allowed to do with a dataset on Hugging Face tagged `commoncrawl-tou`?
I followed the license from the dataset card to Common Crawl's terms of use. The tag is not a standard license, the terms grant access rather than copyright, and **users must indemnify Common Crawl** for claims arising from AI training. The code repository's Apache-2.0 license covers the code, not the data.
→ [`License_Trail_Common_Crawl.pdf`](License_Trail_Common_Crawl.pdf)

## Reflection
*What I learned:* "Open" usually means "open to download", not "open to use however you like". The license that matters is often two or three links away from the download page.

*What I would change:* Download and inspect a small sample from each repository, not only its documentation, before recommending one.
