class OPT:
    def __init__(self):
        self.queue = []
        self.faults = 0

    def add(self, pages, cells):
        '''
        Adds pages to the OPT queue and counts page faults.
        
        Args:
            pages (string): String with pages to be added.
        '''
        for i, p in enumerate(pages):
            if p in self.queue:
                print(f"Page {p} in the queue.")
            elif len(self.queue) < cells:
                self.queue.append(p)
                self.faults += 1
            else:
                future = pages[i+1:]
                farthest_index = -1
                page_to_remove = None

                for page in self.queue:
                    if page not in future:
                        page_to_remove = page
                        break
                    else:
                        idx = future.index(page)
                        if idx > farthest_index:
                            farthest_index = idx
                            page_to_remove = page

                self.queue.remove(page_to_remove)
                self.queue.append(p)
                self.faults += 1
                print(f"Replace {page_to_remove} for {p}")

            print(f"Current queue: {self.queue}")

    def return_faults(self):
        '''
        Returns the number of page faults.
        
        Returns:
            int: Number of page faults.
        '''
        return self.faults
