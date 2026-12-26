# Avisos hidrológicos del SENAMHI por municipio

Cada hora un programa lee la [tabla pública del SENAMHI](https://senamhi.gob.bo/alertas2.php) y sus PDF, y relaciona cada
poblado con su municipio. El resultado está en la rama [`avisos`](../../../tree/avisos), archivo `avisos.json`.

- **TerraNava no emite alertas.** La fuente es el SENAMHI y vale siempre el documento original, enlazado en cada aviso.
- Que un municipio no figure **no significa que no haya riesgo**. Los poblados que no se ubican con seguridad van en `sin_ubicar`.
- Revise `consultado` antes de usar el archivo: si es de hace muchas horas, consulte directamente al SENAMHI.
- El contenido de los avisos es del SENAMHI; no se le aplica la licencia de los datos calculados por TerraNava.
