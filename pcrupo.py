Prog1

import java.util.Scanner;
public class CaesarCipher 
{
 // Encrypts text using Caesar Cipher
 public static String encrypt(String text, int Key) 
 {
 StringBuilder result = new StringBuilder();
 for (int i = 0; i < text.length(); i++) 
 {
 char ch = text.charAt(i);
 if (Character.isUpperCase(ch)) 
 {
 // Uppercase letters (A–Z)
 char c = (char) ((ch + Key - 'A') % 26 + 'A');
 result.append(c);
 } 
 else if (Character.isLowerCase(ch)) 
 {
 // Lowercase letters (a–z)
 char c = (char) ((ch + Key - 'a') % 26 + 'a');
 result.append(c);
 } 
 else {
 // Non-alphabetic characters remain unchanged
 result.append(ch);
 }
 }
 return result.toString();
 }
 
 // Decrypts text using Caesar Cipher
 public static String decrypt(String text, int Key) 
 {
 // Decryption is just encryption with (26 - shift)
 return encrypt(text, 26 - Key);
 }
 
 // Main function
 public static void main(String[] args) 
 {
 Scanner sc = new Scanner(System.in);
 System.out.print("Enter the message: ");
 String message = sc.nextLine();
 System.out.print("Enter the key: ");
 int Key = sc.nextInt();

 // Encryption
 String encrypted = encrypt(message, Key);
 System.out.println("Encrypted Message: " + encrypted);
 // Decryption
 String decrypted = decrypt(encrypted, Key);
 System.out.println("Decrypted Message: " + decrypted);
 sc.close();
 }
}

Prog2

import java.util.Scanner;
public class HillCipher {
 static int[][] key = {{3, 3}, {2, 5}};
 static int[][] inverseKey = {{15, 17}, {20, 9}}; // modulo 26 inverse
 
 public static String encrypt(String msg) {
 msg = msg.toUpperCase().replaceAll("[^A-Z]", "");
 if (msg.length() % 2 != 0) msg += "X";
 StringBuilder cipher = new StringBuilder();
 
 for (int i = 0; i < msg.length(); i += 2) {
 int x1 = msg.charAt(i) - 'A';
 int x2 = msg.charAt(i+1) - 'A';
 int y1 = (key[0][0]*x1 + key[0][1]*x2) % 26;
 int y2 = (key[1][0]*x1 + key[1][1]*x2) % 26;
 cipher.append((char)(y1 + 'A')).append((char)(y2 + 'A'));
 }
 return cipher.toString();
 }
 
 public static String decrypt(String msg) {
 StringBuilder plain = new StringBuilder();
 for (int i = 0; i < msg.length(); i += 2) {
 int x1 = msg.charAt(i) - 'A';
 int x2 = msg.charAt(i+1) - 'A';
 int y1 = (inverseKey[0][0]*x1 + inverseKey[0][1]*x2) % 26;
 int y2 = (inverseKey[1][0]*x1 + inverseKey[1][1]*x2) % 26;
plain.append((char)(y1 + 'A')).append((char)(y2 + 'A'));
 }
 return plain.toString();
 }
 
 public static void main(String[] args) {
 Scanner sc = new Scanner(System.in);
 System.out.print("Enter message: ");
 String msg = sc.nextLine();
 String encrypted = encrypt(msg);
 System.out.println("Encrypted: " + encrypted);
 System.out.println("Decrypted: " + decrypt(encrypted));
 }
}

Prog3
program 3


import java.util.*;

public class PlayfairCipherUserInput 
{
    private static char[][] matrix = new char[5][5];

    // Step 1: Generate 5x5 Playfair Matrix
    private static void generateMatrix(String key) {
        key = key.toUpperCase().replaceAll("J", "I"); // Treat I and J as same
        StringBuilder sb = new StringBuilder();
        boolean[] used = new boolean[26];

        for (char c : key.toCharArray()) 
{
            if (c < 'A' || c > 'Z') continue;
            if (c == 'J') c = 'I';
            if (!used[c - 'A']) 
{
                sb.append(c);
                used[c - 'A'] = true;
            }
        }

        for (char c = 'A'; c <= 'Z'; c++) 
{
            if (c == 'J') continue;
            if (!used[c - 'A']) 
{
                sb.append(c);
                used[c - 'A'] = true;
            }
        }

        int index = 0;
        for (int row = 0; row < 5; row++) 
{
            for (int col = 0; col < 5; col++) 
  {
                matrix[row][col] = sb.charAt(index++);
            }
        }
    }

