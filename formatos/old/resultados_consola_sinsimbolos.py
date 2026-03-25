from formatos import formato_ingenieria

def imprimir_resultados_sin_simbolos(f, w, k, lambda_onda, t, A, B, phiA, phiB, Theta, caso, cuadrante,
                        Ac, Bc, Cc, Fc, Ar, Br, Cr,vertices_rotados, vertices_cartesianos,
                        semieje_SH, semieje_SV, focos_rotados, focos_cartesianos):
    
    print("\n===== Calculos Principales =====\n")
    
    # λ (lambda) reemplazado por 'lambda'
    print("f   =", formato_ingenieria(f),"Hz")
    print("w   =", formato_ingenieria(w), "rad/s")
    print("k   =", formato_ingenieria(k), "rad/metros")
    print("lambda =", formato_ingenieria(lambda_onda), "metros")
    print("t   =", formato_ingenieria(t), "s\n")
    
    print("\nCoeficientes Canonica:")
    print("Ac =", formato_ingenieria(Ac))
    print("Bc =", formato_ingenieria(Bc))
    print("Cc =", formato_ingenieria(Cc))
    print("Dc =", formato_ingenieria(0))
    print("Ec =", formato_ingenieria(0))
    print("Fc =", formato_ingenieria(Fc))
    
    print("\nAngulos:")
        
    # φ (phi) y ° (grado) reemplazados por 'phi' y 'deg' o 'grados'
    if cuadrante is not None:
        print(f"phiA = {phiA:.3f} grados ({cuadrante})")
    else:
        print(f"phiA = {phiA:.3f} grados")
        
    print(f"phiB = {phiB:.3f} grados")
    
    # Θ (Theta) y → (flecha) reemplazados por 'Theta' y '-->'
    print(f"Theta = {Theta:.3f} grados   -->   {caso}\n")
    
    print("Coeficientes Rotados:")
    print("Ar =", formato_ingenieria(Ar))
    print("Br =", formato_ingenieria(Br))
    print("Cr =", formato_ingenieria(Cr))
    print("Dr =", formato_ingenieria(0))
    print("Er =", formato_ingenieria(0))
    print("Fr =", formato_ingenieria(Fc))
    
    # √ (raiz cuadrada) reemplazado por 'sqrt'
    print(f"SH = sqrt(-Fr/Ar) = {formato_ingenieria(semieje_SH)}")
    print(f"SV = sqrt(-Fr/Cr) = {formato_ingenieria(semieje_SV)}")
    
    print("\nVertices rotados:")
    for nombre, comp in vertices_rotados.items():
        print(f"{nombre}: x = {comp['x']:.3f}, y = {comp['y']:.3f}")
    
    print("\nVertices cartesianos:")
    for nombre, comp in vertices_cartesianos.items():
        print(f"{nombre}: x = {comp['x']:.3f}, y = {comp['y']:.3f}") 
        
    print("\nFocos rotados:")
    for nombre, comp in focos_rotados.items():
        print(f"{nombre}: x = {comp['x']:.3f}, y = {comp['y']:.3f}")

    print("\nFocos cartesianos:")
    for nombre, comp in focos_cartesianos.items():
        print(f"{nombre}: x = {comp['x']:.3f}, y = {comp['y']:.3f}")

    print("\n")