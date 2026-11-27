package modelo;
/** Estadisticas descriptivas con varianza poblacional (divisor N). */
public final class Estadisticas {
    private Estadisticas() { }

    public static double media(double[] v) {
        if (v.length == 0) throw new IllegalArgumentException("La muestra esta vacia");
        double suma = 0;
        for (double x : v) suma += x;
        return suma / v.length;
    }

    public static double varianza(double[] v) {
        double m = media(v);
        double suma = 0;
        for (double x : v) suma += (x - m) * (x - m);
        return suma / v.length;
    }
    public static double[] resumen(double[] v, double tasa, double mt, double vt) {
        double m=media(v), var=varianza(v);
        return new double[]{tasa,v.length,mt,m,vt,var,Math.abs(m-mt)/mt*100,Math.abs(var-vt)/vt*100};
    }
}
