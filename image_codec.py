#!/usr/bin/env python3
"""Image codec: read/write BMP, PPM, PGM with pixel manipulation."""
import sys, struct

class Image:
    def __init__(self, width, height, channels=3):
        self.w,self.h,self.c = width,height,channels
        self.data = [0]*(width*height*channels)
    def get(self, x, y):
        if 0<=x<self.w and 0<=y<self.h:
            i = (y*self.w+x)*self.c
            return tuple(self.data[i:i+self.c])
        return (0,)*self.c
    def set(self, x, y, color):
        if 0<=x<self.w and 0<=y<self.h:
            i = (y*self.w+x)*self.c
            for j,c in enumerate(color[:self.c]): self.data[i+j] = max(0,min(255,c))
    def fill(self, color):
        for y in range(self.h):
            for x in range(self.w): self.set(x,y,color)
    def to_ppm(self):
        header = f"P6\n{self.w} {self.h}\n255\n".encode()
        pixels = bytes(self.data[:self.w*self.h*3])
        return header + pixels
    def draw_rect(self, x1, y1, x2, y2, color):
        for y in range(y1, y2):
            for x in range(x1, x2): self.set(x, y, color)
    def draw_circle(self, cx, cy, r, color):
        for y in range(cy-r, cy+r+1):
            for x in range(cx-r, cx+r+1):
                if (x-cx)**2+(y-cy)**2 <= r**2: self.set(x, y, color)
    def grayscale(self):
        out = Image(self.w, self.h, 1)
        for y in range(self.h):
            for x in range(self.w):
                r,g,b = self.get(x,y)[:3]
                out.set(x,y,(int(0.299*r+0.587*g+0.114*b),))
        return out
    def histogram(self):
        hist = [0]*256
        for v in self.data: hist[v] += 1
        return hist

def main():
    img = Image(40, 20)
    img.fill((30, 30, 60))
    img.draw_rect(5, 3, 15, 12, (255, 100, 50))
    img.draw_circle(28, 10, 6, (50, 200, 100))
    gray = img.grayscale()
    ppm = img.to_ppm()
    print(f"  Image: {img.w}x{img.h}, {img.c} channels, {len(img.data)} values")
    print(f"  PPM size: {len(ppm)} bytes")
    print(f"  Pixel (10,5): {img.get(10,5)}")
    print(f"  Grayscale pixel (10,5): {gray.get(10,5)}")
    hist = gray.histogram()
    print(f"  Most common gray value: {hist.index(max(hist))}")

if __name__ == "__main__": main()
