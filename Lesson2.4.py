import cv2
import numpy as np
import matplotlib.pyplot as plt
def DisplayImage(Title, Image):
    """ Utility function to display an image! """
    plt.figure(figsize=(8, 8))
    if len(Image.shape) == 2:
        plt.imshow(Image, cmap='gray')
    else:
        plt.imshow(cv2.cvtColor(Image, cv2.COLOR_BGR2RGB))
    plt.title(Title)
    plt.axis('off')
    plt.show()
def InteractiveEdgeDetection(ImagePath):
    """ Interactive activity for edge detection & filtering! """
    Image = cv2.imread(ImagePath)
    if Image is None:
        print(" Error: Image could not be found! ")
        return
    GrayImage = cv2.cvtColor(Image, cv2.COLOR_BGR2GRAY)
    DisplayImage("Original Grayscale Image", GrayImage)
    print(" Select an edge detection or filtering method : ")
    print(" 1 : Sobel Edge Detection! ")
    print(" 2 : Canny Edge Detection! ")
    print(" 3 : Laplacian Edge Detection! ")
    print(" 4 : Gaussian Blur Filtering! ")
    print(" 5 : Median Blur Filtering! ")
    print(" 6 : Exit! ")
    while True:
        Choice = input(" Enter your choice (1-6): ")
        if Choice == '1':
            SobelX = cv2.Sobel(GrayImage, cv2.CV_64F, 1, 0, ksize=3)
            SobelY = cv2.Sobel(GrayImage, cv2.CV_64F, 0, 1, ksize=3)
            SobelCombined = cv2.bitwise_or(SobelX.astype(np.uint8), SobelY.astype(np.uint8))
            DisplayImage("Sobel Edge Detection", SobelCombined)
        elif Choice == '2':
            print(" Adjust the thresholds for Canny Edge Detection! ")
            LowerThreshold = int(input(" Enter lower threshold : "))
            UpperThreshold = int(input(" Enter upper threshold : "))
            CannyEdges = cv2.Canny(GrayImage, LowerThreshold, UpperThreshold)
            DisplayImage("Canny Edge Detection", CannyEdges)
        elif Choice == '3':
            LaplacianEdges = cv2.Laplacian(GrayImage, cv2.CV_64F)
            DisplayImage("Laplacian Edge Detection", np.abs(LaplacianEdges).astype(np.uint8))
        elif Choice == '4':
            print(" Adjust the kernel size for Gaussian Blur Filtering! It must be an odd number. ")
            KernelSize = int(input(" Enter kernel size (odd number): "))
            BlurredImage = cv2.GaussianBlur(Image, (KernelSize, KernelSize), 0)
            DisplayImage("Gaussian Blur Filtering", BlurredImage)
        elif Choice == '5':
            print(" Adjust the kernel size for Median Blur Filtering! It must be an odd number. ")
            KernelSize = int(input(" Enter kernel size (odd number): "))
            MedianBlurFilteredImage = cv2.medianBlur(Image, KernelSize)
            DisplayImage("Median Blur Filtering", MedianBlurFilteredImage)
        elif Choice == '6':
            print(" Exiting the interactive edge detection and filtering activity... ")
            break
        else:
            print(" Invalid choice! Please select a valid option (1-6)! ")
InteractiveEdgeDetection("avengersendgame.jpg")