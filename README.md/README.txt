# Deep Learning Image Classifier using PyTorch

## Overview
This project implements an Image Classification system using Deep Learning Convolutional Neural Networks (CNN) built with PyTorch.

## Deep Learning Pipeline
Image → CNN Model → Feature Extraction → Classification → Output

## Model Used
- Convolutional Neural Network (CNN)
- Deep Learning
- PyTorch Framework

## Tech Stack
- Python
- PyTorch
- Deep Learning
- FastAPI
- Computer Vision

## API Endpoints
| Endpoint | Method | Description |
|---------|--------|-------------|
| / | GET | Check API |
| /classify | POST | Classify image |

## Example Request
POST /classify
{
  "image_name": "cat.jpg"
}

## Example Response
{
  "image": "cat.jpg",
  "predicted_class": "cat"
}

## Use Cases
- Image Recognition
- Medical Imaging
- Autonomous Vehicles
- Face Recognition
- Object Classification

## Future Improvements
- Train on custom dataset
- Improve accuracy
- Deploy on AWS GPU
- Real-time classification

## Author
Madhan Sivakumar