    // Step 2: Find letter position
    private static int[] findPosition(char c) 
  {
        if (c == 'J') c = 'I';
        for (int row = 0; row < 5; row++) 
{
            for (int col = 0; col < 5; col++) 
   {
                if (matrix[row][col] == c) 
{
                    return new int[]{row, col};
                }
            }
        }
        return null;
    }

    // Step 3: Make digraphs
    private static List<String> makePairs(String text) 
   {
        text = text.toUpperCase().replaceAll("[^A-Z]", "").replaceAll("J", "I");
        List<String> pairs = new ArrayList<>();

        for (int i = 0; i < text.length(); i++) 
      {
            char a = text.charAt(i);
            char b = (i + 1 < text.length()) ? text.charAt(i + 1) : 'X';

            if (a == b) 
{
                pairs.add("" + a + 'X');
            } 
           else 
           {
                pairs.add("" + a + b);
                i++;
            }
        }

        if (pairs.get(pairs.size() - 1).length() == 1) 
       {
            pairs.set(pairs.size() - 1, pairs.get(pairs.size() - 1) + "X");
        }
        return pairs;
    }

    // Step 4: Encrypt pair
    private static String encryptPair(String pair) 
   {
        char a = pair.charAt(0);
        char b = pair.charAt(1);
        int[] posA = findPosition(a);
        int[] posB = findPosition(b);

        if (posA[0] == posB[0]) 
       { // same row
            return "" + matrix[posA[0]][(posA[1] + 1) % 5] +
                         matrix[posB[0]][(posB[1] + 1) % 5];
        }
        else if (posA[1] == posB[1]) 
         { // same column
            return "" + matrix[(posA[0] + 1) % 5][posA[1]] +
                         matrix[(posB[0] + 1) % 5][posB[1]];
        } 
else 
{ // rectangle
            return "" + matrix[posA[0]][posB[1]] + matrix[posB[0]][posA[1]];
        }
    }

    // Step 5: Decrypt pair
    private static String decryptPair(String pair) 
   {
        char a = pair.charAt(0);
        char b = pair.charAt(1);
        int[] posA = findPosition(a);
        int[] posB = findPosition(b);

        if (posA[0] == posB[0]) 
{ // same row
            return "" + matrix[posA[0]][(posA[1] + 4) % 5] +
                         matrix[posB[0]][(posB[1] + 4) % 5];
        } 
else if (posA[1] == posB[1]) 
{ // same column
            return "" + matrix[(posA[0] + 4) % 5][posA[1]] +
                         matrix[(posB[0] + 4) % 5][posB[1]];
        } 
else 
{ // rectangle
            return "" + matrix[posA[0]][posB[1]] +
                         matrix[posB[0]][posA[1]];
        }
    }

    public static void main(String[] args) 
{
        Scanner sc = new Scanner(System.in);

        // Take keyword
        System.out.print("Enter keyword: ");
        String keyword = sc.nextLine();

        // Take plaintext
        System.out.print("Enter plaintext: ");
        String plaintext = sc.nextLine();

        // Generate matrix
        generateMatrix(keyword);
        System.out.println("\nPlayfair 5x5 Matrix:");
        for (int i = 0; i < 5; i++) 
       {
            System.out.println(Arrays.toString(matrix[i]));
        }

        // Make pairs
        List<String> pairs = makePairs(plaintext);
        System.out.println("\nPlaintext pairs: " + pairs);

        // Encrypt
        StringBuilder encrypted = new StringBuilder();
        for (String pair : pairs) 
       {
            encrypted.append(encryptPair(pair));
        }
        System.out.println("Encrypted text: " + encrypted);

        // Decrypt
        List<String> encPairs = makePairs(encrypted.toString());
        StringBuilder decrypted = new StringBuilder();
        for (String pair : encPairs) 
       {
            decrypted.append(decryptPair(pair));
        }
        System.out.println("Decrypted text: " + decrypted);

        sc.close();
    }
}

Prog4

4. Vigenere Cipher (Encryption & Decryption)




import java.util.Scanner;

public class VigenereCipher {
    public static String encrypt(String text, String key) {
        StringBuilder result = new StringBuilder();
        key = key.toUpperCase();
        int n = key.length();
        for (int i = 0; i < text.length(); i++) {
            char c = text.charAt(i);
            if (Character.isLetter(c)) {
                char base = Character.isUpperCase(c) ? 'A' : 'a';
                int shift = key.charAt(i % n) - 'A';
                result.append((char) ((c - base + shift) % 26 + base));
            } else {
                result.append(c);
            }
        }
        return result.toString();
    }
    
