#include <stdio.h>


void imprimir_array(int arr[]) {
    printf("[");
    for (int i = 0; i < 8; i++) {
        printf("%d", arr[i]);
        if (i < 7) printf(", ");
    }
    printf("]\n");
}



void desligar_bits_and(int palavra[], int mascara[], int resultado[]) {
    for (int i = 0; i < 8; i++) {
        resultado[i] = palavra[i] & mascara[i];
    }
}

void ligar_bits_or(int palavra[], int mascara[], int resultado[]) {
    for (int i = 0; i < 8; i++) {
        resultado[i] = palavra[i] | mascara[i];
    }
}

void detectar_diferencas_xor(int palavra[], int mascara[], int resultado[]) {
    for (int i = 0; i < 8; i++) {
        resultado[i] = palavra[i] ^ mascara[i];
    }
}



void shift_logico_direita(int palavra[], int resultado[]) {
    resultado[0] = 0; 
    for (int i = 1; i < 8; i++) {
        resultado[i] = palavra[i - 1];
    }
}

void shift_aritmetico_direita(int palavra[], int resultado[]) {
    resultado[0] = palavra[0]; 
    for (int i = 1; i < 8; i++) {
        resultado[i] = palavra[i - 1];
    }
}

void shift_circular_direita(int palavra[], int resultado[]) {
    resultado[0] = palavra[7]; 
    for (int i = 1; i < 8; i++) {
        resultado[i] = palavra[i - 1];
    }
}



//teste
int main() {
    int minha_palavra[8] = {1, 0, 1, 1, 0, 0, 1, 0};
    int mascara_teste[8] = {0, 0, 0, 0, 1, 1, 1, 1};
    int resultado[8];

    printf("Palavra Original:      ");
    imprimir_array(minha_palavra);
    printf("---------------------------------------------\n");

    //teste bit a bit
    printf("Mascara usada:         ");
    imprimir_array(mascara_teste);

    desligar_bits_and(minha_palavra, mascara_teste, resultado);
    printf("AND (Desligar bits):   ");
    imprimir_array(resultado);

    ligar_bits_or(minha_palavra, mascara_teste, resultado);
    printf("OR  (Ligar bits):      ");
    imprimir_array(resultado);

    detectar_diferencas_xor(minha_palavra, mascara_teste, resultado);
    printf("XOR (Diferencas):      ");
    imprimir_array(resultado);
    printf("---------------------------------------------\n");

    // teste shift
    printf("Palavra antes do Shift:");
    imprimir_array(minha_palavra);

    shift_logico_direita(minha_palavra, resultado);
    printf("Shift Logico (Dir):    ");
    imprimir_array(resultado);
    
    shift_aritmetico_direita(minha_palavra, resultado);
    printf("Shift Aritmetico (Dir):");
    imprimir_array(resultado);

    shift_circular_direita(minha_palavra, resultado);
    printf("Shift Circular (Dir):  ");
    imprimir_array(resultado);

    return 0;
}