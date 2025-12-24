package test3;

public class Bank implements Runnable {

    static int balance = 0;
    static final Object lock = new Object();

    public void deposit() {
        balance += 100;
    }

    public void withdraw() {
        balance -= 100;
    }

    public int getValue() {
        return balance;
    }

    @Override
    public void run() {
        synchronized (lock) {
            deposit();
            System.out.println(
                "Value for Thread after deposit "
                + Thread.currentThread().getName() + " " + getValue()
            );

            withdraw();
            System.out.println(
                "Value for Thread after withdraw "
                + Thread.currentThread().getName() + " " + getValue()
            );
        }
    }
}
