#include <stdio.h>
#include <string.h>
#include <time.h>

void tea_encrypt(unsigned long* v, unsigned long* k) {
    unsigned long v0=v[0], v1=v[1], sum=0, i;
    unsigned long delta=0x9e3779b9;   
    unsigned long k0=k[0], k1=k[1], k2=k[2], k3=k[3]; 
    for (i=0; i < 32; i++) {
    sum += delta;
    v0 += (v1<<4)+k0 ^ v1+sum ^ (v1>>5)+k1;
    v1 += (v0<<4)+k2 ^ v0+sum ^ (v0>>5)+k3;     
    }
    v[0]=v0; v[1]=v1;
}

// key: 128-bit
void cfb_tea_encrypt(int bits, const char* id, unsigned long* key) {
    unsigned long iv[2] = {0x6D2A7B91, 0x4F1C8E35}; 
    int len = strlen(id);
    
    for (int i = 0; i < len; i++) {
        unsigned char current_char = (unsigned char)id[i];
        
        for (int b = 0; b <= 8 - bits; b += bits) {
            unsigned long temp_iv[2] = {iv[0], iv[1]};
            tea_encrypt(temp_iv, key);

            unsigned char key_stream = (temp_iv[0] >> (32 - bits)) & ((1 << bits) - 1);
            unsigned char plain_bits = (current_char >> (8 - bits - b)) & ((1 << bits) - 1);
            unsigned char cipher_bits = plain_bits ^ key_stream;
            iv[0] = (iv[0] << bits) | (iv[1] >> (32 - bits));
            iv[1] = (iv[1] << bits) | (cipher_bits & ((1 << bits) - 1));
        }
    }
}

int main() {
    char student_id[] = "8769217"; 
    unsigned long key[4] = {0x2D4A6B8C, 0x7193A5E2, 0x8B0C4D2F, 0x6E5137A4};
    const int iterations = 10000; 

    // ===== Part 2: 2-bit CFB =====
    printf("===> Running 2-bit CFB %d times\n", iterations);
    clock_t start2bits = clock();
    for(int i = 0; i < iterations; i++) {
        cfb_tea_encrypt(2, student_id, key); 
    }
    clock_t end2bits = clock();
    

    int sum = 0;
    for(int i = 0; i < strlen(student_id); i++) {
        if(student_id[i] >= '0' && student_id[i] <= '9') {
            sum += (student_id[i] - '0');
        }
    }
    int c = sum % 5;
    if (c == 0 || c == 2) c = 3;

    // ===== Part 3: c-bit CFB =====
    printf("\n===> Running %d-bit CFB %d times\n", c, iterations);
    clock_t c_start = clock();
    for(int i = 0; i < iterations; i++) {
        cfb_tea_encrypt(c, student_id, key);
    }
    clock_t c_end = clock();

    double time2 = (double)(end2bits - start2bits) / CLOCKS_PER_SEC;
    double c_time = (double)(c_end - c_start) / CLOCKS_PER_SEC;
    printf("\n--- Final Results ---\n");
    printf("Total time for 2-bit: %f s\n", time2);
    printf("Total time for %d-bit: %f s\n", c, c_time);

    return 0;
}
