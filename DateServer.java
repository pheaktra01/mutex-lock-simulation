package test2;

import java.net.*;
import java.io.*;

public class DateServer{
    public static void main(String[] args){
        try{
            System.out.println("DateServer is running...");
            ServerSocket sock = new ServerSocket(6013);

            while (true){
                Socket client = sock.accept();

                PrintWriter pout = new PrintWriter(client.getOutputStream(), true);

                pout.println(new java.util.Date().toString());

                client.close();
            } 

        } catch(IOException ioe){
                System.err.println(ioe);
            }
    }
}