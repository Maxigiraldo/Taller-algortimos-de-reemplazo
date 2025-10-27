from FIFO import FIFO
from OPT import OPT

def main():
    fifo = FIFO()
    opt = OPT()
    pages = "123124321532132143"
    print("FIFO Page Replacement:")
    fifo.add(pages)
    print(f"Total faults FIFO: {fifo.return_faults()}")
    print("\nOPT Page Replacement:")
    opt.add(pages)
    print(f"Total faults OPT: {opt.return_faults()}")

if __name__ == "__main__":
    main()