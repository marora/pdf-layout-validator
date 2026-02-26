#!/usr/bin/env python3
"""
Download public datasets for testing.
Usage:
    python scripts/download_datasets.py --dataset commonforms --limit 100
"""
import argparse
from datasets import load_dataset

DATASETS = {
    "commonforms": "jbarrow/CommonForms",
    "doclaynet": "ds4sd/DocLayNet",
    "docbank": "doc-analysis/DocBank"
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", required=True, choices=DATASETS.keys())
    parser.add_argument("--limit", type=int, default=100, help="Number of samples to download")
    args = parser.parse_args()
    
    print(f"Downloading {args.dataset} (limit: {args.limit})...")
    dataset = load_dataset(DATASETS[args.dataset], split=f"train[:{args.limit}]")
    dataset.save_to_disk(f"data/external/{args.dataset}")
    print(f"Downloaded to data/external/{args.dataset}")

if __name__ == "__main__":
    main()