    public static String decrypt(String text, String key) {
        StringBuilder result = new StringBuilder();
        key = key.toUpperCase();
        int n = key.length();
        for (int i = 0; i < text.length(); i++) {
            char c = text.charAt(i);
            if (Character.isLetter(c)) {
                char base = Character.isUpperCase(c) ? 'A' : 'a';
                int shift = key.charAt(i % n) - 'A';
                result.append((char) ((c - base - shift + 26) % 26 + base));
            } else {
                result.append(c);
            }
        }
        return result.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter text: ");
        String text = sc.nextLine();
        System.out.print("Enter key: ");
        String key = sc.nextLine();
        
        String encrypted = encrypt(text, key);
        System.out.println("Encrypted: " + encrypted);
        System.out.println("Decrypted: " + decrypt(encrypted, key));
    }
}

Prog 5a

5. Write a program to implement Rail fence - Row and column transposition technique.import java.util.*;

public class RailFenceCipher {
    public static String encrypt(String text, int key) {
        char[][] rail = new char[key][text.length()];
        for (char[] row : rail)
            Arrays.fill(row, ' ');
        
        boolean dirDown = false;
        int row = 0, col = 0; 
        
        for (char c : text.toCharArray()) {
            if (row == 0 || row == key - 1)
                dirDown = !dirDown;
            rail[row][col++] = c;
            row += dirDown ? 1 : -1;
        }
        
        StringBuilder result = new StringBuilder();
        for (int i = 0; i < key; i++)
            for (int j = 0; j < text.length(); j++)
                if (rail[i][j] != '
') result.append(rail[i][j]);
        
        return result.toString();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter text: ");
        String text = sc.nextLine();
        System.out.print("Enter key: ");
        int key = sc.nextInt();
        System.out.println("Encrypted: " + encrypt(text, key));
    }
}

Prog 5b

import java.util.*;

public class TranspositionCipher {

    // Function for Row Transposition Encryption
    public static String rowTranspositionEncrypt(String text, String key) {
        text = text.replaceAll("\\s+", ""); // remove spaces
        int rowLen = key.length();

        // Padding with X if necessary
        while (text.length() % rowLen != 0) {
            text += "X";
        }

        // Build matrix row-wise
        int rows = text.length() / rowLen;
        char[][] matrix = new char[rows][rowLen];
        int k = 0;
        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < rowLen; j++) {
                matrix[i][j] = text.charAt(k++);
            }
        }

        // Order of key
        Character[] keyArr = new Character[key.length()];
        for (int i = 0; i < key.length(); i++) {
            keyArr[i] = key.charAt(i);
        }
        Character[] sortedKey = keyArr.clone();
        Arrays.sort(sortedKey);

        // Encrypt column-wise as per sorted key
        StringBuilder encrypted = new StringBuilder();
        for (char c : sortedKey) {
            int col = key.indexOf(c);
            for (int i = 0; i < rows; i++) {
                encrypted.append(matrix[i][col]);
            }
        }
        return encrypted.toString();
    }

    // Function for Column Transposition Encryption
    public static String columnTranspositionEncrypt(String text, String key) {
        text = text.replaceAll("\\s+", ""); // remove spaces
        int colLen = key.length();

        // Padding with X if necessary
        while (text.length() % colLen != 0) {
            text += "X";
        }

        // Build matrix row-wise
        int rows = text.length() / colLen;
        char[][] matrix = new char[rows][colLen];
        int k = 0;
        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < colLen; j++) {
                matrix[i][j] = text.charAt(k++);
            }
        }

        // Order of key
        Character[] keyArr = new Character[key.length()];
        for (int i = 0; i < key.length(); i++) {
            keyArr[i] = key.charAt(i);
        }
        Character[] sortedKey = keyArr.clone();
        Arrays.sort(sortedKey);

        // Encrypt column-wise
        StringBuilder encrypted = new StringBuilder();
        for (char c : sortedKey) {
            int col = key.indexOf(c);
            for (int i = 0; i < rows; i++) {
                encrypted.append(matrix[i][col]);
            }
        }
        return encrypted.toString();
    }

    // Main Method
    public static void main(String[] args) {
        String plaintext = "INFORMATIONSECURITY";
        String rowKey = "3142";   // Example key for row transposition
        String colKey = "4312";   // Example key for column transposition

        System.out.println("Plaintext: " + plaintext);
        System.out.println("Row Transposition Encryption: " + rowTranspositionEncrypt(plaintext, rowKey));
        System.out.println("Column Transposition Encryption: " + columnTranspositionEncrypt(plaintext, colKey));
    }
}

Prog6

import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.SecretKeySpec;
import java.util.Base64;
import java.util.Scanner;

