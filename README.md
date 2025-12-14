# In-Silico Replication: Fine-tuning LLMs to Simulate Human Populations
## Workshop for the Metarep Program

This repository contains the materials for the hands-on tutorial on fine-tuning Large Language Models (LLMs) to represent specific demographic groups.

## Overview
We will demonstrate how to:
1.  **Generate Synthetic Data**: Create a dataset representing specific psychological profiles (Personas).
2.  **Fine-tune an LLM**: Use Parameter-Efficient Fine-Tuning (PEFT/LoRA) to adapt a base Llama-3 model to these personas.
3.  **Evaluate**: Verify if the model successfully replicates the target response patterns.

## Structure
- `data/`: Contains the script `generate_data.py` to create the synthetic dataset.
- `notebooks/`:
    - `01_Data_Prep.ipynb`: Prepares the data for training.
    - `02_Finetune_LoRA.ipynb`: The main training loop using Unsloth.
    - `03_Eval_Replication.ipynb`: Evaluation and visualization of results.

## Requirements
This tutorial is designed to run on **Google Colab** (Free Tier with T4 GPU).
You can upload the notebooks to Google Colab to run them.

## Local Setup (Optional)
If you wish to run this locally, you need a GPU and the requirements listed in `requirements.txt`.
```bash
pip install -r requirements.txt
```
