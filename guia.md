# De una observación técnica a una decisión

## Entrevista con el responsable del proceso

- ¿Qué entrega se interrumpe, quién la espera y cuánto puede esperar?
- ¿Qué incidente o ensayo permite sostener esa estimación? Distingue lo observado de lo supuesto.
- ¿Qué alternativa manual existe, cuánto dura y quién puede activarla?
- ¿Quién puede aceptar la exposición restante y hasta cuándo?

Redacta el escenario en una frase. Por ejemplo, si el único validador está ausente tras una restauración, Finanzas puede tardar cinco horas en facturar frente a cuatro admisibles. Un único ensayo muestra una brecha concreta. No permite estimar su frecuencia anual.

## Priorizar sin inventar precisión

| Circunstancia | Qué llevar a dirección |
|---|---|
| Se excede la tolerancia y no hay alternativa probada | Decisión, coste del siguiente paso y responsable |
| La información es insuficiente | Prueba acotada con fecha y responsable |
| Se acepta temporalmente una desviación | Acta, autoridad, alcance, fecha de revisión y condición de reapertura |
| La medida ya se implantó | Resultado de una prueba posterior comparable |

Guarda una fila por escenario y un identificador estable. Cada decisión se conserva en su propia [ficha](decision.md). En el CSV, usa referencias internas breves para evidencia y decisión. Mantén fuera de GitHub nombres, muestras de incidentes y enlaces privados. En cada cierre pide una segunda lectura al responsable de negocio.

## Indicadores para el informe

Calcula la cobertura MFA sobre cuentas administrativas activas e identifica las desconocidas. Si el denominador es cero, informa «sin población». Para tiempos de recuperación utiliza la aceptación de negocio. Cuenta acciones vencidas a la fecha de corte y separa las revisiones de riesgo vencidas. Una misma fila puede generar dos avisos.

La organización del registro toma como referencia [NIST IR 8286A Rev. 1](https://csrc.nist.gov/pubs/ir/8286/a/r1/final). Los estados y reglas de seguimiento son una adaptación propia. El kit no estima pérdidas ni acredita cumplimiento.
