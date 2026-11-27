package modelo;
/** Genera la misma secuencia uniforme que la implementacion Python. */
public final class GeneradorLCG {
    private static final long MASCARA = 0xffffffffL;
    private static final double MODULO = 4294967296.0;
    private long estado;

    public GeneradorLCG(long semilla) {
        this.estado = semilla & MASCARA;
    }

    public double siguiente() {
        estado = (1664525L * estado + 1013904223L) & MASCARA;
        return (estado + 0.5) / MODULO;
    }

    public double[] generar(int n) {
        if (n <= 0) throw new IllegalArgumentException("N debe ser mayor que cero");
        double[] u = new double[n];
        for (int i = 0; i < n; i++) u[i] = siguiente();
        return u;
    }
}
