class Observer:
    def __init__(self):
        self.observers = []
    
    def subscribe(self, callback):
        self.observers.append(callback)
    
    def unsubscribe(self, callback):
        if callback in self.observers:
            self.observers.remove(callback)
    
    def notify(self, *args, **kwargs):
        for observer in self.observers:
            observer(*args, **kwargs)
    
    def clear(self):
        self.observers.clear()
    
    def count(self):
        return len(self.observers)
