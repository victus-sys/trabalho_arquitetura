
def desligar_bits_and(palavra, mascara):
    """
    Usa a operação AND para 'desligar' bits.
    Onde a máscara tiver 0, o bit da palavra vira 0.
    Onde a máscara tiver 1, o bit da palavra se mantém.
    """
    resultado = []
    for i in range(8):
        resultado.append(palavra[i] & mascara[i])
    return resultado

def ligar_bits_or(palavra, mascara):
    """
    Usa a operação OR para 'ligar' bits.
    Onde a máscara tiver 1, o bit da palavra vira 1.
    Onde a máscara tiver 0, o bit da palavra se mantém.
    """
    resultado = []
    for i in range(8):
        resultado.append(palavra[i] | mascara[i])
    return resultado

def detectar_diferencas_xor(palavra, mascara):
    """
    Usa a operação XOR para detectar diferenças (ou inverter bits).
    Se os bits forem iguais, resulta 0. Se forem diferentes, resulta 1.
    """
    resultado = []
    for i in range(8):
        resultado.append(palavra[i] ^ mascara[i])
    return resultado




def shift_logico_direita(palavra):
    """
    Desloca todos os bits para a direita. 
    O bit que 'cai' fora é perdido. O espaço vazio na esquerda é preenchido com 0.
    """
    return [0] + palavra[:-1]

def shift_aritmetico_direita(palavra):
    """
    Desloca para a direita, mas mantém o bit de sinal (o primeiro bit da esquerda).
    Usado para números negativos em Complemento de 2 (2C).
    """
    bit_de_sinal = palavra[0]
    return [bit_de_sinal] + palavra[:-1]

def shift_circular_direita(palavra):
    """
    O bit que 'cairia' fora pela direita dá a volta e entra na esquerda.
    Nenhum bit é perdido.
    """
    ultimo_bit = palavra[-1]
    return [ultimo_bit] + palavra[:-1]


#testes
if __name__ == "__main__":

    minha_palavra = [1, 0, 1, 1, 0, 0, 1, 0] 
    
    print(f"Palavra Original:      {minha_palavra}")
    print("-" * 45)

    #testando bit a bt
    mascara_teste = [0, 0, 0, 0, 1, 1, 1, 1] 
    
    print(f"Máscara usada:         {mascara_teste}")
    print(f"AND (Desligar bits):   {desligar_bits_and(minha_palavra, mascara_teste)}")
    print(f"OR  (Ligar bits):      {ligar_bits_or(minha_palavra, mascara_teste)}")
    print(f"XOR (Diferenças):      {detectar_diferencas_xor(minha_palavra, mascara_teste)}")
    print("-" * 45)

    #testando shift
    print(f"Palavra antes do Shift:{minha_palavra}")
    print(f"Shift Lógico (Dir):    {shift_logico_direita(minha_palavra)} <- nota-se o 0 entrando na esquerda")
    print(f"Shift Aritmético (Dir):{shift_aritmetico_direita(minha_palavra)} <- nota-se 1 (sinal) sendo repetido")
    print(f"Shift Circular (Dir):  {shift_circular_direita(minha_palavra)} <- O 0 do final deu a volta para o início")