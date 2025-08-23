import os
import gzip
import bz2
import lzma  # optional, if you want xz compression


def compress_size(filepath, compressor="gzip"):
    with open(filepath, "rb") as f:
        data = f.read()

    if compressor == "gzip":
        compressed = gzip.compress(data, compresslevel=9)
    elif compressor == "bzip2":
        compressed = bz2.compress(data, compresslevel=9)
    elif compressor == "xz":
        compressed = lzma.compress(data, preset=9)
    else:
        raise ValueError(f"Unknown compressor: {compressor}")

    return len(compressed)


if __name__ == '__main__':
    """compare the similarity of two txt files:
    You have to write some texts into the x.txt and y.txt files.
    """

    base_path_input_data = os.path.join(os.getcwd(), "input_data")
    x_file = os.path.join(base_path_input_data, "x.txt")
    y_file = os.path.join(base_path_input_data, "y.txt")
    xy_file = os.path.join(base_path_input_data, "xy.txt")

    # Compress separately
    C_x = compress_size(x_file)
    C_y = compress_size(y_file)

    # Concatenate x and y into xy.txt
    with open(xy_file, "wb") as fout:
        fout.write(open(x_file,"rb").read())
        fout.write(open(y_file,"rb").read())
    C_xy = compress_size(xy_file)
    ncd = (C_xy - min(C_x, C_y)) / max(C_x, C_y)

    # Show the result:
    # Values near 0 -> high similarity
    # Values near 1 -> low similarity
    print(f"NCD(x, y) = {ncd:.4f}")