public class DESDemo {
    public static void main(String[] args) {
        try {
            Scanner sc = new Scanner(System.in);
            System.out.print("Enter text to encrypt: ");
            String plainText = sc.nextLine();

            // Step 1: Generate a DES key
            KeyGenerator keyGen = KeyGenerator.getInstance("DES");
            SecretKey secretKey = keyGen.generateKey();

            // Step 2: Create Cipher instance for DES
            Cipher desCipher = Cipher.getInstance("DES/ECB/PKCS5Padding");

            // Step 3: Encryption (Substitution + Transposition happens internally)
            desCipher.init(Cipher.ENCRYPT_MODE, secretKey);
            byte[] encryptedBytes = desCipher.doFinal(plainText.getBytes());
            String encryptedText = Base64.getEncoder().encodeToString(encryptedBytes);

            // Step 4: Decryption
            desCipher.init(Cipher.DECRYPT_MODE, secretKey);
            byte[] decryptedBytes = desCipher.doFinal(encryptedBytes);
            String decryptedText = new String(decryptedBytes);

            // Display Results
            System.out.println("\n----- DES Encryption Demonstration -----");
            System.out.println("Original Text     : " + plainText);
            System.out.println("Encrypted Text    : " + encryptedText);
            System.out.println("Decrypted Text    : " + decryptedText);
            System.out.println("----------------------------------------");

            // Display Key (Base64 encoded for readability)
            String encodedKey = Base64.getEncoder().encodeToString(secretKey.getEncoded());
            System.out.println("Secret Key (Base64): " + encodedKey);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}

Prog 7

Program-7 RSA Algorithm


import java.math.BigInteger;
import java.util.Random;

public class RSA {
    private BigInteger n, d, e;
    private int bitlen = 1024;

    public RSA() {
        Random r = new Random();
        BigInteger p = BigInteger.probablePrime(bitlen, r);
        BigInteger q = BigInteger.probablePrime(bitlen, r);
        n = p.multiply(q);
        BigInteger phi = p.subtract(BigInteger.ONE).multiply(q.subtract(BigInteger.ONE));
        e = BigInteger.valueOf(65537);
        d = e.modInverse(phi);
    }

    public synchronized String encrypt(String message) {
        return new BigInteger(message.getBytes()).modPow(e, n).toString();
    }

    public synchronized String decrypt(String message) {
        return new String(new BigInteger(message).modPow(d, n).toByteArray());
    }

    public static void main(String[] args) {
        RSA rsa = new RSA();
        String text = "HELLO";
        String enc = rsa.encrypt(text);
        String dec = rsa.decrypt(enc);
        System.out.println("Original: " + text);
        System.out.println("Encrypted: " + enc);
        System.out.println("Decrypted: " + dec);
    }
}

Prog 8

Diffie–Hellman Key Exchange in Java
import java.util.Scanner;
import java.math.BigInteger;

public class DiffieHellman {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        // Step 1: Both parties agree on a common prime number (P) and base (G)
        System.out.print("Enter a prime number (P): ");
        BigInteger P = sc.nextBigInteger();

        System.out.print("Enter a primitive root modulo P (G): ");
        BigInteger G = sc.nextBigInteger();

        // Step 2: Alice chooses her private key (a)
        System.out.print("Enter Alice's private key (a): ");
        BigInteger a = sc.nextBigInteger();

        // Step 3: Bob chooses his private key (b)
        System.out.print("Enter Bob's private key (b): ");
        BigInteger b = sc.nextBigInteger();

        // Step 4: Alice computes A = G^a mod P
        BigInteger A = G.modPow(a, P);

        // Step 5: Bob computes B = G^b mod P
        BigInteger B = G.modPow(b, P);

        // Step 6: Exchange public keys A and B
        System.out.println("\nPublic keys exchanged:");
        System.out.println("Alice sends A = " + A);
        System.out.println("Bob sends B = " + B);

        // Step 7: Each computes the shared secret key
        BigInteger secretKeyA = B.modPow(a, P); // Alice computes
        BigInteger secretKeyB = A.modPow(b, P); // Bob computes

        System.out.println("\nShared Secret Key computed by Alice: " + secretKeyA);
        System.out.println("Shared Secret Key computed by Bob:   " + secretKeyB);

        // Step 8: Both secret keys must be identical
        if (secretKeyA.equals(secretKeyB)) {
            System.out.println("\n Key Exchange Successful! Shared Secret Key = " + secretKeyA);
        } else {
            System.out.println("\nKey Exchange Failed. Keys do not match.");
        }

        sc.close();
    }
}