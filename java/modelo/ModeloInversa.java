package modelo;
/** Aplica la transformada inversa de la distribucion exponencial. */
public final class ModeloInversa {
    private ModeloInversa() { }

    public static double[] transformar(double[] uniformes, double lambda) {
        if (lambda <= 0) throw new IllegalArgumentException("lambda debe ser mayor que cero");
        double[] resultado = new double[uniformes.length];
        for (int i = 0; i < uniformes.length; i++) {
            double u = uniformes[i];
            if (!(u > 0 && u < 1)) throw new IllegalArgumentException("U debe estar en (0,1)");
            resultado[i] = -Math.log1p(-u) / lambda;
        }
        return resultado;
    }
}
