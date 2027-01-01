# Kit de trabajo para un vCISO

Tres plantillas para llevar un riesgo desde la primera conversación con dirección hasta la comprobación del resultado. El ejemplo ficticio sigue a una pyme que depende de su sistema de facturación.

## Prueba una reunión completa

Ejecuta este ejemplo desde la raíz con Python 3.10 o posterior. Funciona sin conexión y solo lee el CSV.

```sh
python comite.py ejemplos/comite.csv --as-of 2026-03-06
```

El resultado son tres avisos para cuatro riesgos. R-01 necesita una decisión, R-02 tiene una acción vencida y R-03 requiere revisar una aceptación. R-04 ya tiene evidencia de cierre. Compara la salida con el [acta y la segunda prueba](ejemplos/acta.md).

## Cómo usarlo

1. Copia el [registro de riesgos](riesgos.csv) a un espacio privado. Describe qué podría pasar, qué proceso se detendría y qué evidencia tienes. Asigna un responsable de negocio.
2. Prepara una [decisión](decision.md) cuando haga falta presupuesto, un cambio de alcance o aceptar un riesgo. Indica quién tiene autoridad para decidir y cuándo se revisará.
3. Lleva el [informe mensual](informe.md) a la reunión de dirección. Dedica los primeros diez minutos a los cambios, diez a las decisiones y cinco a confirmar responsables y fechas.

Consulta la [guía de entrevista y priorización](guia.md). Ejecuta `python comite.py riesgos.csv` sobre una copia privada para preparar la agenda de hoy. Conserva la cabecera, usa fechas AAAA-MM-DD y guarda el fichero como CSV UTF-8 con comas. El programa devuelve 0 si no hay avisos, 1 si hay asuntos pendientes y 2 si el registro es inválido. Solo comprueba los datos consignados. El comité valida su contenido.

## Ejemplo de seguimiento

La dirección fija un máximo de cuatro horas para recuperar la facturación. En el simulacro, restaurar la aplicación lleva dos horas y validar los datos otras tres. El responsable de finanzas propone formar a un suplente. Dirección debe reservar tiempo para la formación y el siguiente ensayo.

Mantén abierto el riesgo R-01 hasta que el equipo repita la prueba y documente el resultado. Si solo se aprueba la formación, registra el acuerdo y deja pendiente la verificación.

## Criterios de uso

- **Abierto** indica que falta decidir cómo tratar el riesgo.
- **En tratamiento** requiere una acción, responsable y fecha.
- **Aceptado** requiere una decisión explícita, su alcance y una fecha de revisión.
- **Cerrado** requiere evidencia de que el escenario desapareció o quedó dentro de la tolerancia acordada.

Guarda actas, nombres reales y evidencias en el entorno privado de tu organización. Los ejemplos no contienen datos de clientes.

## Licencias

Copyright © 2027 Óscar Calvo Moldes (NecronoiD).

- El código Python y sus pruebas se distribuyen bajo la [licencia MIT](LICENSE). Conserva el aviso de autoría y la licencia al copiar el software o partes sustanciales de él.
- Los documentos originales en Markdown, las plantillas CSV y los datos de ejemplo se distribuyen bajo [CC BY 4.0](LICENSE-DOCS). Cita al autor, enlaza la fuente y la licencia e indica los cambios realizados.

Ejemplo de atribución para una adaptación de los materiales

> Adaptado de [vciso-toolkit](https://github.com/NecronoiD/vciso-toolkit), de Óscar Calvo Moldes, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cambios realizados — [describe los cambios].

Las referencias de terceros mantienen sus propias condiciones.
