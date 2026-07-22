# API Documentation & Context
**Collection Name:** DigitalInvoice - Facturación Digital
**Overview:** En esta documentación se describe la REST API de Facturación Digital para Corporación Unidigital, Imprenta Digital en Venezuela autorizada por SENIAT que permite a los desarrolladores interactuar con la creación, anulación, busqueda y distribución de documentos fiscales. Aquí encontrarás información detallada sobre los recursos disponibles, los métodos admitidos, los parámetros de solicitud y respuesta, y más.

**NOTA IMPORTANTE: Esta documentación esta diseñada para que crees un Fork en Postman, y teniendo las credenciales empieces a realizar tus pruebas. No es necesario solicitar unirse al Equipo de Unidigital.**

### Información de contacto y metadatos

- **Empresa:** [Corporación Unidigital 1220 C.A](https://www.unidigital.global/)
    
- **Propietario de la API:** [Corporación Unidigital 1220 C.A](https://www.unidigital.global/)
    
- **Creador de la API:** [Corporación Unidigital 1220 C.A](https://www.unidigital.global/)
    
- **Página web:** [https://www.unidigital.global](https://www.unidigital.global/)
    
- **Soporte del API:** [api@unidigital.global](https://mailto:api@unidigital.global)
    
- **URL API - Ambiente de producción:** [https://www.unidigital.global/digitalinvoice-core](https://www.unidigital.global/digitalinvoice-core)
    
- **Sitio Web - Ambiente de producción:** [https://www.unidigital.global/digitalinvoice-portal/](https://www.unidigital.global/digitalinvoice-portal/)
    
- **URL API - Ambiente de pruebas:** [https://qa.unidigital.global/digitalinvoice-core](https://qa.unidigital.global/digitalinvoice-core)
    
- **Sitio Web - Ambiente de pruebas:** [https://qa.unidigital.global/digitalinvoice-portal](https://qa.unidigital.global/digitalinvoice-portal)
    

### Aspectos Técnicos

#### ¿Por qué un REST API?

En Unidigital, Imprenta Digital autorizada por el SENIAT hemos decidido ofrecer nuestros servicios a través de un REST API que permita a todos nuestros clientes construir experiencias basadas en tecnologías interconectadas donde los diferentes Sistemas se puedan comunicar de manera transparente y eficiente.

Este documento te ayudará a interactuar con nuestra REST API para que puedas conectar tu ERP, tu Sitio Web o Aplicación Móvil y así ofrecerle a tu cliente una mejor experiencia al administrar sus documentos fiscales.

En la construcción de nuestra REST API valoramos mucho las sugerencias de los desarrolladores que la utilizan, si tienes alguna puedes escribirnos a [api@unidigital.global](https://mailto:api@unidigital.global)

#### Solicitud de acceso a Empresa SandBox

Lo primero que necesitas para usar el REST API es tener unas credenciales asociadas a la Empresa SandBox, si no tienes credenciales puedes solicitarla enviando un correo a [api@unidigital.global](https://mailto:api@unidigital.global) indicando tu nombre, apellido, numero de cedula, y los datos fiscales de la empresa que representas. Una vez validada la información recibirás en tu correo las credenciales.

#### Codigos HTTP de respuesta

Las respuestas del API estan asociados a los estados HTTP

- **200 OK**: El servidor ha procesado la solicitud correctamente y ha retornado una respuesta exitosa.
    
- **400 Bad Request**: La solicitud no se pudo entender o estaba incompleta. Esta respuesta generalmente se asocia con un error en los datos enviados al servidor, algún campo requerido que no fue especificado o el incumplimiento de alguna regla de negocio como puede ser enviar un numero de documento repetido.
    
- **401 Unauthorized**: La solicitud requiere autenticación, pero el cliente no ha proporcionado credenciales válidas. Generalmente se debe a que el token no ha sido especificado en el header de la solicitud o simplemente que el token esta vencido.
    
- **402 Not Found:** La entidad buscada por el request no fue encontrada.
    
- **429 Too Many Request:** una previa solicitud esta siendo atendida aun y por seguridad e integridad de datos debe esperarse que termine la solicitud anterior para continuar.
    
- **500 Internal Server Error**: Se ha producido un error en el servidor mientras procesaba la solicitud. Estos errores son los menos comunes, es importante que del lado del cliente sean logeados y notificados al equipo de Unidigital para su evaluación y correción inmediata.
    

Notas: para las respuestas con HTTP Status Code 400 el json de respuesta siempre tendra la siguiente estructura

``` javascript
{
    "result": null,
    "errors": [
        {
            "code": "0000",
            "message": "Mensaje explicativo del error",
            "extra": null
        }
    ],
    "success": [],
    "information": [],
    "haserrors": true
}

 ```

El campo errors es un arreglo que contiene una lista de todos los errores que fueron detectados durante el procesamiento de la solicitud, se recomienda que estos errores siempre sean logeados del lado del consumidor del API.

#### Entidades principales del API

##### Documento (Document)

Representa un Documento generado por el Sistema Corporativo del Contribuyente, por ejemplo una Factura, Nota de Crédito o Nota de Débito. Todo documento siempre formará parte de un ciclo. Si el documento es creado bajo el concepto de "Facturación en Linea" entonces se creará un ciclo por cada documento transmitido al API, por el contrario si el documento es creado bajo el concepto de "Facturación por Lotes" entonces se creará un ciclo que podra almacenar N cantidad de documentos.

Todos los documentos pasan por dos procesos de validación

- **Validación de Estructura**: aqui el API se encarga de validar nombres del JSON y que los tipos de datos sean respetados. Mas adelante encontraras una tabla explicativa con todas las posibles propiedades que puede tener un documento.
    
- **Validación de Reglas de Negocio**: aqui el API se encarga de validar que el documento cumpla con todos los requisitos de LEY, ejemplo: que sea correlativo con referencia al documento anterior, que las alicuotas esten calculadas correctamente. Mas adelante encontrarás una sección con las reglas de negocio y su explicación.
    

##### Ciclo o Lote (Batch)

El Ciclo o Lote representa un elemento que permite agrupar uno o muchos documentos y contiene información valiosa como puede ser el CurrentStatus (Estatus actual), fecha de creación, fecha de asignación de documentos, etc.

Tabla de Estaus

| Estatus | Valor | Comentario |
| --- | --- | --- |
| Open | 1 | Abierto, puede agregar documentos |
| Closed | 2 | Cerrado, no puede recibir documentos |
| Approved | 3 | Aprobado, en espera de asignación de números de control |
| Assigned | 4 | Asignado, ya los documentos le fueron asignados los numeros de control y quedan como documentos fiscales |
| Canceled | 5 | Cancelado, los documentos del Ciclo seran eliminados, nunca seran documentos fiscales |

### Aspectos Generales

#### Documentos fiscales soportados (tipos de documento)

Actualmente el Sistema soporta los siguientes documentos fiscales: Facturas, Notas de Credito, Notas de Debito, Guias de Despacho y Comprobantes de Retención de IVA e ISLR.

#### Numeros de documento

Cada documento emitido por la Empresa debe tener una numeración unica por tipo de documento asi tenemos que por ejemplo si emitimos 3 facturas, 2 notas de credito y 1 notas de debito, todos por primera vez las numeraciones quedarian de la siguiente forma:

| Tipo | Fecha | Numero |
| --- | --- | --- |
| Factura | 01/01/2023 | 1 |
| Factura | 01/01/2023 | 2 |
| Factura | 01/01/2023 | 3 |
| Nota de Crédito | 01/01/2023 | 1 |
| Nota de Crédito | 01/01/2023 | 2 |
| Nota de Débito | 01/01/2023 | 1 |

Como verán en la tabla anterior cada tipo de documento tiene su propia numeración, es decir su propio correlativo que en la medida que se emite el documento debe incrementarse el número.

Esta responsabilidad de manejar la numeración del documento por defeto es de la Empresa y no de la Imprenta Digital, sin embargo, también puede delegarse en la Imprenta solicitando la configuración.

El envio de documentos hacia la imprenta debe realizarse en estricto orden de numeración de forma ascedente por tipo de documento y serie.

#### Numeros de Control

El número de control es un entero generado por la Imprenta Digital y asignado a cada Documento fiscal emitido por la Empresa que contrata los servicios de facturación digital. Este número es unico e irrepetible independientemente del tipo de documento emitido.

Continuando con el ejemplo de Numeros de documento

| Tipo | Fecha | Numero | Numero de Control |
| --- | --- | --- | --- |
| Factura | 01/01/2023 | 1 | 1 |
| Factura | 01/01/2023 | 2 | 2 |
| Factura | 01/01/2023 | 3 | 3 |
| Nota de Crédito | 01/01/2023 | 1 | 4 |
| Nota de Crédito | 01/01/2023 | 2 | 5 |
| Nota de Débito | 01/01/2023 | 1 | 6 |

Como verán el numero de control es un correlativo independiente del número de documento.

**NOTA:** La asignación de los números de control no son de manera inmediata, pueden tardar en un intervalo de 1-5 minutos, asi está la asignación de números de control ahorita pero, estamos mejorando cada día más para que los números de control se asignen de forma inmediata.

#### Talonarios digitales

La imprenta para gestionar los números de control utiliza la figura de talonarios digitales, los cuales agrupan una cantidad de numeros de control que sirven generalmente para cubrir el consumo de un mes de facturación.

Los talonarios digitales son la representación digital de los talonarios de formas libres que comunmente se utilizan con las imprentas tradicionales. Todo talonario tiene una fecha de creación, un rango de numeros de control y una serie asociada.

Los talonarios estan asociados a una serie, como veremos mas adelante toda Empresa tiene al menos una serie asociada que llamaremos serie en blanco o serie 0 (cero) las cuales representan un nivel de agrupación para los numeros de documentos.

#### Series de facturación

Cuando una empresa tiene varios sistemas, o varias lineas de negocio, surge la necesidad de crear series de facturación. Las series de facturación permiten asociar una cantidad de numeros de control con una serie, por defecto al registrar la empresa dentro de la plataforma una serie en blanco es asociada automaticamente, de manera que todos los numeros de control creados se haran bajo esa serie.

Si la empresa necesita tener mas de una serie, entonces la nueva serie se iniciara con la letra A.

Para la creación de series debe plantear su caso al departamento Legal de Unidigital y luego de la aprobación sera creada la serie dentro del sistema.

Continuando con el ejemplo para una Empresa que tiene la serie por defecto quedaria asi

| Tipo | Fecha | Numero | Numero de Control | Serie |
| --- | --- | --- | --- | --- |
| Factura | 01/01/2023 | 1 | 1 | 0 |
| Factura | 01/01/2023 | 2 | 2 | 0 |
| Factura | 01/01/2023 | 3 | 3 | 0 |
| Nota de Crédito | 01/01/2023 | 1 | 4 | 0 |
| Nota de Crédito | 01/01/2023 | 2 | 5 | 0 |
| Nota de Débito | 01/01/2023 | 1 | 6 | 0 |

Como verán todos los documentos pertenecen a la Serie 0 (Cero) como le llamamos en Unidigital. La Serie 0 es la serie por defecto que se crea para todas las Empresas.

En la sección de talonarios digitales comentamos que todo talonario esta asociado a una serie, esto quiere decir que si la Empresa tiene mas de una serie entonces un talonario digital al ser creado debera especificarse para que serie se necesita.

Supongamos que tenemos dos talonarios digitales, cada uno de 10 numeros de control, uno asociado para la serie 0 y otro para la serie A. Los talonarios se verian asi:

| Serie | Numero de Control Desde | Numero de Control Hasta |
| --- | --- | --- |
| 0 | 1 | 10 |
| A | 11 | 20 |

Estos talonarios pueden ser usados en paralelo, y la creación de la serie permite que tengamos nuevos consecutivos para los tipos de documentos. Usemos un ejemplo para entender.

Ahora que tenemos dos talonarios una para la serie 0 y otro para la serie A, queremos crear 3 facturas para la serie 0, 2 notas de debito para la serie 0, 5 facturas para la serie A y 5 notas de credito para la serie A, ¿Como quedarian los numeros de documentos y numeros de control? Observemos:

| Tipo | Fecha | Numero de Documento | Numero de Control | Serie |
| --- | --- | --- | --- | --- |
| Factura | 01/01/2023 | 1 | 1 | 0 |
| Factura | 01/01/2023 | 2 | 2 | 0 |
| Factura | 01/01/2023 | 3 | 3 | 0 |
| Nota de Débito | 01/01/2023 | 1 | 4 | 0 |
| Nota de Débito | 01/01/2023 | 2 | 5 | 0 |
| Factura | 01/01/2023 | 1 | 11 | A |
| Factura | 01/01/2023 | 2 | 12 | A |
| Factura | 01/01/2023 | 3 | 13 | A |
| Factura | 01/01/2023 | 4 | 14 | A |
| Factura | 01/01/2023 | 5 | 15 | A |
| Nota de Crédito | 01/01/2023 | 1 | 16 | A |
| Nota de Crédito | 01/01/2023 | 2 | 17 | A |
| Nota de Crédito | 01/01/2023 | 3 | 18 | A |
| Nota de Crédito | 01/01/2023 | 4 | 19 | A |
| Nota de Crédito | 01/01/2023 | 5 | 20 | A |

Si observan con detalle, la numeración de los documentos por serie y por tipo de documento es independiente pudiendo entonces tener una factura con numero 1 para la serie 0 y tambien en la serie A. Adicionalmente los numeros de control se van usando en la medida que son requeridos por la serie, sin embargo estos nunca se repiten.

##### Notas

- En la mayoria de los casos una Serie sera suficiente para cubrir las necesidades de las empresas.

---

### Iniciar sesion (POST)
- **Category:** Inicio de sesion
- **Summary & Usage:**
Recibiras un token de tipo JWT y el resto de solicitudes deberas acompañarla con un header del tipo Bearer junto con el token.

Antes de enviar la contraseña debe aplicarse un Sha512 y el resultado deberá ser usado como contraseña, te recomendamos usar la siguiente herramienta [https://emn178.github.io/online-tools/sha512.html](https://emn178.github.io/online-tools/sha512.html)

**NOTA**: Por defecto, el Token tiene una duración de 8 horas. Sin embargo, es configurable con caso de requerir mayor tiempo y, puede notificarlo vía correo: [api@unidigital.global](https://mailto:api@unidigital.global)


---

### Factura (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control. Este método simula en una sola llamada la creación del ciclo, agregar documento, cerrar el ciclo y aprobarlo. Por eso es altamente recomendable para facturación en vivo o en línea.

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Factura Datos Minimos (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
No description provided.


---

### Factura de Terceros (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control. Este método simula en una sola llamada la creación del ciclo, agregar documento, cerrar el ciclo y aprobarlo. Por eso es altamente recomendable para facturación en vivo o en línea.

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Factura de Solo Terceros (con todas las alicuotas) (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control. Este método simula en una sola llamada la creación del ciclo, agregar documento, cerrar el ciclo y aprobarlo. Por eso es altamente recomendable para facturación en vivo o en línea.

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Factura con Descuento Global (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
Actualmente, el descuento global se aplica de forma **proporcional a cada base imponible**, distribuyéndose entre todas las bases que tienen monto positivo en el documento (16%, 8%, 31%, Exenta y 0%). No se divide equitativamente entre las alícuotas, sino que cada base recibe un porcentaje del descuento global equivalente a su participación en el subtotal total. Esto asegura que ninguna base reciba un descuento mayor a su propio monto, manteniendo la consistencia aritmética del documento.

**Ejemplo práctico:**

- Bases: 16% = 200 Bs, 8%= 100 Bs, Exenta = 200 Bs (Total = 500 Bs)
    
- Descuento global = 100 Bs
    
- Participación 16%: 200/500 = 40% → descuento = 40 Bs → base final = 160 Bs
    
- Participación 8%: 100/500 = 20% → descuento = 20 Bs → base final = 80 Bs
    
- Participación Exenta: 200/500 = 40% → descuento = 40 Bs → base final = 160 Bs
    

### ¿Qué se hizo en este ejemplo?

1. **Se sumaron todas las bases imponibles** del documento: 200 Bs (16%) + 100 Bs (8%) + 200 Bs (Exenta) = 500 Bs totales.
    
2. **Se calculó la participación porcentual de cada base** dentro del total:
    
    - La base de 16% representa el 40% del total (200 ÷ 500)
        
    - La base de 8% representa el 20% del total (100 ÷ 500)
        
    - La base Exenta representa el 40% del total (200 ÷ 500)
        
3. **Se distribuyó el descuento global** (100 Bs) **proporcionalmente** según esos porcentajes:
    
    - 16% recibe 40 Bs (100 × 40%)
        
    - 8% recibe 20 Bs (100 × 20%)
        
    - Exenta recibe 40 Bs (100 × 40%)
        
4. **Se restó el descuento asignado** a cada base para obtener el **monto final**:
    
    - 16%: 200 Bs - 40 Bs = 160 Bs
        
    - 8%: 100 Bs - 20 Bs = 80 Bs
        
    - Exenta: 200 Bs - 40 Bs = 160 Bs
        
5. **Se validó que la suma total final** (160 + 80 + 160 = 400 Bs) sea exactamente igual al total original (500 Bs) menos el descuento global (100 Bs), garantizando la consistencia del documento.
    

Este método asegura que todas las bases contribuyan al descuento en la misma proporción que su peso en el total, evitando que una base sola absorba todo el descuento o que este supere el monto individual de alguna base.

**Importante:** Si el documento ya tiene descuentos por ítem el descuento global se aplica sobre las bases ya descontadas por  
ítem. Esto permite combinar ambos tipos de descuento sin duplicarlos.


---

### Factura con Deducible (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
Actualmente, el deducible se aplica de forma **proporcional a cada base imponible**, distribuyéndose entre todas las bases que tienen monto positivo en el documento (16%, 8%, 31%, Exenta y 0%). No se divide equitativamente entre las alícuotas, sino que cada base recibe un porcentaje del deducible equivalente a su participación en el subtotal total. Esto asegura que ninguna base reciba un descuento mayor a su propio monto, manteniendo la consistencia aritmética del documento.

**Ejemplo práctico:**

- Bases: 16% = 200 Bs, 8%= 100 Bs, Exenta = 200 Bs (Total = 500 Bs)
    
- Deducible = 100 Bs
    
- Participación 16%: 200/500 = 40% → deducible= 40 Bs → base final = 160 Bs
    
- Participación 8%: 100/500 = 20% → deducible= 20 Bs → base final = 80 Bs
    
- Participación Exenta: 200/500 = 40% → deducible= 40 Bs → base final = 160 Bs
    

### ¿Qué se hizo en este ejemplo?

1. **Se sumaron todas las bases imponibles** del documento: 200 Bs (16%) + 100 Bs (8%) + 200 Bs (Exenta) = 500 Bs totales.
    
2. **Se calculó la participación porcentual de cada base** dentro del total:
    
    - La base de 16% representa el 40% del total (200 ÷ 500)
        
    - La base de 8% representa el 20% del total (100 ÷ 500)
        
    - La base Exenta representa el 40% del total (200 ÷ 500)
        
3. **Se distribuyó el** deducible (100 Bs) **proporcionalmente** según esos porcentajes:
    
    - 16% recibe 40 Bs (100 × 40%)
        
    - 8% recibe 20 Bs (100 × 20%)
        
    - Exenta recibe 40 Bs (100 × 40%)
        
4. **Se restó el** deducible **asignado** a cada base para obtener el **monto final**:
    
    - 16%: 200 Bs - 40 Bs = 160 Bs
        
    - 8%: 100 Bs - 20 Bs = 80 Bs
        
    - Exenta: 200 Bs - 40 Bs = 160 Bs
        
5. **Se validó que la suma total final** (160 + 80 + 160 = 400 Bs) sea exactamente igual al total original (500 Bs) menos el deducible (100 Bs), garantizando la consistencia del documento.
    

Este método asegura que todas las bases contribuyan al deducible en la misma proporción que su peso en el total, evitando que una base sola absorba todo el descuento o que este supere el monto individual de alguna base.

**Importante:** Si el documento ya tiene descuentos por ítem el descuento global se aplica sobre las bases ya descontadas por  
ítem. Esto permite combinar ambos tipos de descuento sin duplicarlos.


---

### Factura Descuento por ítem (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control. Este método simula en una sola llamada la creación del ciclo, agregar documento, cerrar el ciclo y aprobarlo. Por eso es altamente recomendable para facturación en vivo o en línea.

Actualmente existen dos tipos de descuentos, descuentos globales y por ítem. En esta petición, se va a mostrar el JSON para poder crear un documento con Descuento por ítem; Cuando se emite un Documento con Descuento por Ítem, no es necesario ponerlo en la raíz del documento, solo en los detalles.

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Factura con Metodos de Pago (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control.

Esta solicitud detalla cómo incluir **Métodos de Pago** en el proceso, permitiendo registrar:

- El tipo de pago (efectivo, tarjeta, transferencia, etc).
    
- El monto recibido y, en caso de transacciones en moneda extranjera, su conversión al tipo de cambio vigente.
    

Para saber cuáles son los Códigos de los Metodos de Pago, puedes verificar en esta otra petición, [Operaciones Básicas &gt; Metodos de Pago](https://docs.unidigital.global/#3d55e5d2-385d-4d93-a33e-90a13aa8f2a5)

Si desean utilizar sus propios códigos de Metodos de Pago por limitaciones tecnicas, se pueden configurar para uso y se deben seguir el ejemplo "Codigo de pago personalizado" que aparece en el JSON de ejemplo de este endpoint.

**NOTA:** Si algunos de los pagos no es en Bolivares (Currency != "VES"), la base del IGTF (IGTFBaseAmount) y el monto de IGTF (IGTFAmount) del documento debe ser mayor a 0


---

### Factura con Propina (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control.

Esta solicitud detalla cómo incluir Propina en el proceso, permitiendo registrar alguna bonificación afuera del total de la compra.


---

### Factura Base No Gravable o Base Imponible 0,00% (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control. Este método simula en una sola llamada la creación del ciclo, agregar documento, cerrar el ciclo y aprobarlo. Por eso es altamente recomendable para facturación en vivo o en línea.

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Nota de Credito (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control. Este método simula en una sola llamada la creación del ciclo, agregar documento, cerrar el ciclo y aprobarlo. Por eso es altamente recomendable para facturación en vivo o en línea.

**Importante:** En comparación con las facturas, al crear una Nota de Crédito hay una propiedad **"AffectedDocumentNumber"** donde obligatoriamente tendrás que mandar el Nro. de Documento de la Factura afectar. (Dicha factura debe existir en Unidigital).

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Nota de Debito (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control. Este método simula en una sola llamada la creación del ciclo, agregar documento, cerrar el ciclo y aprobarlo. Por eso es altamente recomendable para facturación en vivo o en línea.

**Importante:** En comparación con las facturas, al crear una Nota de Crédito hay una propiedad **"AffectedDocumentNumber"** donde obligatoriamente tendrás que mandar el Nro. de Documento de la Factura afectar. (Dicha factura debe existir en Unidigital).

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Nota de Crédito/Débito afectando Factura previo a Imprenta Digital (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
Este apartado permite la creación de esas Notas de Crédito y de Débito donde estén afectando a Facturas previas a la Imprenta Digital, sino que están en la antigua Providencia. Así como la petición normal de creación de Notas de Crédito/Débito solo se envia la propiedad **"AffectedDocumentNumber",** aqui deberás agregar nuevas propiedades que hacen referencia esa Factura que quieres afectar. En palabras menores, plasmar la informacion de esa factura en esas propiedades.

Dichas propiedades son:

| **Nombre** | **Tipo de Dato** | **Description y/o Comentario** |
| --- | --- | --- |
| **AffectedDocumentType** | string | Tipo de Documento Afectado, solo acepta el tipo Factura (FA) |
| **AffectedDocumentSerie** | string | Serie de Documento Afectado, tiene que ser la misma serie que la Nota de Crédito/Débito que intentas transmitir |
| **AffectedDocumentDate** | datetime (ISO 8601) | Fecha de Emisión de Documento Afectado, debe ser menor a la Fecha de Emisión del primer Documento emitido en Imprenta Digital. |
| **AffectedDocumentCurrency** | string | Moneda del Documento Afectado, debe ser la misma que la Nota de Crédito/Débito que estás transmitiendo |
| **AffectedDocumentAmount** | decimal(18,6) | Monto Total del Documento Afectado, debe ser mayor a 0 |

Ejemplo:

``` json
<code class=&#x27;preserveHtml&#x27; class=&#x27;preserveHtml&#x27; class=&#x27;preserveHtml&#x27; >{</code>
  "AffectedDocumentNumber":235,
  "AffectedDocumentType":"FA",
  "AffectedDocumentSerie":"0",
  "AffectedDocumentDate":"2025/07/07 20:20:33",
  "AffectedDocumentCurrency":"VES",
  "AffectedDocumentAmount":2356.52698,
<code class=&#x27;preserveHtml&#x27; class=&#x27;preserveHtml&#x27; class=&#x27;preserveHtml&#x27; >}</code>

 ```

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Guía de Despacho (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
No description provided.


---

### Retencion de IVA (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
# Documentación para la Creación de Retenciones de IVA (RI)

## Introducción

Este documento describe la estructura JSON requerida para generar documentos de **Retención de IVA (RI)**. Las retenciones registran los montos retenidos por concepto de Impuesto al Valor Agregado.

---

## Estructura del JSON

``` json
{
    "DocumentType": "RI",
    "Number": 157241,
    "EmissionDateAndTime": "2025-06-28T10:42:00Z",
    "Name": "NOMBRE DEL CLIENTE",
    "FiscalRegistryCode": "V",
    "FiscalRegistry": "12345678",
    "Address": "DIRECCIÓN COMPLETA",
    "Phone": "584140750087",
    "EmailTo": "correo@gmail.com",
    "PerceiverType": "PN-RESIDENTE",
    "TaxBase": 100,
    "TaxAmount": 16,
    "TotalIGTF": 0,
    "AmountRetained": 16,
    "SystemReference": "",
    "Documents": [ ... ]
}

 ```

---

## Campos Obligatorios

### 1\. Encabezado del Documento

| Campo | Tipo y Longitud | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `DocumentType` | string(2) | Siempre `"RI"` para retenciones de IVA | `"RI"` |
| `Number` | integer | Número consecutivo | `157241` |
| `EmissionDateAndTime` | string(ISO 8601) | Fecha/hora en formato ISO 8601 | `"2025-06-28T10:42:00Z"` |

### 2\. Datos del Sujeto Retenido

| Campo | Tipo y Longitud | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `Name` | string(200) | Nombre completo | `"ISIDORO SALAS ALCEDO"` |
| `FiscalRegistryCode` | string(1) | Tipo doc. (`V`, `J`, `E`, `P`, `G`) | `"V"` |
| `FiscalRegistry` | string  <br>V => 6-9  <br>E => 6-9  <br>P => 6-12  <br>J => 9  <br>G => 6-9  <br>C => 6-9 | Número de documento | `"12345678"` |
| `Address` | string(300) | Dirección fiscal | `"DIRECCIÓN COMPLETA"` |
| `Phone` | string(20) | Teléfono | `"4140750087"` |
| `EmailTo` | string(100) | Correo electrónico | `"correo@gmail.com"` |

### 3\. Datos de la Retención

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `PerceiverType` | string | Tipo de perceptor (PN-RESIDENTE, PJ-DOMICILIADA, PN-NO-RESIDENTE, PJ-NO-DOMICILIADA) | `"PN-RESIDENTE"` |
| `TaxBase` | decimal(18,6) | Base imponible total | `100` |
| `TaxAmount` | decimal(18,6) | Monto total de IVA | `16` |
| `TotalIGTF` | decimal(18,6) | Monto total de IGTF | `0` |
| `AmountRetained` | decimal(18,6) | Monto retenido total | `16` |

---

## Documentos Asociados (`Documents[]`)

Array que contiene los documentos que originan la retención.

### Estructura por Documento

``` json
{
    "EmissionDate": "12/12/2023",
    "Number": "1",
    "DocumentType": "FA",
    "Serie": "0",
    "ControlNumber": "1",
    "AffectedDocumentNumber": "",
    "Currency": "VES",
    "ExemptAmount": 0,
    "Total": 100,
    "IVA": [ ... ],
    "ISLR": []
}

 ```

### Campos de Documentos

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `EmissionDate` | string(10) | Fecha en formato `DD/MM/YYYY` | `"12/12/2023"` |
| `Number` | string(50) | Número de documento | `"1"` |
| `ControlNumber` | string(50) | Número de control | `"1"` |
| `DocumentType` | string(2) | Tipo (`FA`, `ND`, `NC`) | `"FA"` |
| `Currency` | string(3) | Moneda (`VES`, `USD`, `EUR`) | `"VES"` |
| `ExemptAmount` | decimal(18,6) | Monto exento total del documento | `100` |
| `Total` | decimal(18,6) | Monto total del documento | `200` |
| `Serie` | string(10) | Nombre de la serie. En caso de que no tenga una serie relacionada enviar "0" | `"A"` |
| `AffectedDocumentNumber` | string(50) | Número de documento afectado en caso de que sea Nota de Crédito o Nota de Débito | `"1"` |
| `IVA` | array | Lista de retenciones de IVA aplicadas al documento | Ver estructura más abajo |

---

### Detalle de IVA (`IVA[]`)

Array con los tipos de retención aplicados.

#### Ejemplo:

``` json
{
    "TaxCode": "G",
    "TaxBase": 150,
    "TaxAmount": 24,
    "Total": 174,
    "TaxPercent": 75,
    "AmountRetained": 18,
    "Extra": {}
}

 ```

#### Campos:

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `TaxCode` | string(1) | Código de impuesto (G, R, A, E) | `G` |
| `TaxBase` | decimal(18,6) | Base imponible | `100` |
| `TaxAmount` | decimal(18,6) | Monto del IVA | `16` |
| `Total` | decimal(18,6) | Base Imponible + IVA | `116` |
| `TaxPercent` | decimal(18,6) | Porcentaje retenido | `75` |
| `AmountRetained` | decimal(18,6) | Monto retenido | `16` |

## Respuesta

#### Ejemplo 200:

``` json
{
    "result": "091e1f32-1784-418f-bddf-e8a344b85f48",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}

 ```

#### Ejemplo 400:

``` json
{
    "result": null,
    "errors": [
        {
            "code": "0000",
            "message": "Ya existe un Batch en proceso (abierto o cerrado) con el StrongId 4b2a7699-3d59-4ca3-bdf3-f92bd4265fb4 de fecha 07/10/2025 09:57:34 para la Serie: A, no puede abrir un nuevo Batch mientras exista otro batch en proceso (abierto o cerrado)",
            "extra": ""
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}

 ```

## Campos:

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `result` | GUID | StrongId de la retención | `091e1f32-1784-418f-bddf-e8a344b85f48` |
| `information` | string | Mensaje de éxito | `Documento creado y aprobado satisfactoriamente` |
| `hasErrors` | bool | Valor booleano que indica que si la petición tuvo errores | `false` |
| `errors` | array | Lista de errores de la petición | `[]` |


---

### Retencion de ISLR (POST)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Summary & Usage:**
# Documentación para la Creación de Retenciones de ISLR (RR)

## Introducción

Este documento describe la estructura JSON requerida para generar documentos de **Retención de ISLR (RR)**. Las retenciones registran los montos retenidos por concepto de Impuesto sobre la Renta.

---

## Estructura del JSON

``` json
{
    "DocumentType": "RR",
    "Number": 157241,
    "EmissionDateAndTime": "2025-06-28T10:42:00Z",
    "Name": "NOMBRE DEL CLIENTE",
    "FiscalRegistryCode": "V",
    "FiscalRegistry": "12345678",
    "Address": "DIRECCIÓN COMPLETA",
    "Phone": "584140750087",
    "EmailTo": "correo@gmail.com",
    "PerceiverType": "PN-RESIDENTE",
    "TaxBase": 100,
    "TaxAmount": 16,
    "TotalIGTF": 0,
    "AmountRetained": 16,
    "SystemReference": "",
    "Documents": [ ... ]
}

 ```

---

## Campos Obligatorios

### 1\. Encabezado del Documento

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `DocumentType` | string(2) | Siempre `"RR"` para retenciones de ISLR | `"RR"` |
| `Number` | integer | Número consecutivo | `157241` |
| `EmissionDateAndTime` | string(ISO 8601) | Fecha/hora en formato ISO 8601 | `"2025-06-28T10:42:00Z"` |

### 2\. Datos del Sujeto Retenido

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `Name` | string(200) | Nombre completo | `"ISIDORO SALAS ALCEDO"` |
| `FiscalRegistryCode` | string(1) | Tipo doc. (`V`, `J`, `E`, `P`, `G`) | `"V"` |
| `FiscalRegistry` | string  <br>V => 6-9  <br>E => 6-9  <br>P => 6-12  <br>J => 9  <br>G => 6-9  <br>C => 6-9 | Número de documento | `"12345678"` |
| `Address` | string(300) | Dirección fiscal | `"DIRECCIÓN COMPLETA"` |
| `Phone` | string(20) | Teléfono | `"4140750087"` |
| `EmailTo` | string(100) | Correo electrónico | `"correo@gmail.com"` |

### 3\. Datos de la Retención

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `PerceiverType` | string | Tipo de perceptor (PN-RESIDENTE, PJ-DOMICILIADA, PN-NO-RESIDENTE, PJ-NO-DOMICILIADA) | `"PN-RESIDENTE"` |
| `TaxBase` | decimal(18,6) | Base imponible total | `100` |
| `TaxAmount` | decimal(18,6) | Monto total de IVA | `16` |
| `TotalIGTF` | decimal(18,6) | Monto total de IGTF | `0` |
| `AmountRetained` | decimal(18,6) | Monto retenido total | `16` |

---

## Documentos Asociados (`Documents[]`)

Array que contiene los documentos que originan la retención.

### Estructura por Documento

``` json
{
    "EmissionDate": "12/12/2023",
    "Number": "1",
    "DocumentType": "FA",
    "Serie": "0",
    "ControlNumber": "1",
    "AffectedDocumentNumber": "",
    "Currency": "VES",
    "ExemptAmount": 0,
    "Total": 100,
    "IVA": [ ... ],
    "ISLR": []
}

 ```

### Campos de Documentos

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `EmissionDate` | string(ISO 8601) | Fecha en formato `DD/MM/YYYY` | `"12/12/2023"` |
| `Number` | string(50) | Número de documento | `"1"` |
| `ControlNumber` | string(50) | Número de control | `"1"` |
| `DocumentType` | string(2) | Tipo (`FA`, `ND`, `NC`) | `"FA"` |
| `Currency` | string(3) | Moneda (`VES`, `USD`, `EUR`) | `"VES"` |
| `ExemptAmount` | decimal(18,6) | Monto exento total del documento | `100` |
| `Total` | decimal(18,6) | Monto total del documento | `100` |
| `Serie` | string(10) | Nombre de la serie. En caso de que no tenga una serie relacionada enviar "0" | `"A"` |
| `AffectedDocumentNumber` | string(50) | Número de documento afectado en caso de que sea Nota de Crédito o Nota de Débito | `"1"` |
| `ISLR` | array | Lista de retenciones de ISLR aplicadas al documento | Ver estructura más abajo |

---

### Detalle de ISLR (`ISLR[]`)

Array con los tipos de retención aplicados.

#### Ejemplo:

``` json
{
    "ConceptCode": "002",
    "TaxBase": 150,
    "Total": 174,
    "TaxPercent": 3,
    "AmountRetained": 18,
    "SubtrahendPN": 1,
    "Extra": {}
}

 ```

#### Campos:

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `ConceptCode` | string(3) | Concepto de la retención. Por ejemplo, el código `002` corresponde a "Honorarios Profesionales No Mercantiles (PNR)" | `002` |
| `TaxBase` | decimal(18,6) | Base de la retencion | `100` |
| `Total` | decimal(18,6) | Base Imponible + IVA | `116` |
| `TaxPercent` | decimal(18,6) | Porcentaje retenido | `75` |
| `AmountRetained` | decimal(18,6) | Monto retenido | `16` |
| `SubtrahendPN` | decimal(18,6) | Monto a sustraer de la retención para personas naturales según lo indicado por el SENIAT | `1` |

## Respuesta

#### Ejemplo 200:

``` json
{
    "result": "091e1f32-1784-418f-bddf-e8a344b85f48",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}

 ```

#### Ejemplo 400:

``` json
{
    "result": null,
    "errors": [
        {
            "code": "0000",
            "message": "Ya existe un Batch en proceso (abierto o cerrado) con el StrongId 4b2a7699-3d59-4ca3-bdf3-f92bd4265fb4 de fecha 07/10/2025 09:57:34 para la Serie: A, no puede abrir un nuevo Batch mientras exista otro batch en proceso (abierto o cerrado)",
            "extra": ""
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}

 ```

## Campos:

| Campo | Tipo | Descripción | Ejemplo |
| --- | --- | --- | --- |
| `result` | GUID | StrongId de la retención | `091e1f32-1784-418f-bddf-e8a344b85f48` |
| `information` | string | Mensaje de éxito | `Documento creado y aprobado satisfactoriamente` |
| `hasErrors` | bool | Valor booleano que indica que si la petición tuvo errores | `false` |
| `errors` | array | Lista de errores de la petición | `[]` |


---

### Abrir Ciclo (POST)
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Summary & Usage:**
#### Paso 1: Abrir ciclo

Crea un ciclo dentro del API con el StrongId de la Serie donde quieres abrir el ciclo, y retorna el StrongId (GUID) que representa al Ciclo, este dato es importante y sera utilizado posteriormente para ejecutar acciones sobre el ciclo, y también para agregar documentos.


---

### Agregar Documentos al Ciclo (POST)
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Summary & Usage:**
#### Paso 2: Agregar documentos al ciclo

La intención es indicar hasta un maximo de 500 documentos para agregar a un ciclo o lote determinado.

Solo se pueden agregar documentos a Ciclos que esten actualmente con estatus Abierto.

Puedes agregar todo tipo de documentos en un Ciclo (FA, NC, ND, GD).


---

### Cerrar Ciclo (POST)
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Summary & Usage:**
#### Paso 3: Cerrar ciclo

Al cerrar un ciclo ya no podra agregar documentos, y solo podrás **Aprobarlo** o **Cancelarlo**.


---

### Aprobar Ciclo (POST)
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Summary & Usage:**
Al Aprobar un ciclo le esta indicando al Sistema que esta conforme con su contenido y que el ciclo queda disponible para la asignación de los números de control y conversión del documento a documento fiscal.


---

### Cancelar Ciclo (POST)
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Summary & Usage:**
Al Cancelar un ciclo le esta indicando al Sistema que rechazas el contenido del ciclo y que este no debe afectar las numeraciones, libros de ventas, etc. El ciclo quedará disponible para ser eliminado en cualquier momento.


---

### Primer documento del Ciclo (GET)
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Summary & Usage:**
Este request permite obtener el primer documento de un ciclo determinado, es importante tener el GUID del Ciclo donde vas a obtener el documento y establecerlo en los parametros de la petición.


---

### Ultimo documento del Ciclo (GET)
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Summary & Usage:**
Este request permite obtener el último documento de un ciclo determinado, es importante tener el GUID del Ciclo donde vas a obtener el documento y establecerlo en los parametros de la petición.


---

### Obtener Ciclo (GET)
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Summary & Usage:**
Este request permite obtener toda la información de un ciclo determinado, debes establecer en los parametros de la petición, el GUID del Ciclo.


---

### Nota de Crédito afectando Factura dentro de Imprenta (POST)
- **Category:** Documentos Fiscales > Reglas de negocio > Documento afectado debe existir
- **Summary & Usage:**
Este apartado permite la creación de esas Notas de Crédito y de Débito donde estén afectando a Facturas que estén a la Imprenta Digital. En esta petición solo se envia la propiedad **"AffectedDocumentNumber"**, debido a que con el Nro. de Documento, podemos validar la información de la Factura Afectada.

| Propiedad  | Tipo de Dato | Descripción y/o Comentario |
| --- | --- | --- |
| AffectedDocumentNumber | int | Número de Documento de la Factura Afectada. En este caso tiene que existir en Imprenta Digital |

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Nota de Crédito afectando Factura previo a Imprenta (POST)
- **Category:** Documentos Fiscales > Reglas de negocio > Documento afectado debe existir
- **Summary & Usage:**
Este apartado permite la creación de esas Notas de Crédito y de Débito donde estén afectando a Facturas que **NO** estén a la Imprenta Digital, es decir, en la antigua Providencia. En esta petición aparte de enviar la propiedad **"AffectedDocumentNumber"**, debe enviar toda la información de la Factura Afectada, tales como Serie, Moneda, Monto, Tipo y Fecha de Emision. Tiene que enviar esa información en estas propiedades:

entonces debes enviar los datos de esa Factura, los cuáles son:

| **Nombre** | **Tipo de Dato** | **Description y/o Comentario** |
| --- | --- | --- |
| **AffectedDocumentType** | string | Tipo de Documento Afectado, solo acepta el tipo Factura (FA) |
| **AffectedDocumentSerie** | string | Serie de Documento Afectado, tiene que ser la misma serie que la Nota de Crédito/Débito que intentas transmitir |
| **AffectedDocumentDate** | datetime (ISO 8601) | Fecha de Emisión de Documento Afectado, debe ser menor a la Fecha de Emisión del primer Documento emitido en Imprenta Digital. |
| **AffectedDocumentCurrency** | string | Moneda del Documento Afectado, debe ser la misma que la Nota de Crédito/Débito que estás transmitiendo |
| **AffectedDocumentAmount** | decimal(18,6) | Monto Total del Documento Afectado, debe ser mayor a 0 |

**NOTA:** Después de mandar el request para la creación de un documento, aconsejamos e insistimos en **guardar el GUID** del documento, que te devuelve el request. Para saber más sobre porqué es recomendable guardar el GUID del documento, leer el apartado de [preguntas frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=folder-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d)


---

### Descargar archivo de numeros de control (POST)
- **Category:** Números de control
- **Summary & Usage:**
En este request puedes descargar en un texto plano los números de control de un determinado ciclo.


---

### Obtener números de control por ciclo (GET)
- **Category:** Números de control
- **Summary & Usage:**
De ser necesario, tienes la posibilidad de obtener todos los documentos de un determinado ciclo de forma paginada. De esta forma solo obtendrás los primeros 10 documentos del ciclo, sin embargo al especificarle el número de página, puedes ir navegando entre los distintos resultados.

Puedes especificarle cuantos resultados te mostrará como resultado, por defecto son 10 resultados por página pero, puedes especificarle hasta 500 resultados por página.


---

### Obtener numeros de control por fecha (GET)
- **Category:** Números de control
- **Summary & Usage:**
Así como puedes buscar por documento, tienes la posibilidad de buscar los números de control de varios documentos por fehca, esto te daré la información tanto del documento como el número de control.


---

### documents/view (return url) (POST)
- **Category:** Ver Documentos
- **Summary & Usage:**
Este request te permitirá obtener la URL de visualización de un documento.

Con esa URL puedes hacerle llegar al cliente final su Factura, de ser necesario.


---

### documents/view (return stream) (POST)
- **Category:** Ver Documentos
- **Summary & Usage:**
Este request te permite obtener el Stream de un documento.

La respuesta deber ser almacenada como un PDF que representa la factura digital.


---

### documents/viewjson (POST)
- **Category:** Ver Documentos
- **Summary & Usage:**
Asi como puedes obtener la URL y visualizar el documento, puedes obtener el JSON del documento, que no es nada más que la información que tiene ese documento pero, en formato JSON.

**¿Para qué se usa?**

Mayormente se utiliza para ver como nos llega la información.


---

### documents/short (POST)
- **Category:** Ver Documentos
- **Summary & Usage:**
Esta solicitud permite obtener un código alfanumérico único del documento.

**¿Para qué sirve?**  
Principalmente, se utiliza para generar un enlace abreviado del documento, ideal para compartirlo en mensajes o WhatsApp. De esta manera, se evita enviar URLs largos y se optimiza el espacio.

**Nota importante:**  
La solicitud solo devuelve el código del documento. Debes concatenarlo manualmente con la URL base:  
`https://udiv.io/d/bit/`

**Ejemplo:**  
`https://udiv.io/d/bit/35s48575`


---

### Documentos (POST)
- **Category:** Búsquedas
- **Summary & Usage:**
No description provided.


---

### Por StrongId (GET)
- **Category:** Búsquedas
- **Summary & Usage:**
Búsqueda de Documento por GUID


---

### Ultimo documento creado (GET)
- **Category:** Búsquedas
- **Summary & Usage:**
Obtener último documento creado, independientemente de la Serie.

De ser necesario, puede obtener el último documento de una determinada Serie, solo tienes que especificarlo en los parametros.

Asi de igual manera puedes obtener el último documento especificando también el Tipo de Documento.

**Nota: Tienes que pasarle el GUID de la Serie.**


---

### Por Numero de Control (GET)
- **Category:** Búsquedas
- **Summary & Usage:**
Búsqueda de Documento por Número de Control


---

### Rif de Cliente Final (POST)
- **Category:** Búsquedas
- **Summary & Usage:**
Búsqueda de documento por Rif del Cliente final


---

### Serie y Nro Documento (POST)
- **Category:** Búsquedas
- **Summary & Usage:**
Búsqueda de documentos por serie, número de documento y especificando que tipo de documento desea buscar


---

### Nro de Documento (POST)
- **Category:** Búsquedas
- **Summary & Usage:**
Búsqueda de documento por número de documento, es importante saber que necesitas especificar que tipo de documento deseas buscar, en este cosa se necesita el GUID del tipo de documento.

Para saber el GUID del tipo de documento que quieres buscar, puedes hacer un request a **/documenttypes/list** o simplemente ver en el apartado de [Tipo de Documentos.](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=request-aa41c3da-a03f-4ab5-8143-b68b8a326b70)


---

### Nro de Control (POST)
- **Category:** Búsquedas
- **Summary & Usage:**
Busca un documento por su numero de control. El número de control es asignado por la imprenta al momento de la creación del documento y es único e irrepetible en todo el negocio del contribuyente.


---

### SystemReference (POST)
- **Category:** Búsquedas
- **Summary & Usage:**
Búsqueda de documentos por una referencia, dicho valor no es definido por el API de Facturación, sino un valor del documento en el ERP del cliente, para llevar un orden o una guía de los documentos que están enviando.

Es como un identificador que envía el cliente que lo enlaza con su sistema ERP.


---

### Código de Operación (POST)
- **Category:** Búsquedas
- **Summary & Usage:**
Busqueda de documentos ingresando el **código de operación** de cualquier ítem del detalle. Para una búsqueda más exacta, asegúrese de suministrar también el **RIF o Cédula de Identidad** del cliente.

**Ejemplo:**

**Code: "123456"**

**FiscalRegistry: "V-12345678" o "V12345678"**


---

### Documentos soportados (POST)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite saber cuáles son los productos configurados dentro de la facturación digital. Los productos son los tipos de documentos fiscales que pueden ser creados dentro del sistema. Por los momentos solo son soportados las facturas, notas de crédito, notas de débito y guías de despacho.

La información más importante de la respuesta es el **StrongId** de los productos ya que será necesaria para otras solicitudes.


---

### Series configuradas (POST)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite saber cuáles son las series configuradas. Si todo el negocio del Contribuyente depende de un Sistema Centralizado entonces solo podrá tener una Serie, para el caso donde un contribuyente tenga un sistema descentralizado o varios sistemas soportando su operación y que la caída de uno no afecte la facturación del resto del negocio se pueden manejar "Series" por cada Sistema.

La información más importante de la respuesta es el **StrongId** de la serie ya que será necesaria para otras solicitudes.


---

### Contadores de las Series (GET)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite saber cuáles son las series configuradas. Si todo el negocio del Contribuyente depende de un Sistema Centralizado entonces solo podrá tener una Serie, para el caso donde un contribuyente tenga un sistema descentralizado o varios sistemas soportando su operación y que la caída de uno no afecte la facturación del resto del negocio se pueden manejar "Series" por cada Sistema.

La información más importante de la respuesta es el **StrongId** de la serie ya que será necesaria para otras solicitudes.


---

### Metodos de Pago (GET)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite obtener todos los metodos de pago disponibles


---

### Impuestos o Alicuotas (GET)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite obtener todos las alicuotas existentes, desde la base imponible del 16% hasta el IGTF del 3% solo aplicada a metodos de pago


---

### Unidad de Medidas (GET)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite obtener todos las unidades de medidas existentes.

Su principal uso sería cuando este facturando un ítem que su valor sea por peso

**Ejemplo:** Harina Pan - 100 Bs por Kilo


---

### Monedas (GET)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite obtener todos las monedas disponibles para facturar.

USD: Doláres

VES: Bolívares

EUR: Euros


---

### Codigos de Retencion ISLR (GET)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite obtener todos los codigos de las retenciones de ISLR segun lo indicado por el SENIAT


---

### Sucursales (GET)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite obtener todas las sucursales existentes cargadas por el portal de Unidigital, de forma paginada.

Tiene filtro por Estado y por el Nombre.

En caso de necesitar el ID del estado, puede conseguirlo en esta URL. [ "Operaciones Básicas &gt; Estados"](https://docs.unidigital.global/#cb34c5d1-58cf-4883-8e18-4704dd6aa4e7)


---

### Estados (GET)
- **Category:** Operaciones Básicas
- **Summary & Usage:**
Permite obtener todas los estados con su respectivo ID.


---

### documents/anulled (POST)
- **Category:** Anular documentos
- **Summary & Usage:**
Para ello puede contar con este request que solo necesita el **Número de Control** del documento.


---

### Enviar documento a un correo (POST)
- **Category:** Otras operaciones
- **Summary & Usage:**
En el API tienes la posibilidad de enviar los documentos vía correo, solamente señalando la serie, tipo de documeto, número de documentos y los correos adonde quieres que se envíe el documento.

Vale acotar que todos los documentos que el sistema de Facturación Diigtal asigne número de control, serán enviados inmediatamente vía correo. Te preguntarás a cuál correo, y es al que tu le indicaste en el Body cuando creaste el documento.

**Recomendación: Escribir correos validos y existentes.**

Todos los correos se están enviando por nuestro SMTP, sin embargo, tenemos un servicio que nos permite enviar correos por [Unimail,](https://www.getresponse.com/?utm_source=google&utm_medium=cpc&camp=World_EN_Search_Brand&kw=Getresponse&type=e&crtn=Brand_Core&gad_source=1&gclid=CjwKCAjwl6-3BhBWEiwApN6_kvGB8vEmquzGO6B9MXUEM7YHd9X4sGKGsuwErScgJyvaMOqzUgj5whoCTSgQAvD_BwE) si necesitas más información sobre este servicio, puedes irte a nuestra sección de [Preguntas Frecuentes](https://go.postman.co/workspace/DigitalInvoice~1f36cd8b-cc20-4e09-aec3-1568b4012396/documentation/7522266-8f134a9b-dd61-4f05-885b-ef48363f9bcb?entity=request-aa41c3da-a03f-4ab5-8143-b68b8a326b70).


---

### Listar correos (GET)
- **Category:** Otras operaciones
- **Summary & Usage:**
En el API tienesla posibilidad de listar el historico de correo que los documentos que se han transmitidos. Por defecto, la petición te traerá todos los correos que se han enviados del día en curso; Sin embargo, se puede especificar unos parametros para que la busqueda sea más especifica, datos como:

| **Propiedad** | **Valores** |
| --- | --- |
| ControlNumber | Número de Control del documento (Tipo Numérico) |
| DocumentNumber | Número de Documento (Tipo Numérico) |
| DocumentType | Tipo de Documento  <br>\-1 -> Todos los tipos  <br>1 -> Factura  <br>2 -> Notas de Crédito  <br>3 -> Notas de Débito  <br>11 -> Retención IVA  <br>12 -> Retención ISLR |
| EmailAddress | Correo del cliente (Tipo string) |
| DocumentMailStatus | Estatus del correo (Tipo Númerico)  <br>\-1 -> Todos los estatus  <br>2 -> En cola  <br>3 -> Enviado  <br>4-> Error  <br>5 -> Abierto por el usuario |
| From | Fecha Desde (ISO 8601) |
| To | Fecha Hasta (ISO 8601) |


---

### Obtener documento por el número del documento (GET)
- **Category:** Otras operaciones
- **Summary & Usage:**
En caso particulares donde no se guarde en **GUID** o el **Número de Control**. Se puede hacer una búsqueda por número de documento, sin embargo, tienes que establecerles otras propiedades a la búsqueda, así como el StrongId de la Serie, el tipo de documento (FA,NC,ND,GD), el número del documento y si el documento está o no anulado.

**NOTA: Insistimos en que siempre guarden el GUID del documento cuando sea creado.**


---

### Listar lotes (GET)
- **Category:** Otras operaciones
- **Summary & Usage:**
Te permite listar un lote de ciclos


---

### Listar documentos (POST)
- **Category:** Otras operaciones
- **Summary & Usage:**
Te permite listar todos los documentos dentro de un rango de fecha, el parámetro "page" puedes definirlo en cada petición que hagas dependiendo de cuentas páginas con documentos te regrese.


---

### Informacion de documento (GET)
- **Category:** Otras operaciones
- **Summary & Usage:**
Este request te devuelve toda la información de un solo documento mediante el GUID del documento


---

### Obtener un Batch (GET)
- **Category:** Otras operaciones
- **Summary & Usage:**
Esta petición te permite obtener información sobre un ciclo, podrás encontrar el GUID del ciclo además de un historico de ese ciclo.


---

### Editar campo Extra (PUT)
- **Category:** Otras operaciones
- **Summary & Usage:**
Esta petición permite editar y validar el campo **Extra** (de tipo objeto JSON) en los documentos, asegurando que los datos enviados cumplan estrictamente con un esquema predefinido. Todas las propiedades y sus tipos de dato deben coincidir exactamente con lo especificado en el esquema; si se envía un campo no definido o con un formato incorrecto (ej.: texto en lugar de número), el sistema rechazará la operación. Si no existe un esquema configurado para su empresa, debe contactar a [<b>tecnologia@unidigital.global</b>](https://mailto:tecnologia@unidigital.global/) para su implementación.

 **Nota:** El sistema no aceptará modificaciones parciales ni propiedades adicionales fuera del esquema establecido.


---

### Iniciar sesión (POST)
- **Category:** Tutoriales > Facturación en línea
- **Summary & Usage:**
Como cualquier inicio de sesión, necesitas las credenciales que te permitirán acceder al ambiente, donde como respuesta recibirás un token de tipo JWT y el resto de solicitudes deberás acompañarla con un header del tipo Bearer junto con el token.

Queremos informarte que antes de enviar la contraseña debe aplicarse un Sha512 y el resultado deberá ser usado como contraseña, te recomendamos usar la siguiente herramienta [https://emn178.github.io/online-tools/sha512.html](https://emn178.github.io/online-tools/sha512.html)

_**NOTA:**_ En caso de no poseer credenciales para el API, comunicate a este correo [<b>api@unidigital.global</b>](https://mailto:api@unidigital.global)**,** donde tienes que dar tus datos personales (Nombre, RIF, Teléfono y Correo Electrónico), y te crearemos un usuario API para que puedas conectarte.


---

### Crear Factura (POST)
- **Category:** Tutoriales > Facturación en línea
- **Summary & Usage:**
La creación de un documento en línea implica la creación de un ciclo, agregar un documento e inmediatamente aprobarlo para que quede disponible para la asignación de números de control. Este método simula en una sola llamada la creación del ciclo, agregar documento, cerrar el ciclo y aprobarlo. Por eso es altamente recomendable para facturación en vivo o en línea.

En el Body de la petición están los datos mínimos para crear una factura, existen variedad de propiedades para distintos planteamientos, puede ver todos los campos existentes en el apartado de [Crear documentos](https://www.postman.com/unidigital/workspace/digitalinvoice/folder/7522266-9a962ac1-9d6e-454a-be25-91b0d3d79a52?action=share&source=copy-link&creator=35084370&ctx=documentation).

A la hora de crear un documento, el API le devolverá como respuesta el **GUID** del documento creado, recomendamos guardar dicho GUID por ciertos motivos, uno de ellos es para poder identificar mucho mejor el documento creado, para saber todos los motivos de porque es importante, puede leerlo en el apartado de [Preguntas Frecuentes](https://www.postman.com/unidigital/workspace/digitalinvoice/folder/7522266-e98c78c7-1c30-4b44-b88d-0dc6ea26d84d?action=share&source=copy-link&creator=35084370&ctx=documentation)


---

### Obtener Nro. de Control (GET)
- **Category:** Tutoriales > Facturación en línea
- **Summary & Usage:**
Muchas veces nos han preguntado el porqué no devolvemos el Nro. de Control de una vez cuando creas un documento, eso es porque la asignación de Nro. de Control no es de forma inmediata, es decir, es asíncrono.

Teniendo eso en cuenta, debes consultar el Nro.de Control del documento depués de haber pasado un aproximado de 5-7 minutos.

Si guardaste el GUID del documento que creaste con anterioridad, puedes utilizar esta petición, donde solamente tienes que pasarle dicho GUID, y te entregaremos información del documento, entre esa información el **Nro. de Control.**

Hay muchos casos que no guardan el GUID del documento, no hay problema en esos casos, debido a que tenemos distintas formas de recuperar un documento, tales como:

- [Buscar por Serie y Número de Doucmento](https://www.postman.com/unidigital/workspace/digitalinvoice/request/7522266-1bf2afbe-b148-4eaf-a1db-7f5f565757d6?action=share&source=copy-link&creator=35084370&ctx=documentation)
    
- [Buscar por Número de Documento](https://www.postman.com/unidigital/workspace/digitalinvoice/request/7522266-ed6a9c21-90f9-484f-ab76-5eb8309fc929?action=share&source=copy-link&creator=35084370&ctx=documentation)
    
- [Buscar por SystemReference](https://www.postman.com/unidigital/workspace/digitalinvoice/request/7522266-0e792049-7761-4a99-81f9-ae8ed2d0d667?action=share&source=copy-link&creator=35084370&ctx=documentation)


---

### Anular documento (POST)
- **Category:** Tutoriales > Facturación en línea
- **Summary & Usage:**
En caso de que el documento fiscal ya **ASIGNADO**, tenga un error y se necesite anular, puede disponer de este Request, donde solamente le pedirá el **Nro. de Control** del documento a anular.


---

### Iniciar sesión (POST)
- **Category:** Tutoriales > Facturación por lote
- **Summary & Usage:**
Como cualquier inicio de sesión, necesitas las credenciales que te permitirán acceder al ambiente, donde como respuesta recibirás un token de tipo JWT y el resto de solicitudes deberás acompañarla con un header del tipo Bearer junto con el token.

Queremos informarte que antes de enviar la contraseña debe aplicarse un Sha512 y el resultado deberá ser usado como contraseña, te recomendamos usar la siguiente herramienta [https://emn178.github.io/online-tools/sha512.html](https://emn178.github.io/online-tools/sha512.html)

_**NOTA:**_ En caso de no poseer credenciales para el API, comunicate a este correo [<b>api@unidigital.global</b>](https://mailto:api@unidigital.global)**,** donde tienes que dar tus datos personales (Nombre, RIF, Teléfono y Correo Electrónico), y te crearemos un usuario API para que puedas conectarte.


---

### Abrir Ciclo (POST)
- **Category:** Tutoriales > Facturación por lote
- **Summary & Usage:**
#### Paso 1: Abrir ciclo

Crea un ciclo dentro del API con el StrongId de la Serie donde quieres abrir el ciclo, y retorna el StrongId (GUID) que representa al Ciclo, este dato es importante y será utilizado posteriormente para ejecutar acciones sobre el ciclo, y también para agregar documentos.


---

### Agregar Documentos al Ciclo (POST)
- **Category:** Tutoriales > Facturación por lote
- **Summary & Usage:**
#### Paso 2: Agregar documentos al ciclo

- La intención es indicar hasta un maximo de 500 documentos para agregar a un ciclo o lote determinado.
    
- Solo se pueden agregar documentos a Ciclos que esten actualmente con estatus Abierto.
    
- Puedes agregar todo tipo de documentos en un Ciclo (FA, NC, ND, GD).
    
- A diferencia de la facturación en línea, aqui no te devuelve el GUID del documento
    

En el Body de la petición están los datos mínimos para crear un documento, existen variedad de propiedades para distintos planteamientos, puede ver todos los campos existentes en el apartado de [Crear documentos](https://www.postman.com/unidigital/workspace/digitalinvoice/folder/7522266-9a962ac1-9d6e-454a-be25-91b0d3d79a52?action=share&source=copy-link&creator=35084370&ctx=documentation).


---

### Cerrar Ciclo (POST)
- **Category:** Tutoriales > Facturación por lote
- **Summary & Usage:**
#### Paso 3: Cerrar ciclo

Luego de agregar todos los documentos al ciclo, tienes que cerrarlo y vale acotar que al cerrar un ciclo ya no podrás agregar documentos, y solo podrás **Aprobarlo** o **Cancelarlo**.


---

### Aprobar Ciclo (POST)
- **Category:** Tutoriales > Facturación por lote
- **Summary & Usage:**
Al Aprobar un ciclo le esta indicando al Sistema que está conforme con su contenido y que el ciclo queda disponible para la asignación de los números de control y conversión a documento fiscal.


---

### Cancelar Ciclo (POST)
- **Category:** Tutoriales > Facturación por lote
- **Summary & Usage:**
Al Cancelar un ciclo le esta indicando al Sistema que rechazas el contenido del ciclo y que este no debe afectar las numeraciones, libros de ventas, etc. El ciclo quedará disponible para ser eliminado en cualquier momento.


---

### Obtener Nros. de Control (GET)
- **Category:** Tutoriales > Facturación por lote
- **Summary & Usage:**
Muchas veces nos han preguntado el porqué no devolvemos el Nro. de Control de una vez cuando creas un documento, eso es porque la asignación de Nro. de Control no es de forma inmediata, es decir, es asíncrono.

Teniendo eso en cuenta, debes consultar el Nro.de Control del documento depués de haber pasado un aproximado de 5-7 minutos.

Con esta petición te permitirá consultar los Nros. de Control de forma paginada, haciendo así la consulta más eficiente que consultar uno por uno.


---

### Anular documento (POST)
- **Category:** Tutoriales > Facturación por lote
- **Summary & Usage:**
En caso de que el documento fiscal ya **ASIGNADO**, tenga un error y se necesite anular, puede disponer de este Request, donde solamente le pedirá el **Nro. de Control** del documento a anular.


---

