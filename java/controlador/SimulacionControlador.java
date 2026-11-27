package controlador;
import modelo.*;
import vista.ResultadosVista;
import java.nio.file.Path;
public class SimulacionControlador {
    public static void ejecutar(String[] args) throws Exception {
        int n = args.length > 0 ? Integer.parseInt(args[0]) : 10000;
        long semilla = args.length > 1 ? Long.parseLong(args[1]) : 2026L;
        Path carpeta = Path.of(args.length > 2 ? args[2] : "resultados/java");
        double[] u = new GeneradorLCG(semilla).generar(n);
        double[] tasas = {0.5, 1.0, 2.0};
        double[][] muestras = new double[3][];
        double[][] resumen = new double[4][];
        resumen[0] = Estadisticas.resumen(u, 0, .5, 1.0/12);
        for (int i=0; i<3; i++) {
            double t = tasas[i];
            muestras[i] = ModeloInversa.transformar(u,t);
            resumen[i+1] = Estadisticas.resumen(muestras[i],t,1/t,1/(t*t));
        }
        ResultadosVista.guardar(carpeta,u,muestras,resumen);
        ResultadosVista.mostrar(n,semilla,u,muestras,resumen);
    }
}
