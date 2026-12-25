---
title: "How Does a Satellite See the Earth?"
date: 2026-11-14
category: "Remote Sensing"
summary: "A simple, friendly guide to how cameras on satellites and drones turn light into pictures."
tags: ["Remote Sensing", "Sensors", "Satellites"]
---

Open any online map, switch to satellite view, and you can find your own street. It feels normal now. But have you ever wondered how that picture was made?

The short answer: light from the ground enters a camera, lands on tiny detectors, and gets turned into numbers. Let's walk through it, one step at a time.

## 1. It starts with a lens

Think of the lens as the eye of the system. It collects light and bends it so it meets on the sensor. If the light meets in the right place, the picture is sharp. If not, it's blurry.

One thing about the lens matters a lot: its **focal length**.

- A **short** focal length sees a wide area, with less detail. It's like looking at a whole city from a hilltop.
- A **long** focal length sees a small area, with more detail. It's like looking at one house through binoculars.

Neither is better. It depends on what you want to see.

## 2. From light to numbers

![How light passes through a lens and filters, reaches the detectors and becomes digital numbers](/images/12-lens-sensor-filter-detector-ADC.png)
*From light to numbers. Source: UBC Geomatics open textbook.*

Behind the lens, three things happen:

1. **A filter** lets only one kind of light through, such as red, green or blue.
2. **A detector** catches that light and turns it into a small electrical signal.
3. **A converter** (called an ADC) turns the signal into a whole number.

In the figure, more light gives a bigger number. That's the secret: **a satellite image is really a big table of numbers**. Each little square, called a pixel, holds its own value. Your screen turns those numbers back into colours.

Satellites can also record light that our eyes can't see, such as near-infrared. Healthy plants reflect a lot of it, which helps us check on crops from space.

## 3. How the picture is built

A satellite is always moving, so it needs a smart way to collect the image. Two common designs are named after brooms.

### Push broom

![Push broom scanner filling an image one full row at a time](/images/12-push-broom.gif)
*Push broom: dark purple squares are being recorded now, light purple ones are already done. Armour, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), from the [UBC Geomatics open textbook](https://ubc-geomatics-textbook.github.io/geomatics-textbook/).*

A long line of detectors records a full row in one go. As the satellite moves forward, it adds row after row, like pushing a wide broom across the floor. Sentinel-2 and Landsat 8 work this way.

**Real example: photographing farms in the Nile Delta.** As Sentinel-2 flies over Egypt, about 786 km up, it records the ground row by row in a strip 290 km wide. Its sharpest pixels are 10 m across, enough to see the shapes of many fields. With its sister satellites, it comes back every few days, so we can watch crops grow through the season. Clouds can still block the view.

It has no scanning mirror, so there is less that can break.

### Whisk broom

![Whisk broom scanner filling an image a few pixels at a time, side to side](/images/12-whisk-broom.gif)
*Whisk broom: dark blue squares are being recorded now, light blue ones are already done. Armour, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), from the [UBC Geomatics open textbook](https://ubc-geomatics-textbook.github.io/geomatics-textbook/).*

Here, only a few detectors sweep from side to side, like sweeping with a small hand brush. It can cover a very wide area, but it needs moving parts. MODIS works this way.

**Real example: seeing the whole country at once.** MODIS, on NASA's Terra and Aqua satellites, sweeps a strip about 2,330 km wide, so all of Egypt can fit in one pass. The detail is much lower, with pixels from 250 m to 1 km. It is useful for big events such as dust storms, but too coarse to map a small field.

## 4. Why the edges look stretched

Shine a torch straight down at the floor and you get a small circle of light. Now tilt it. The circle stretches into a long oval.

A sensor does the same. Looking straight down, each pixel covers a small patch of ground. Looking far to the side, the same pixel covers a much bigger patch. So pixels near the edge of a wide image show less detail.

## 5. Keep the camera steady

The same idea matters for drones. When a drone tilts, its camera looks at the ground from an angle. Some areas get stretched, and some can hide behind hills.

![Drone camera tilting in different directions while flying over mountains](/images/12-aerial-bad.gif)
*Not ideal: the camera tilts with the drone. Source: UBC Geomatics open textbook.*

![Drone camera staying pointed straight down while flying over mountains](/images/12-aerial-good.gif)
*Better: the camera stays pointed straight down. Source: UBC Geomatics open textbook.*

A **gimbal**, a small moving mount, helps keep the camera pointing down even when the drone leans. The result is a cleaner map that is easier to work with.

## The big picture

A lens collects the light, detectors measure it, and a converter turns it into numbers. Motion then builds those numbers into an image. Next time you zoom in on a satellite map, you'll know what you're really looking at.

