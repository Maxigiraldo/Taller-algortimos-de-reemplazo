from FIFO import FIFO
from OPT import OPT
from BIT import BIT

def main():
    fifo = FIFO()
    opt = OPT()
    bit = BIT()
    pages = "123124321532132143"
    print("FIFO Page Replacement:")
    fifo.add(pages)
    print(f"Total faults FIFO: {fifo.return_faults()}\n")
    print("\nOPT Page Replacement:")
    opt.add(pages)
    print(f"Total faults OPT: {opt.return_faults()}\n")
    print("\nBIT Page Replacement:")
    bit.add(pages)
    print(f"Total faults BIT: {bit.return_faults()}\n")

if __name__ == "__main__":
    main()