# Hello World Intelligent Contract on GenLayer Studio Next

This repository contains `hello_world.py`, a simple GenLayer Intelligent Contract deployed on Studio Next.

- Contract address: `0xcc774aF617d729e0d343c723F35F40Db497f828e`
- Deployment transaction: `0x1c8b146cce8b00202afeb0a2627e0614d999187bba270c8594423601e1f17df2`
- Constructor argument: `"Hello, GenLayer!"`

The contract stores one string, exposes `get_storage()` as a public view method, and allows the stored value to be changed with the public write method `update_storage(new_storage)`.

## Why an Intelligent Contract is better than a regular smart contract

A regular smart contract can only execute deterministic logic over data already available on-chain. A GenLayer Intelligent Contract can read web data, understand natural language, and use validator consensus for subjective outcomes. That makes it possible to build contracts that judge real-world information, interpret unstructured text, and settle questions that a normal smart contract cannot evaluate by itself.
