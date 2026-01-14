import threading
import time

balances = [1000, 1000]

lock = [
    threading.Semaphore(1),
    threading.Semaphore(1)
]

def transfer_deadlock(account1, account2, amount):
    print(f"{threading.current_thread().name} waiting for lock[{account1}]")
    lock[account1].acquire()

    time.sleep(1)

    print(f"{threading.current_thread().name} waiting for lock[{account2}]")
    lock[account2].acquire()

    balances[account1] -= amount
    balances[account2] += amount

    lock[account2].release()
    lock[account1].release()

def transfer_safe(account1, account2, amount):
    first = min(account1, account2)
    second = max(account1, account2)

    lock[first].acquire()
    lock[second].acquire()

    balances[account1] -= amount
    balances[account2] += amount

    lock[second].release()
    lock[first].release()

    print(f"{threading.current_thread().name} completed transfer")

def run_deadlock():
    t1 = threading.Thread(target=transfer_deadlock, name="Thread-1", args=(0, 1, 100))
    t2 = threading.Thread(target=transfer_deadlock, name="Thread-2", args=(1, 0, 200))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

def run_safe():
    t1 = threading.Thread(target=transfer_safe, name="Thread-1", args=(0, 1, 100))
    t2 = threading.Thread(target=transfer_safe, name="Thread-2", args=(1, 0, 200))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Final balances:", balances)

#run_deadlock()
run_safe()
