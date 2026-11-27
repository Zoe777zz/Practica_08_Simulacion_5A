package vista;
import java.nio.file.*;
import java.io.*;
import java.util.Locale;
public class ResultadosVista {
    public static void guardar(Path carpeta,double[] u,double[][] x,double[][] r) throws IOException {
        Files.createDirectories(carpeta);
        try (BufferedWriter w=Files.newBufferedWriter(carpeta.resolve("muestras.csv"))) {
            w.write("indice,u,x_lambda_0_5,x_lambda_1_0,x_lambda_2_0\n");
            for(int i=0;i<u.length;i++) w.write((i+1)+","+u[i]+","+x[0][i]+","+x[1][i]+","+x[2][i]+"\n");
        }
        try (BufferedWriter w=Files.newBufferedWriter(carpeta.resolve("estadisticas.csv"))) {
            w.write("lambda,n,media_teorica,media_experimental,varianza_teorica,varianza_experimental,error_media_pct,error_varianza_pct\n");
            for(double[] fila:r) {
                for(int j=0;j<fila.length;j++) { if(j>0) w.write(","); w.write(Double.toString(fila[j])); }
                w.newLine();
            }
        }
    }
    public static void mostrar(int n,long semilla,double[] u,double[][] x,double[][] r) {
        System.out.printf("Java | N=%d | semilla=%d%n",n,semilla);
        for(double[] f:r) System.out.printf(Locale.US,"%s: media=%.6f, varianza=%.6f%n",f[0]==0?"Uniforme":"lambda="+f[0],f[3],f[5]);
        System.out.println("Primeros 10 valores: U, X(0.5), X(1), X(2)");
        for(int i=0;i<Math.min(10,n);i++) System.out.printf(Locale.US,"%.6f %.6f %.6f %.6f%n",u[i],x[0][i],x[1][i],x[2][i]);
    }
}
