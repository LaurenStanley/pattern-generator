import cv2
    
def main():
    img = cv2.imread('spock.jpg')
    cv2.imshow("Spock", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()