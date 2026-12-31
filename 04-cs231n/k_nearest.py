import numpy as np                      # NumPy does fast maths on arrays


class NearestNeighbor:                  # KNN with K = 1
    def __init__(self):                 # runs when you create the object
        pass                            # nothing to set up, so do nothing

    def train(self, X, y):
        # X = training images, shape (N, D): N images, D pixels in each
        # y = labels, shape (N,): one label for each image
        self.Xtr = X                    # remember all the images
        self.ytr = y                    # remember all the labels

    def predict(self, X):
        # X = the new test images, one image in each row
        num_test = X.shape[0]           # number of rows = number of test images

        # make an empty answer list, with the same data type as the labels
        Ypred = np.zeros(num_test, dtype=self.ytr.dtype)

        for i in range(num_test):       # take one test image at a time
            # L1 distance from test image i to EVERY training image:
            #   X[i, :]          -> all the pixels of test image i
            #   self.Xtr - ...   -> subtract it from every training image
            #   np.abs(...)      -> remove the minus signs
            #   np.sum(axis=1)   -> add across each row, one total per image
            distances = np.sum(np.abs(self.Xtr - X[i, :]), axis=1)

            min_index = np.argmin(distances)   # position of the smallest distance
            Ypred[i] = self.ytr[min_index]     # copy that image's label

        return Ypred                    # one predicted label per test image