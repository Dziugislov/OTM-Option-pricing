# Taleb Deep OTM Option Pricing

This is a short illustrative project implementing Nassim Taleb’s relative-pricing formulas for deep out-of-the-money options under power-law tails.  
The aim is not full empirical validation, but a simple implementation and visualization of how tail-sensitive option prices behave across strikes.

## Motivation

My interest in fat-tailed distributions began with the work of Nassim Taleb and Benoît Mandelbrot.  
The idea of lucrative returns from buying far OTM options and a theoretical aspect of modelling financial markets motivated me to explore option pricing outside the standard Gaussian framework. 


## What it does

- prices deep OTM calls from an anchor call price
- prices deep OTM puts from an anchor put price
- visualizes how prices change across strikes
- shows sensitivity to the tail exponent `alpha`

## Model used

This project implements:

- **Result 2** for OTM calls
- **Result 3** for OTM puts

from Taleb’s option-pricing chapter on power-law tails. The setup requires **`alpha > 1`**. 

## Files

- `taleb_otm_pricing.py` — pricing functions
- `main.ipynb` — simple notebook with examples and graphs

## Notes

This is an illustrative implementation using synthetic inputs.  
It is **not** a full empirical validation against historical option market data.

## Reference

Nassim Nicholas Taleb, Statistical consequences of fat tails, option-pricing chapter, formulas (27.6) and (27.7). 