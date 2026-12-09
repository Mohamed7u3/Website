Title

## How an Optical Remote Sensing System Sees the Earth

**Date**

2026-11-14

**Category**

Remote Sensing

**Summary**

From lens to pixel: how focal length, sensor design, field of view and scanner type decide what a satellite image shows, with a worked swath and pixel-size example in Python.

**Tags**

Remote Sensing, Sensors, Optics, Python

Every satellite image starts as light that passed through a lens, landed on a detector and was turned into a number. This article follows that path step by step and ends with the geometry that explains why pixels at the edge of a wide scan cover much more ground than pixels at nadir.

### 1. The lens: focal length decides the view

A lens bends (refracts) incoming light so that it comes into focus at a single point. For an image to be sharp, that point has to fall exactly on the recording surface. Two properties describe the result:

Focal length (f): the distance from the lens centre to the point where the light is focused.
Optical power: the reciprocal of the focal length, 1/f. A strong lens bends light sharply and has a short focal length.

The shape of the lens sets its focal length. A convex surface converges light, and a concave one spreads it out. For a thick lens made of two spherical surfaces, the lensmaker's equation connects the focal length to the lens geometry:

text
1/f = (n - 1) * [ 1/R1 - 1/R2 + ((n - 1) * d) / (n * R1 * R2) ]

where n is the refractive index of the glass, R1 and R2 are the radii of curvature of the front and back surfaces, and d is the thickness of the lens.

What matters in practice is the trade-off:

Focal length	Magnification	Field of view	Typical use
Short	Low	Wide	Wide-area monitoring
Long	High	Narrow	Fine detail on a small area

The same scene photographed with two different focal lengths looks different: the long lens makes distant objects look larger and shows less of the surroundings. Remote sensing instruments are designed around this choice.
![Comparison of short and long focal lengths](/images/12-focus_example_humaneye.gif)
2. The sensor: from photons to digital numbers

Behind the lens, the sensor records how much radiation arrives. Most sensors contain the same three elements:

A filter that lets through only the wavelength range of interest, for example near-infrared.
An array of detectors. Each detector measures the radiation arriving at one location, and that location becomes one pixel.
An analog-to-digital converter (ADC) that turns the electrical charge from each detector into an integer, the digital number stored in the raster.

So an image is a grid of detector readings. Everything we do later, such as band maths, classification and time series, starts from these numbers.

3. Field of view and IFOV

Two angles describe what the instrument can see:

Field of view (FOV): the total angle the system covers across its whole range of motion.
Instantaneous field of view (IFOV): the angle seen by a single detector at one moment.

The FOV controls how wide the image is, and the IFOV controls how detailed it is. If the sensor is at height H above the ground, the width of the strip it images, called the swath width (W), is:

text
W = 2 * H * tan(theta + beta / 2)

where theta is the half scan angle (the angle from nadir to the edge of the scan) and beta is the IFOV. The ground footprint of a single pixel at nadir is approximately H * tan(beta).

4. Three ways to build an image

How the detectors are arranged and moved gives three scanner designs:

Design	How it works	Moving parts	Examples
Push broom	A line of detectors across the track. The platform's forward motion builds the image line by line (along-track).	Platform only	Sentinel-2 MSI, Landsat 8 OLI
Whisk broom	One or a few detectors swept from side to side by a mirror or rotating telescope (cross-track) while the platform moves forward.	Platform and scanning mechanism	MODIS, Landsat 7 ETM+, VIIRS
Staring array	A two-dimensional grid of detectors captures the whole frame at once.	None needed	Ordinary digital cameras

Push broom sensors have no scanning mechanism that can fail, which is a big advantage when the instrument is hundreds of kilometres up and cannot be repaired. Whisk broom sensors can cover a very wide swath with a small detector array.

5. Why edge pixels are larger: the bow-tie effect

At nadir, the sensor looks straight down and one detector covers a small patch of ground. Toward the edge of a wide scan, the line of sight hits the ground at a steep angle, so the same IFOV spreads over a much longer stretch of ground. This is the bow-tie effect.

Using the same flat-ground geometry as above:

text
nadir pixel size = H * tan(beta)
edge pixel size  = H * [ tan(theta + beta/2) - tan(theta - beta/2) ]

Here is a short Python function for it, with an illustrative sensor at 829 km altitude, a 56.28° half scan angle and a 0.05° IFOV:

python
import math

def pixel_size_km(H, theta_deg, ifov_deg):
    """Cross-track ground size of one pixel (flat-ground approximation)."""
    t = math.radians
    if theta_deg == 0:
        return H * math.tan(t(ifov_deg))
    return H * (math.tan(t(theta_deg + ifov_deg / 2)) - math.tan(t(theta_deg - ifov_deg / 2)))

H, ifov = 829, 0.05
nadir = pixel_size_km(H, 0, ifov)

for theta in (0, 20, 40, 56.28):
    size = pixel_size_km(H, theta, ifov)
    print(f"{theta:>5}°  {size:.2f} km  x{size / nadir:.2f}")

Output:

text
    0°  0.72 km  x1.00
   20°  0.82 km  x1.13
   40°  1.23 km  x1.70
56.28°  2.35 km  x3.24

The growth is slow near nadir and then accelerates. At a 56° half scan angle, a pixel covers more than three times the ground distance of a nadir pixel. Roughly, the stretch factor follows 1 / cos²(theta).

[!Note] This is a flat-ground model. On the real, curved Earth, the stretch at the edge of a wide scan is even larger. Wide-swath products therefore need geometric correction and resampling before pixels can be compared across the scene.

Why this matters for data work
When you compare pixels from the edge and the centre of a wide-swath scene, they do not describe equal ground areas.
The sensor type tells you what artefacts to expect: stripe patterns in some whisk broom data, and detector-to-detector differences in push broom data.
Spatial resolution quoted in a product description usually refers to nadir.
Source and further reading

This article is my own explanation, based on Chapter 10, Remote Sensing Systems, by Claire Armour and Paul Pickell, from the UBC Geomatics open textbook (https://ubc-geomatics-textbook.github.io/geomatics-textbook/). The worked example uses my own illustrative numbers. If you reuse figures from the book, follow the licence stated under each figure.