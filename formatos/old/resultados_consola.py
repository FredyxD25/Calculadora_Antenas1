from formatos import formato_ingenieria

def imprimir_resultados(f, w, k, lambda_onda, t, A, B, phiA, phiB, Theta, caso, cuadrante,
                        Ac, Bc, Cc, Fc, Ar, Br, Cr,vertices_rotados, vertices_cartesianos,
                        semieje_SH, semieje_SV, focos_rotados, focos_cartesianos):
    
    print("\n===== Cálculos Principales =====\n")
    
    print("f  =", formato_ingenieria(f),"Hz")
    print("w  =", formato_ingenieria(w), "rad/s")
    print("k  =", formato_ingenieria(k), "rad/metros")
    print("λ  =", formato_ingenieria(lambda_onda), "metros")
    print("t  =", formato_ingenieria(t), "s\n")
    
    print("\nCoeficientes Canonica:")
    print("Ac =", formato_ingenieria(Ac))
    print("Bc =", formato_ingenieria(Bc))
    print("Cc =", formato_ingenieria(Cc))
    print("Dc =", formato_ingenieria(0))
    print("Ec =", formato_ingenieria(0))
    print("Fc =", formato_ingenieria(Fc))
    
    print("\nAngulos:")
        
    print(f"φA = {phiA:.3f}° ({cuadrante})")
    print(f"φB = {phiB:.3f}°")
    print(f"Θ = {Theta:.3f}°   →  {caso}\n")
    
    print("Coeficientes Rotados:")
    print("Ar =", formato_ingenieria(Ar))
    print("Br =", formato_ingenieria(Br))
    print("Cr =", formato_ingenieria(Cr))
    print("Dr =", formato_ingenieria(0))
    print("Er =", formato_ingenieria(0))
    print("Fr =", formato_ingenieria(Fc))
    
    print(f"SH = √(-Fr/Ar) = {formato_ingenieria(semieje_SH)}")
    print(f"SV = √(-Fr/Cr) = {formato_ingenieria(semieje_SV)}")
    
    print("\nVértices rotados:")
    for nombre, comp in vertices_rotados.items():
        print(f"{nombre}: x = {comp['x']:.3f}, y = {comp['y']:.3f}")
    
    print("\nVértices cartesianos:")
    for nombre, comp in vertices_cartesianos.items():
        print(f"{nombre}: x = {comp['x']:.3f}, y = {comp['y']:.3f}") 
        
    print("\nFocos rotados:")
    for nombre, comp in focos_rotados.items():
        print(f"{nombre}: x = {comp['x']:.3f}, y = {comp['y']:.3f}")

    print("\nFocos cartesianos:")
    for nombre, comp in focos_cartesianos.items():
        print(f"{nombre}: x = {comp['x']:.3f}, y = {comp['y']:.3f}")

    print("\n")