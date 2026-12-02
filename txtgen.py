#!/usr/bin/env python3
import argparse
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

def generate_text(count):
    logger.info("Generating text with count=%d", count)
    return str("lorem ipsum " * count)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=1)
    args = parser.parse_args()
    logger.info("Starting text generation")
    print(generate_text(args.count))

if __name__ == "__main__":
    main()
    
"# TODO: add help text" 
# log added
