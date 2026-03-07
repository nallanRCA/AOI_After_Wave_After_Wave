import cv2
import numpy as np

# Load images
golden = cv2.imread("golden_bottom.jpg")
test = cv2.imread("test_bottom.jpg")

# Convert to grayscale
g_gray = cv2.cvtColor(golden, cv2.COLOR_BGR2GRAY)
t_gray = cv2.cvtColor(test, cv2.COLOR_BGR2GRAY)

# Reduce noise
g_blur = cv2.GaussianBlur(g_gray,(5,5),0)
t_blur = cv2.GaussianBlur(t_gray,(5,5),0)

# Edge detection
g_edges = cv2.Canny(g_blur,50,150)
t_edges = cv2.Canny(t_blur,50,150)

# Difference between golden and test
diff = cv2.absdiff(g_edges,t_edges)

# Threshold
_,thresh = cv2.threshold(diff,30,255,cv2.THRESH_BINARY)

# Clean noise
kernel = np.ones((3,3),np.uint8)
thresh = cv2.morphologyEx(thresh,cv2.MORPH_CLOSE,kernel)

# Find contours
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

bridge_count = 0

for c in contours:

    area = cv2.contourArea(c)

    # Remove small noise
    if area < 40:
        continue

    x,y,w,h = cv2.boundingRect(c)

    # Aspect ratio calculation
    aspect_ratio = max(w,h) / (min(w,h) + 1)

    # Thin bridge detection
    if area < 300 and aspect_ratio > 3:

        cv2.rectangle(test,(x,y),(x+w,y+h),(0,0,255),2)
        bridge_count += 1


# Show bridge count
cv2.putText(test,
            f"Thin Bridges: {bridge_count}",
            (30,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,0,255),
            2)

# Save result image
cv2.imwrite("result_v2.jpg", test)

# Display
cv2.imshow("AOI Result V2", test)
cv2.imshow("Difference", thresh)

cv2.waitKey(0)
cv2.destroyAllWindows()
