codigo_genetico= {
     "ATA":"I",
     "ATC":"I", 
     "ATT":"I", 
     "ATG":"M",
     "ACA":"T", 
     "ACC":"T", 
     "ACG":"T", 
     "ACT":"T",
     "AAC":"N", 
     "AAT":"N", 
     "AAA":"K", 
     "AAG":"K", 
     "AGC":"S", 
     "AGT":"S", 
     "AGA":"R", 
     "AGG":"R",
     "CTA":"L", 
     "CTC":"L", 
     "CTG":"L", 
     "CTT":"L", 
     "CCA":"P", 
     "CCC":"P", 
     "CCG":"P", 
     "CCT":"P",
     "CAC":"H", 
     "CAT":"H", 
     "CAA":"Q", 
     "CAG":"Q", 
     "CGA":"R", 
     "CGC":"R", 
     "CGG":"R", 
     "CGT":"R",
     "GTA":"V", 
     "GTC":"V", 
     "GTG":"V", 
     "GTT":"V", 
     "GCA":"A", 
     "GCC":"A", 
     "GCG":"A", 
     "GCT":"A",
     "GAC":"D", 
     "GAT":"D", 
     "GAA":"E", 
     "GAG":"E", 
     "GGA":"G", 
     "GGC":"G", 
     "GGG":"G", 
     "GGT":"G",
     "TCA":"S", 
     "TCC":"S", 
     "TCG":"S", 
     "TCT":"S", 
     "TTC":"F", 
     "TTT":"F", 
     "TTA":"L", 
     "TTG":"L",
     "TAC":"Y", 
     "TAT":"Y", 
     "TAA":"_", 
     "TAG":"_", 
     "TGC":"C", 
     "TGT":"C", 
     "TGA":"_", 
     "TGG":"W"
}


def reversa_complementaria(secuencia):
    complemento = ""
    for base in secuencia:
        if base == "A":
            complemento = complemento + "T"
        elif base == "T":
            complemento = complemento + "A"
        elif base == "C":
            complemento = complemento + "G"
        elif base == "G":
            complemento = complemento + "C"
            
    reversa = ""
    for base in complemento:
        reversa = base + reversa
        
    return reversa


def traducir_adn(adn):
    proteina = ""
    i = 0
    while i < len(adn):
        codon = adn[i:i+3]
        proteina = proteina + codigo_genetico[codon]
        i = i + 3
    return proteina

archivo_entrada = open("ejem.fasta", "r")
cromosomas = {}
nombre_actual = ""

for linea in archivo_entrada:
    linea = linea.strip()
    if linea[0] == ">":
        nombre_actual = linea[1:]
        cromosomas[nombre_actual] = ""
    else:
        cromosomas[nombre_actual] = cromosomas[nombre_actual] + linea

archivo_entrada.close()


salida_fasta = open("proteinas_traducidas.fasta", "w")
salida_csv = open("resultados.csv", "w")

salida_csv.write("ID,Cromosoma,Hebra,Inicio,Fin,Longitud_nt,Secuencia_ADN,Proteina\n")

num = 1

for nombre in cromosomas:
    sec = cromosomas[nombre]
    
    
    for i in range(len(sec) - 2):
        if sec[i:i+3] == "ATG":
            for j in range(i + 3, len(sec) - 2, 3):
                codon_actual = sec[j:j+3]
                if codon_actual == "TAA" or codon_actual == "TAG" or codon_actual == "TGA":
                    fragmento = sec[i:j+3]
                    largo = len(fragmento)
                    if largo >= 30 and largo <= 90:
                        prot = traducir_adn(fragmento)
                        id_prot = "proteina_" + str(num)
                        
                        salida_fasta.write(">" + id_prot + " " + nombre + " (+)\n")
                        salida_fasta.write(prot + "\n")
                        
                        salida_csv.write(id_prot + "," + nombre + ",+," + str(i+1) + "," + str(j+3) + "," + str(largo) + "," + fragmento + "," + prot + "\n")
                        num = num + 1
                    break

   
    sec_rev = reversa_complementaria(sec)
    for i in range(len(sec_rev) - 2):
        if sec_rev[i:i+3] == "ATG":
            for j in range(i + 3, len(sec_rev) - 2, 3):
                codon_actual = sec_rev[j:j+3]
                if codon_actual == "TAA" or codon_actual == "TAG" or codon_actual == "TGA":
                    fragmento = sec_rev[i:j+3]
                    largo = len(fragmento)
                    if largo >= 30 and largo <= 90:
                        prot = traducir_adn(fragmento)
                        id_prot = "proteina_" + str(num)
                        
                        salida_fasta.write(">" + id_prot + " " + nombre + " (-)\n")
                        salida_fasta.write(prot + "\n")
                        
                        salida_csv.write(id_prot + "," + nombre + ",-," + str(i+1) + "," + str(j+3) + "," + str(largo) + "," + fragmento + "," + prot + "\n")
                        num = num + 1
                    break

salida_fasta.close()
salida_csv.close()

print("listo, total de proteinas:", num - 1)