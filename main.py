import time

class ClawMachine:
    def __init__(self, name='dr.claw'):
        self.name = name
        self.position = (0, 0)
        self.claw_open = True

    def move(self, x, y):
        self.position = (x, y)
        print(f'Moved to position: {self.position}')

    def drop(self):
        self.claw_open = False
        print('Claw dropped!')
        time.sleep(1)
        self.claw_open = True
        print('Claw opened.')

    def status(self):
        print(f'Machine: {self.name}')
        print(f'Position: {self.position}')
        state = "open" if self.claw_open else "closed"
        print(f'Claw: {state}')

if __name__ == '__main__':
    machine = ClawMachine()
    machine.status()
    machine.move(3, 5)
    machine.drop()
