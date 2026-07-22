<!-- STRUCTURAL_SCHEMA_START
This document contains technical API endpoint specifications formatted for LLM parsing.
Each endpoint follows this exact structure:

### [HTTP_METHOD] [Endpoint Name]
- **Category:** [Folder Hierarchy]
- **Endpoint:** `[HTTP_METHOD] [URL/Path]`
- **Headers:** (Optional) List of key-value header parameters
- **Query Parameters:** (Optional) List of URL query parameters
- **Body Mode:** (Optional) Payload type (e.g., raw, urlencoded)
- **Body Payload:** (Optional) Request body schema/JSON sample
- **Responses:** (Optional) Array of recorded example responses:
  - **[Response Name]** (Status: [Code] [Status Text])
    - Headers: Recorded response headers
    - Body: Output response payload (JSON/Text)
STRUCTURAL_SCHEMA_END -->

# API Technical Specifications
**Collection Name:** DigitalInvoice - Facturación Digital
**Total Endpoints:** 75

---

### POST Iniciar sesion
- **Category:** Inicio de sesion
- **Endpoint:** `POST {{core_url}}/user/login` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "UserName": "api@unidigital.global",
    "Password": "fb42dc834d6cbbb38838713a6c321b9c970dd079z933abb7bf2f8906eb528cb4c3ee003ebc427048e4be1180007107e1b9f23f30e1a973f94fdae9c66f855874"
    
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "userName": "miusuario@unidigital.global",
    "accessToken": "tu-jwt",
    "refreshToken": "",
    "series": [
        {
            "name": "0",
            "mailTemplateFile": "",
            "strongId": "a1a81b57-d2a3-4025-bf49-cf714354d468"
        },
        {
            "name": "A",
            "mailTemplateFile": "",
            "strongId": "bff47ea8-ec26-4e31-82dd-4c162eb04201"
        },
        {
            "name": "B",
            "mailTemplateFile": "",
            "strongId": "a9f067df-0eb9-415d-9b5c-33c067a895bc"
        }
    ],
    "templates": [
        {
            "name": "SandboxBS-USD",
            "description": "Template",
            "created": "Aug 21 202"
        }
    ],
    "information": [
        "Por favor comunique la siguiente información a soporte@unidigital.global",
        "La serie 0 con strongid a1a81b57-d2a3-4025-bf49-cf714354d468 no tiene configurada una plantilla de correo",
        "La serie A con strongid bff47ea8-ec26-4e31-82dd-4c162eb04201 no tiene configurada una plantilla de correo",
        "La serie B con strongid a9f067df-0eb9-415d-9b5c-33c067a895bc no tiene configurada una plantilla de correo"
    ],
    "environment": "QA"
}
```
  - **401** (Status: 401 Unauthorized)
    - **Response Headers:** `Content-Type: application/json`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "code": "0000",
            "message": "El usuario o la contraseña son incorrectos",
            "extra": ""
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Factura
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "FA", 
    "Number": 617, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",

    "Currency": "USD",
    "ExemptAmount": 10, 
    "TaxBase": 8, 
    "TaxBaseReduced": 2,
    "Subtotal": 20,
    "Discount": 0, 
    "PreviousBalance": 0,
    "SubtotalPlusDiscount": 20, 
    "TaxPercent": 16, 
    "TaxPercentReduced": 8,
    "TaxPercentSumptuary": 31,
    "TaxAmount": 1.28, 
    "TaxAmountReduced": 0.16,
    "TaxAmountSumptuary": 0,
    "Taxes": 1.44,
    "Total": 21.54, 
    "IGTFBaseAmount": 21.44, 
    "IGTFAmount": 0.6432,
    "IGTFPercentage": 3, 
    "GrandTotal": 22.0832,
    "AmountLetters": "", 
    
    "ConversionCurrency":"VES",
    "ExemptAmountVES": 1000,
    "TaxBaseVES": 800,
    "TaxBaseReducedVES": 200,
    "TaxPercentSumptuaryVES": 0,
    "SubtotalVES": 2000,
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "SubtotalPlusDiscountVES": 2000,
    "TaxAmountVES": 128,
    "TaxAmountReducedVES": 16,
    "TaxAmountSumptuaryVES": 0,
    "TotalVES": 2144,
    "IGTFBaseAmountVES": 2144,
    "IGTFAmountVES": 64.32,
    "GrandTotalVES": 2208.32,
    "AmountLettersVES": "",

    "ExchangeRate": 100,

    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { }, 

    // Solo aplica si la factura ya ha recibido pagos
    "Payments": [
        {
            "PaymentMethod": "p2p",
            "Currency": "VES",
            "ConversionCurrency": "USD",
            "Amount": 10,
            "AmountVES": 1000,
            "PaymentDate": "2025-06-03",
            "ExchangeRate": 100,
            "Description": "Pago"
        }
    ],

    // Solo aplica para transportes 
    "Transport": {
        "TransportType": "Camión de carga",
        "TransportCode": "CT-2025-001",
        "Description": "Envío de mercancía general",
        "DeparturePoint": "Valencia, Carabobo",
        "ArrivalPoint": "Maracaibo, Zulia",
        "DepartureDate": "2025-06-02 08:00:00",
        "ArrivalDate": "2025-06-03 18:00:00",
        "DeliveryPlace": "Almacén Central Maracaibo",
        "ReceptionPlace": "Distribuidora Los Olivos",
        "TransportPlate": "YAB123C"
    },

    // Solo aplica para agencias de viaje
    "Travel": {
        "PassengerName": "Carlos Pérez",
        "PassengerFiscalRegistryType": "V",
        "PassengerFiscalRegistry": "15678901",
        "PassengerAddress": "Av. Principal, Urb. La Campiña, Caracas",
        "PassengerPhone": "0412-5551234",
        "TransportName": "Conviasa",
        "TicketNumber": "CONV-7B3K9P",
        "DepartureDate": "2025-06-02 07:30:00",
        "ArrivalDate": "2025-06-02 09:15:00",
        "DeparturePoint": "Caracas (CCS)",
        "ArrivalPoint": "Porlamar (PMV)",
        "DeliveryCondition": "Equipaje de mano (1 maleta)",
        "PortName": "Aeropuerto de Maiquetía"
    },

    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 10,
            "Amount": 10,
            "TaxAmount": 0,
            "TaxPercent": 0,
            "TaxCode": "E",
            "IsExempt": true,
            "OperationCode": "C001",
            "AmountPlusDiscount": 10,
            "TotalAmount": 10,
            "ProductType": 1
        },
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 8,
            "Amount": 8,
            "TaxAmount": 1.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 8,
            "TotalAmount": 9.28,
            "ProductType": 1
        },
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 2,
            "Amount": 2,
            "TaxAmount": 0.16,
            "TaxPercent": 8,
            "TaxCode": "R",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 2,
            "TotalAmount": 2.16,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200 - Asignacion asincrona** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **200 - Asignacion en linea** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5",
        "serie": "",
        "number": 1,
        "controlNumber": 1,
        "controlNumberFormatted": "00-00000001",
        "currentStatus": 4,
        "serieName": "0"
    },
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 603,
            "fiscalRegistry": "J297182748",
            "name": "Arvel",
            "emissionDateAndTime": "2025-04-14T17:41:30.285Z",
            "address": "52167 Gutmann Meadows",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "Property",
                    "whatIsEval": "Phone",
                    "errorMessage": "'Phone' no debería estar vacío."
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "DocumentCantBeBuild",
                    "errorMessage": "No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos"
                }
            ],
            "message": "Property Phone 'Phone' no debería estar vacío.\nBusinessRule DocumentCantBeBuild No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos\n",
            "code": "000",
            "extra": "",
            "batch": "0d3a46c3-baef-47e7-b8d7-61d7e8d9ff51"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```
  - **BusinessRule 400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 1,
            "fiscalRegistry": "J297182748",
            "name": "Nathan",
            "emissionDateAndTime": "2025-04-14T17:40:52.834Z",
            "address": "2313 Sim Pass",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "NumberMustBeUnique",
                    "errorMessage": "Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e",
                    "data": {
                        "documentStrongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e"
                     }

                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "EnsureNumberCorrelativeByDocumentType",
                    "errorMessage": "El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial",
                    "data": {
                        "documentStrongId": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5"
                     }
                }
            ],
            "message": "BusinessRule NumberMustBeUnique Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e\nBusinessRule EnsureNumberCorrelativeByDocumentType El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial\n",
            "code": "000",
            "extra": "",
            "batch": "dbb6d5a5-6262-40cd-966f-9ca73f80519f"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Factura Datos Minimos
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "FA", 
    "Number": 2, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",

    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 

    "Currency": "USD",
    "ExemptAmount": 0, 
    "TaxBase": 100, 
    "Subtotal": 100,
    "Discount": 0,
    "SubtotalPlusDiscount": 100,
    "TaxAmount": 16, 
    "TaxPercent": 16, 
    "Taxes": 16,
    "Total": 116,
    "GrandTotal": 116,

    "TaxPercentReduced": 8,
    "TaxPercentSumptuary": 31,
    "IGTFPercentage": 3,
    
    "ConversionCurrency":"VES",
    "ExemptAmountVES": 0,
    "TaxBaseVES": 1000,
    "SubtotalVES": 1000,
    "DiscountVES": 0,
    "SubtotalPlusDiscountVES": 1000,
    "TaxAmountVES": 160,
    "TaxesVES": 160,
    "TotalVES": 1160,
    "GrandTotalVES": 1160,
    "ExchangeRate": 10,
   
    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 100,
            "Amount": 100,
            "TaxAmount": 16,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 100,
            "TotalAmount": 116,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "366ef62b-a001-4947-9e91-468252b2b2b8",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Factura de Terceros
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "FA", 
    "Number": {{$timestamp}}, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
    "Currency": "USD",
    "PreviousBalance": 0, 
    "Discount": 0, 
    "ExemptAmount": 100, 
    "TaxBase": 100, 
    "TaxAmount": 16, 
    "TaxPercent": 16, 
    "Total": 216, 
    "IGTFBaseAmount": 216, 
    "IGTFAmount": 6.48,
    "IGTFPercentage": 3, 
    "GrandTotal": 222.48,
    "AmountLetters": "UN MIL SEISCIENTOS DIEZ CON 01/100", 
    
    "ConversionCurrency":"VES",
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "ExemptAmountVES": 1125.48,
    "TaxBaseVES": 1125.48,
    "TaxAmountVES": 180.07,
    "TotalVES": 2431.03,
    "IGTFBaseAmountVES": 2431.03,
    "IGTFAmountVES": 72.9309,
    "GrandTotalVES": 2503.9609,
    "AmountLettersVES": "UN MIL SEISCIENTOS DIEZ CON 01/100",
    "ExchangeRate": 11.2548,
   
    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { },        
    "ShippingAddress":"{{$randomStreetAddress}}",

    // Campos terceros
    "ExemptAmountThird": 100,
    "TaxAmountThird": 100,
    "TaxBaseThird": 100,
    "TaxPercentThird": 100,
    "TotalThird": 100,
    "ExemptAmountThirdVES": 100,
    "TaxAmountThirdVES": 100,
    "TaxBaseThirdVES": 100,
    "TotalThirdVES": 100,
    "IsThird": true,

   
    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 301.72,
            "Amount": 301.72,
            "TaxAmount": 48.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 301.72,
            "TotalAmount":350,
            "ProductType": 1,
            
            // Campos terceros
            "FiscalRegistryCodeThird": "J",
            "FiscalRegistryThird": "4000000",
            "NameThird": "La Otra Empresa"
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "c5ebbdef-2bfd-49b6-a507-81c1fcfc8250",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Factura de Solo Terceros (con todas las alicuotas)
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "FA",
    "Number": 626,
    "EmissionDateAndTime": "{{$isoTimestamp}}",
    "Name": "Cliente Prueba Documentacion",
    "FiscalRegistryCode": "J",
    "FiscalRegistry": "297182748",
    "PaymentType": "Contado",
    "Address": "Calle Principal de Yare",
    "Phone": 2123310585,
    "EmailTo": "api@unidigital.global",
    "Currency": "USD",
    "ExchangeRate": 11.2548,
    "ConversionCurrency": "VES",
    "Sucursal": "Principal",

    "ExemptAmount": 0,
    "TaxBase": 0,
    "TaxAmount": 0,
    "TaxPercent": 16,
    "TaxBaseReduced": 0,
    "TaxAmountReduced": 0,
    "TaxPercentReduced": 8,
    "TaxBaseSumptuary": 0,
    "TaxAmountSumptuary": 0,
    "TaxPercentSumptuary": 31,
    "Subtotal": 0,
    "Taxes": 0,
    "IGTFBaseAmount": 0,
    "IGTFAmount": 0,
    "IGTFPercentage": 3,
    
    "Total": 0,
    "GrandTotal": 355, 
    "AmountLetters": "TRESCIENTOS CINCUENTA Y CINCO CON 00/100",

    "ExemptAmountVES": 0,
    "TaxBaseVES": 0,
    "TaxAmountVES": 0,
    "TotalVES": 0,
    "GrandTotalVES": 3995.45,
    "AmountLettersVES": "TRES MIL NOVECIENTOS NOVENTA Y CINCO CON 45/100",

    "TaxBaseThird": 100,
    "TaxPercentThird": 16,
    "TaxAmountThird": 16,
    "TaxBaseReducedThird": 100,
    "TaxPercentReducedThird": 8,
    "TaxAmountReducedThird": 8,
    "TaxBaseSumptuaryThird": 100,
    "TaxPercentSumptuaryThird": 31,
    "TaxAmountSumptuaryThird": 31, 
    "TotalThird": 355,            

    "TaxBaseThirdVES": 1125.48,
    "TaxAmountThirdVES": 180.08,
    "TaxBaseReducedThirdVES": 1125.48,
    "TaxAmountReducedThirdVES": 90.04,
    "TaxBaseSumptuaryThirdVES": 1125.48,
    "TaxAmountSumptuaryThirdVES": 348.90,
    "TotalThirdVES": 3995.45,
    "IsThird": true,


    "Details": [
        {
            "Description": "Servicio General 16",
            "Quantity": 1,
            "UnitPrice": 100,
            "Amount": 100,
            "AmountPlusDiscount": 100,
            "TaxAmount": 16,
            "TaxPercent": 16,
            "TaxCode": "G",
            "ProductType": 1,
            "OperationCode": "001",
            "IsExempt": false,
            "TotalAmount": 116,
            "FiscalRegistryCodeThird": "J",
            "FiscalRegistryThird": "400000000",
            "NameThird": "Aliado General C.A."
        },
        {
            "Description": "Servicio Reducido 8",
            "Quantity": 1,
            "UnitPrice": 100,
            "Amount": 100,
            "AmountPlusDiscount": 100,
            "TaxAmount": 8,
            "TaxPercent": 8,
            "TaxCode": "R",
            "ProductType": 1,
            "OperationCode": "001",
            "IsExempt": false,
            "TotalAmount": 108,
            "FiscalRegistryCodeThird": "J",
            "FiscalRegistryThird": "500000000",
            "NameThird": "Aliado Reducido C.A."
        },
        {
            "Description": "Servicio Suntuario 31",
            "Quantity": 1,
            "UnitPrice": 100,
            "Amount": 100,
            "AmountPlusDiscount": 100,
            "TaxAmount": 31,
            "TaxPercent": 31,
            "TaxCode": "A",
            "ProductType": 1,
            "OperationCode": "001",
            "IsExempt": false,
            "TotalAmount": 131,
            "FiscalRegistryCodeThird": "J",
            "FiscalRegistryThird": "600000000",
            "NameThird": "Aliado Suntuario C.A."
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "c5ebbdef-2bfd-49b6-a507-81c1fcfc8250",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Factura con Descuento Global
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
  "SerieStrongId": "{{var_company_serie_strongid}}", 
  "SucursalStrongId": "Obtener de GET /commercialOffice",
  "DocumentType": "FA",
  "Number": 634,
  "EmissionDateAndTime": "2025-11-23T13:35:44.924Z",
  "Name": "ANTONELLA LOBOSCO CAMPIGLIA",
  "FiscalRegistryCode": "V",
  "FiscalRegistry": "099631283",
  "Address": "Urb. La Urbina Calle 14 Resd. Lamare Piso 5 Apto 52 Edificio No Identificada Distrito Capital Caracas Venezuela",
  "Phone": "212-2415263",
  "EmailTo": "api@unidigital.global",
  "PaymentType": "De Contado",
  "Currency": "VES",

  "Discount": 20000,
  "ExemptAmount": 5121,
  "TaxBase": 2560,
  "TaxAmount": 409.60,
  "TaxPercent": 16,
  "TaxPercentReduced": 8,
  "TaxPercentSumptuary": 31,
  "TaxBaseReduced": 12804,
  "TaxBaseSumptuary": 512,
  "TaxAmountReduced": 1024.32,
  "TaxAmountSumptuary": 158.72,
  "Total": 22589.6410,
  "IGTFBaseAmount": 0,
  "IGTFAmount": 0,
  "IGTFPercentage": 3,
  "GrandTotal": 22589.6410,

  "ConversionCurrency": "VES",
  "DiscountVES": 20000,
  "ExemptAmountVES": 5121,
  "TaxBaseVES": 2560,
  "TaxAmountVES": 409.60,
  "TaxBaseReducedVES": 12804,
  "TaxBaseSumptuaryVES": 512,
  "TaxAmountSumptuaryVES": 158.72,
  "TaxAmountReducedVES": 1024.32,
  "TotalVES": 22589.6410,
  "IGTFBaseAmountVES": 0,
  "IGTFAmountVES": 0,
  "GrandTotalVES": 22589.6410,

  "ExchangeRate": 1,
  "Note1": "",
  "Note2": "",
  "Note3": "",
  "Extra": "",
  "Details": [
    {
      "Description": "IVA ADICIONAL",
      "Quantity": 1,
      "UnitPrice": 1000,
      "Amount": 1000,
      "TaxAmount": 310,
      "TaxPercent": 31,
      "TaxCode": "A",
      "IsExempt": false,
      "OperationCode": "003",
      "AmountPlusDiscount": 1000,
      "TotalAmount": 1310,
      "ProductType": 2
    },
    {
      "Description": "IVA REDUCIDO",
      "Quantity": 1,
      "UnitPrice": 25000,
      "Amount": 25000,
      "TaxAmount": 2000,
      "TaxPercent": 8,
      "TaxCode": "R",
      "IsExempt": false,
      "OperationCode": "002",
      "AmountPlusDiscount": 25000,
      "TotalAmount": 27000,
      "ProductType": 2
    },
    {
      "Description": "IVA GENERAL",
      "Quantity": 1,
      "UnitPrice": 5000,
      "Amount": 5000,
      "TaxAmount": 800,
      "TaxPercent": 16,
      "TaxCode": "G",
      "IsExempt": false,
      "OperationCode": "001",
      "AmountPlusDiscount": 5000,
      "TotalAmount": 5800,
      "ProductType": 2
    },
    {
      "Description": "EXENTO",
      "Quantity": 1,
      "UnitPrice": 10000,
      "Amount": 10000,
      "TaxAmount": 0,
      "TaxPercent": 0,
      "TaxCode": "E",
      "IsExempt": true,
      "OperationCode": "004",
      "AmountPlusDiscount": 10000,
      "TotalAmount": 10000,
      "ProductType": 2
    }
  ]
},
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 603,
            "fiscalRegistry": "J297182748",
            "name": "Arvel",
            "emissionDateAndTime": "2025-04-14T17:41:30.285Z",
            "address": "52167 Gutmann Meadows",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "Property",
                    "whatIsEval": "Phone",
                    "errorMessage": "'Phone' no debería estar vacío."
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "DocumentCantBeBuild",
                    "errorMessage": "No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos"
                }
            ],
            "message": "Property Phone 'Phone' no debería estar vacío.\nBusinessRule DocumentCantBeBuild No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos\n",
            "code": "000",
            "extra": "",
            "batch": "0d3a46c3-baef-47e7-b8d7-61d7e8d9ff51"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```
  - **BusinessRule 400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 1,
            "fiscalRegistry": "J297182748",
            "name": "Nathan",
            "emissionDateAndTime": "2025-04-14T17:40:52.834Z",
            "address": "2313 Sim Pass",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "NumberMustBeUnique",
                    "errorMessage": "Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e",
                    "data": {
                        "documentStrongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e"
                     }
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "EnsureNumberCorrelativeByDocumentType",
                    "errorMessage": "El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial",
                    "data": {
                        "documentStrongId": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5"
                     }
                }
            ],
            "message": "BusinessRule NumberMustBeUnique Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e\nBusinessRule EnsureNumberCorrelativeByDocumentType El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial\n",
            "code": "000",
            "extra": "",
            "batch": "dbb6d5a5-6262-40cd-966f-9ca73f80519f"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Factura con Deducible
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
  "SerieStrongId": "{{var_company_serie_strongid}}", 
  "SucursalStrongId": "Obtener de GET /commercialOffice",
  "DocumentType": "FA",
  "Number": 634,
  "EmissionDateAndTime": "2025-11-23T13:35:44.924Z",
  "Name": "ANTONELLA LOBOSCO CAMPIGLIA",
  "FiscalRegistryCode": "V",
  "FiscalRegistry": "099631283",
  "Address": "Urb. La Urbina Calle 14 Resd. Lamare Piso 5 Apto 52 Edificio No Identificada Distrito Capital Caracas Venezuela",
  "Phone": "212-2415263",
  "EmailTo": "api@unidigital.global",
  "PaymentType": "De Contado",
  "Currency": "VES",

  "Deductible": 20000,
  "ExemptAmount": 5121,
  "TaxBase": 2560,
  "TaxAmount": 409.60,
  "TaxPercent": 16,
  "TaxPercentReduced": 8,
  "TaxPercentSumptuary": 31,
  "TaxBaseReduced": 12804,
  "TaxBaseSumptuary": 512,
  "TaxAmountReduced": 1024.32,
  "TaxAmountSumptuary": 158.72,
  "Total": 22589.6410,
  "IGTFBaseAmount": 0,
  "IGTFAmount": 0,
  "IGTFPercentage": 3,
  "GrandTotal": 22589.6410,

  "ConversionCurrency": "VES",
  "DeductibleVES": 20000,
  "ExemptAmountVES": 5121,
  "TaxBaseVES": 2560,
  "TaxAmountVES": 409.60,
  "TaxBaseReducedVES": 12804,
  "TaxBaseSumptuaryVES": 512,
  "TaxAmountSumptuaryVES": 158.72,
  "TaxAmountReducedVES": 1024.32,
  "TotalVES": 22589.6410,
  "IGTFBaseAmountVES": 0,
  "IGTFAmountVES": 0,
  "GrandTotalVES": 22589.6410,

  "ExchangeRate": 1,
  "Note1": "",
  "Note2": "",
  "Note3": "",
  "Extra": "",
  "Details": [
    {
      "Description": "IVA ADICIONAL",
      "Quantity": 1,
      "UnitPrice": 1000,
      "Amount": 1000,
      "TaxAmount": 310,
      "TaxPercent": 31,
      "TaxCode": "A",
      "IsExempt": false,
      "OperationCode": "003",
      "AmountPlusDiscount": 1000,
      "TotalAmount": 1310,
      "ProductType": 2
    },
    {
      "Description": "IVA REDUCIDO",
      "Quantity": 1,
      "UnitPrice": 25000,
      "Amount": 25000,
      "TaxAmount": 2000,
      "TaxPercent": 8,
      "TaxCode": "R",
      "IsExempt": false,
      "OperationCode": "002",
      "AmountPlusDiscount": 25000,
      "TotalAmount": 27000,
      "ProductType": 2
    },
    {
      "Description": "IVA GENERAL",
      "Quantity": 1,
      "UnitPrice": 5000,
      "Amount": 5000,
      "TaxAmount": 800,
      "TaxPercent": 16,
      "TaxCode": "G",
      "IsExempt": false,
      "OperationCode": "001",
      "AmountPlusDiscount": 5000,
      "TotalAmount": 5800,
      "ProductType": 2
    },
    {
      "Description": "EXENTO",
      "Quantity": 1,
      "UnitPrice": 10000,
      "Amount": 10000,
      "TaxAmount": 0,
      "TaxPercent": 0,
      "TaxCode": "E",
      "IsExempt": true,
      "OperationCode": "004",
      "AmountPlusDiscount": 10000,
      "TotalAmount": 10000,
      "ProductType": 2
    }
  ]
},
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 603,
            "fiscalRegistry": "J297182748",
            "name": "Arvel",
            "emissionDateAndTime": "2025-04-14T17:41:30.285Z",
            "address": "52167 Gutmann Meadows",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "Property",
                    "whatIsEval": "Phone",
                    "errorMessage": "'Phone' no debería estar vacío."
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "DocumentCantBeBuild",
                    "errorMessage": "No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos"
                }
            ],
            "message": "Property Phone 'Phone' no debería estar vacío.\nBusinessRule DocumentCantBeBuild No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos\n",
            "code": "000",
            "extra": "",
            "batch": "0d3a46c3-baef-47e7-b8d7-61d7e8d9ff51"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```
  - **BusinessRule 400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 1,
            "fiscalRegistry": "J297182748",
            "name": "Nathan",
            "emissionDateAndTime": "2025-04-14T17:40:52.834Z",
            "address": "2313 Sim Pass",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "NumberMustBeUnique",
                    "errorMessage": "Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e"
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "EnsureNumberCorrelativeByDocumentType",
                    "errorMessage": "El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial"
                }
            ],
            "message": "BusinessRule NumberMustBeUnique Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e\nBusinessRule EnsureNumberCorrelativeByDocumentType El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial\n",
            "code": "000",
            "extra": "",
            "batch": "dbb6d5a5-6262-40cd-966f-9ca73f80519f"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Factura Descuento por ítem
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "FA", 
    "Number": 625, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",

    "Currency": "USD",
    "ExemptAmount": 10, 
    "TaxBase": 4, 
    "TaxBaseReduced": 2,
    "Subtotal": 16,
    "Discount": 0, 
    "PreviousBalance": 0,
    "SubtotalPlusDiscount": 16, 
    "TaxPercent": 16, 
    "TaxPercentReduced": 8,
    "TaxPercentSumptuary": 31,
    "TaxAmount": 0.64, 
    "TaxAmountReduced": 0.16,
    "TaxAmountSumptuary": 0,
    "Taxes": 0.80,
    "Total": 16.8, 
    "IGTFBaseAmount": 0, 
    "IGTFAmount": 0,
    "IGTFPercentage": 3, 
    "GrandTotal": 16.8,
    "AmountLetters": "", 
    
    "ConversionCurrency":"VES",
    "ExemptAmountVES": 1000,
    "TaxBaseVES": 400,
    "TaxBaseReducedVES": 200,
    "TaxPercentSumptuaryVES": 0,
    "SubtotalVES": 1600,
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "SubtotalPlusDiscountVES": 1600,
    "TaxAmountVES": 64,
    "TaxAmountReducedVES": 16,
    "TaxAmountSumptuaryVES": 0,
    "TotalVES": 1680,
    "IGTFBaseAmountVES":0,
    "IGTFAmountVES": 0,
    "GrandTotalVES": 1680,
    "AmountLettersVES": "",

    "ExchangeRate": 100,

    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { }, 

    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 10,
            "Amount": 10,
            "TaxAmount": 0,
            "TaxPercent": 0,
            "TaxCode": "E",
            "IsExempt": true,
            "OperationCode": "C001",
            "AmountPlusDiscount": 10,
            "TotalAmount": 10,
            "ProductType": 1
        },
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 8,
            "Amount": 8,
            "TaxAmount": 0.64, // AmountPlusDiscount * TaxPercent(%)
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "UnitPriceDiscount": 4, //Descuento por cada Unidad
            "Discount": 4, //UnitPriceDicount * Quantity
            "AmountPlusDiscount": 4,
            "TotalAmount": 4.64,
            "ProductType": 1
        },
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 2,
            "Amount": 2,
            "TaxAmount": 0.16,
            "TaxPercent": 8,
            "TaxCode": "R",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 2,
            "TotalAmount": 2.16,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 603,
            "fiscalRegistry": "J297182748",
            "name": "Arvel",
            "emissionDateAndTime": "2025-04-14T17:41:30.285Z",
            "address": "52167 Gutmann Meadows",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "Property",
                    "whatIsEval": "Phone",
                    "errorMessage": "'Phone' no debería estar vacío."
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "DocumentCantBeBuild",
                    "errorMessage": "No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos"
                }
            ],
            "message": "Property Phone 'Phone' no debería estar vacío.\nBusinessRule DocumentCantBeBuild No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos\n",
            "code": "000",
            "extra": "",
            "batch": "0d3a46c3-baef-47e7-b8d7-61d7e8d9ff51"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```
  - **BusinessRule 400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 1,
            "fiscalRegistry": "J297182748",
            "name": "Nathan",
            "emissionDateAndTime": "2025-04-14T17:40:52.834Z",
            "address": "2313 Sim Pass",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "NumberMustBeUnique",
                    "errorMessage": "Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e"
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "EnsureNumberCorrelativeByDocumentType",
                    "errorMessage": "El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial"
                }
            ],
            "message": "BusinessRule NumberMustBeUnique Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e\nBusinessRule EnsureNumberCorrelativeByDocumentType El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial\n",
            "code": "000",
            "extra": "",
            "batch": "dbb6d5a5-6262-40cd-966f-9ca73f80519f"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Factura con Metodos de Pago
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "FA", 
    "Number": 617, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",

    "Currency": "USD",
    "ExemptAmount": 10, 
    "TaxBase": 8, 
    "TaxBaseReduced": 2,
    "Subtotal": 20,
    "Discount": 0, 
    "PreviousBalance": 0,
    "SubtotalPlusDiscount": 20, 
    "TaxPercent": 16, 
    "TaxPercentReduced": 8,
    "TaxPercentSumptuary": 31,
    "TaxAmount": 1.28, 
    "TaxAmountReduced": 0.16,
    "TaxAmountSumptuary": 0,
    "Taxes": 1.44,
    "Total": 21.54, 
    "IGTFBaseAmount": 21.44, 
    "IGTFAmount": 0.6432,
    "IGTFPercentage": 3, 
    "GrandTotal": 22.0832,
    "AmountLetters": "", 
    
    "ConversionCurrency":"VES",
    "ExemptAmountVES": 1000,
    "TaxBaseVES": 800,
    "TaxBaseReducedVES": 200,
    "TaxPercentSumptuaryVES": 0,
    "SubtotalVES": 2000,
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "SubtotalPlusDiscountVES": 2000,
    "TaxAmountVES": 128,
    "TaxAmountReducedVES": 16,
    "TaxAmountSumptuaryVES": 0,
    "TotalVES": 2144,
    "IGTFBaseAmountVES": 2144,
    "IGTFAmountVES": 64.32,
    "GrandTotalVES": 2208.32,
    "AmountLettersVES": "",

    "ExchangeRate": 100,

    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { }, 

    "Payments": [
        // Pago en dolares
        {
            "PaymentMethod": "cash",        // Código del metodo de Pago 
            "Currency": "USD",             // Moneda del pago
            "ConversionCurrency": "VES",   // Moneda conversion
            "Amount": 10,                  // Monto recibido
            "AmountVES": 1000,             // Conversión del monto recibido
            "PaymentDate": "2025-06-03",   // Fecha de Pago
            "ExchangeRate": 100,           // Tasa de Cambio
            "Description": "Pago en dolares"          // Descripción del Pago (Opcional)
        },
        // Pago en bolivares
        {
            "PaymentMethod": "p2p",        // Código del metodo de Pago 
            "Currency": "VES",             // Moneda del pago
            "ConversionCurrency": "VES",   // Moneda conversion
            "Amount": 1000,                  // Monto recibido
            "AmountVES": 1000,             // Conversión del monto recibido
            "PaymentDate": "2025-06-03",   // Fecha de Pago
            "ExchangeRate": 1,           // Tasa de Cambio
            "Description": "Pago en bolivares"          // Descripción del Pago (Opcional)
        },
        // Codigo de pago personalizado
        {
            "PaymentMethod": "custom",        // Siempre debe ser custom
            "CustomPaymentMethod": "01",   // Se debe indicar cuales son los codigos de los metodos de pago
            "Currency": "VES",             // Moneda del pago
            "ConversionCurrency": "VES",   // Moneda conversion
            "Amount": 1000,                  // Monto recibido
            "AmountVES": 1000,             // Conversión del monto recibido
            "PaymentDate": "2025-06-03",   // Fecha de Pago
            "ExchangeRate": 1,           // Tasa de Cambio
            "Description": "Pago en bolivares"          // Descripción del Pago (Opcional)
        }
    ],

    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 10,
            "Amount": 10,
            "TaxAmount": 0,
            "TaxPercent": 0,
            "TaxCode": "E",
            "IsExempt": true,
            "OperationCode": "C001",
            "AmountPlusDiscount": 10,
            "TotalAmount": 10,
            "ProductType": 1
        },
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 8,
            "Amount": 8,
            "TaxAmount": 1.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 8,
            "TotalAmount": 9.28,
            "ProductType": 1
        },
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 2,
            "Amount": 2,
            "TaxAmount": 0.16,
            "TaxPercent": 8,
            "TaxCode": "R",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 2,
            "TotalAmount": 2.16,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 603,
            "fiscalRegistry": "J297182748",
            "name": "Arvel",
            "emissionDateAndTime": "2025-04-14T17:41:30.285Z",
            "address": "52167 Gutmann Meadows",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "Property",
                    "whatIsEval": "Phone",
                    "errorMessage": "'Phone' no debería estar vacío."
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "DocumentCantBeBuild",
                    "errorMessage": "No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos"
                }
            ],
            "message": "Property Phone 'Phone' no debería estar vacío.\nBusinessRule DocumentCantBeBuild No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos\n",
            "code": "000",
            "extra": "",
            "batch": "0d3a46c3-baef-47e7-b8d7-61d7e8d9ff51"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```
  - **BusinessRule 400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 1,
            "fiscalRegistry": "J297182748",
            "name": "Nathan",
            "emissionDateAndTime": "2025-04-14T17:40:52.834Z",
            "address": "2313 Sim Pass",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "NumberMustBeUnique",
                    "errorMessage": "Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e"
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "EnsureNumberCorrelativeByDocumentType",
                    "errorMessage": "El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial"
                }
            ],
            "message": "BusinessRule NumberMustBeUnique Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e\nBusinessRule EnsureNumberCorrelativeByDocumentType El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial\n",
            "code": "000",
            "extra": "",
            "batch": "dbb6d5a5-6262-40cd-966f-9ca73f80519f"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Factura con Propina
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "FA", 
    "Number": 617, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",

    "Currency": "USD",
    "ExemptAmount": 10, 
    "TaxBase": 8, 
    "TaxBaseReduced": 2,
    "Subtotal": 20,
    "Discount": 0, 
    "PreviousBalance": 0,
    "SubtotalPlusDiscount": 20, 
    "TaxPercent": 16, 
    "TaxPercentReduced": 8,
    "TaxPercentSumptuary": 31,
    "TaxAmount": 1.28, 
    "TaxAmountReduced": 0.16,
    "TaxAmountSumptuary": 0,
    "Taxes": 1.44,
    "Total": 21.54, 
    "IGTFBaseAmount": 21.44, 
    "IGTFAmount": 0.6432,
    "IGTFPercentage": 3, 
    "Tip": 2.00, //Propina recibida
    "GrandTotal": 24.0832, //Suma de Total, IGTFAmount y Tip
    "AmountLetters": "", 
    
    "ConversionCurrency":"VES",
    "ExemptAmountVES": 1000,
    "TaxBaseVES": 800,
    "TaxBaseReducedVES": 200,
    "SubtotalVES": 2000,
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "SubtotalPlusDiscountVES": 2000,
    "TaxAmountVES": 128,
    "TaxAmountReducedVES": 16,
    "TaxAmountSumptuaryVES": 0,
    "TotalVES": 2144,
    "IGTFBaseAmountVES": 2144,
    "IGTFAmountVES": 64.32,
    "TipVES": 200.00, //Conversion de la Propina 
    "GrandTotalVES": 2408.32, // Sumatoria de TotalVES, IGTFAmountVES y TipVES
    "AmountLettersVES": "",

    "ExchangeRate": 100,

    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { }, 

    "Details": [
        {
            "Description": "Sleek Soft Tuna",
            "Quantity": 1,
            "UnitPrice": 10,
            "Amount": 10,
            "TaxAmount": 0,
            "TaxPercent": 0,
            "TaxCode": "E",
            "IsExempt": true,
            "OperationCode": "C001",
            "AmountPlusDiscount": 10,
            "TotalAmount": 10,
            "ProductType": 1
        },
        {
            "Description": "Rustic Fresh Shirt",
            "Quantity": 1,
            "UnitPrice": 8,
            "Amount": 8,
            "TaxAmount": 1.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 8,
            "TotalAmount": 9.28,
            "ProductType": 1
        },
        {
            "Description": "Practical Plastic Tuna",
            "Quantity": 1,
            "UnitPrice": 2,
            "Amount": 2,
            "TaxAmount": 0.16,
            "TaxPercent": 8,
            "TaxCode": "R",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 2,
            "TotalAmount": 2.16,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 603,
            "fiscalRegistry": "J297182748",
            "name": "Arvel",
            "emissionDateAndTime": "2025-04-14T17:41:30.285Z",
            "address": "52167 Gutmann Meadows",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "Property",
                    "whatIsEval": "Phone",
                    "errorMessage": "'Phone' no debería estar vacío."
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "DocumentCantBeBuild",
                    "errorMessage": "No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos"
                }
            ],
            "message": "Property Phone 'Phone' no debería estar vacío.\nBusinessRule DocumentCantBeBuild No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos\n",
            "code": "000",
            "extra": "",
            "batch": "0d3a46c3-baef-47e7-b8d7-61d7e8d9ff51"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```
  - **BusinessRule 400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 1,
            "fiscalRegistry": "J297182748",
            "name": "Nathan",
            "emissionDateAndTime": "2025-04-14T17:40:52.834Z",
            "address": "2313 Sim Pass",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "NumberMustBeUnique",
                    "errorMessage": "Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e"
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "EnsureNumberCorrelativeByDocumentType",
                    "errorMessage": "El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial"
                }
            ],
            "message": "BusinessRule NumberMustBeUnique Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e\nBusinessRule EnsureNumberCorrelativeByDocumentType El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial\n",
            "code": "000",
            "extra": "",
            "batch": "dbb6d5a5-6262-40cd-966f-9ca73f80519f"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Factura Base No Gravable o Base Imponible 0,00%
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{

    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "FA", 
    "Number": 617, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
   "Currency": "VES",
   "PreviousBalance": 0,

   "ExemptAmount": 0,
   "TaxBaseZero":  15000,
   "TaxBase": 0,
   "TaxAmount": 0,
   "Total": 15000,
   "IGTFBaseAmount": 0,
   "IGTFAmount": 0,
   "IGTFPercentage": 3,
   "Discount": 0,
   "GrandTotal": 15000,


   "ExchangeRate": 1,
   "ConversionCurrency": "VES",

   "ExemptAmountVES": 0,
   "TaxBaseZeroVES":  15000,
   "TaxBaseVES": 0.0,
   "TaxAmountVES": 0.0,
   "TotalVES": 15000,
   "IGTFBaseAmountVES": 0,
   "IGTFAmountVES": 0,
   "DiscountVES": 0,
   "GrandTotalVES": 15000,


   "TaxPercent": 16,
   "TaxPercentReduced": 8,
   "TaxPercentSumptuary": 31,


   "Details": [
     {
       "Description": "PRODUCTO NO GRAVABLE",
       "Quantity": 1,
       "UnitPrice": 15000,
       "Amount": 15000,
       "TaxAmount": 0,
       "TaxPercent": 0,
       "IsExempt": false,
       "OperationCode": "004",
       "TotalAmount": 15000,
       "Discount": 0,
       "UnitPriceDiscount": 0,
       "AmountPlusDiscount": 15000,
       "ProductType": 1,
       "TaxCode": "E"
     }
   ]
 }
```
- **Responses:**
  - **200 - Asignacion asincrona** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **200 - Asignacion en linea** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "94f6d15d-4fca-4f1e-b01a-5b2ce40144d5",
        "serie": "",
        "number": 1,
        "controlNumber": 1,
        "controlNumberFormatted": "00-00000001",
        "currentStatus": 4,
        "serieName": "0"
    },
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 603,
            "fiscalRegistry": "J297182748",
            "name": "Arvel",
            "emissionDateAndTime": "2025-04-14T17:41:30.285Z",
            "address": "52167 Gutmann Meadows",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "Property",
                    "whatIsEval": "Phone",
                    "errorMessage": "'Phone' no debería estar vacío."
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "DocumentCantBeBuild",
                    "errorMessage": "No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos"
                }
            ],
            "message": "Property Phone 'Phone' no debería estar vacío.\nBusinessRule DocumentCantBeBuild No se logro construir el documento para el analisis de las reglas de negocio, verifique la estructura de los datos\n",
            "code": "000",
            "extra": "",
            "batch": "0d3a46c3-baef-47e7-b8d7-61d7e8d9ff51"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```
  - **BusinessRule 400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 1,
            "fiscalRegistry": "J297182748",
            "name": "Nathan",
            "emissionDateAndTime": "2025-04-14T17:40:52.834Z",
            "address": "2313 Sim Pass",
            "currency": "USD",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "NumberMustBeUnique",
                    "errorMessage": "Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e"
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "EnsureNumberCorrelativeByDocumentType",
                    "errorMessage": "El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial"
                }
            ],
            "message": "BusinessRule NumberMustBeUnique Analizando  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 ya esta registrado con  Tipo:  Serie:  Nro: 1 Rif: J297182748 StrongId: 1f970f1b-50b1-4cae-9d59-feaf34316d3e\nBusinessRule EnsureNumberCorrelativeByDocumentType El documento  Tipo: FA Serie: 0 Nro: 1 Rif: J297182748 StrongId: bc693759-8418-4526-9f05-46b35f9962f2 que intenta agregar no tiene el numero correcto, deberia ser 603 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 602 Rif: J297182748 Cliente: Caleb Direccion: 7128 Hoppe Throughway StrongId: 94f6d15d-4fca-4f1e-b01a-5b2ce40144d5, verifique por favor que este generando los numeros de documento de manera secuencial\n",
            "code": "000",
            "extra": "",
            "batch": "dbb6d5a5-6262-40cd-966f-9ca73f80519f"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Nota de Credito
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "NC", 
    "Number": 162, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748",
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
    "Currency": "VES",
    "PreviousBalance": 0, 
    "Discount": 0, 
    "ExemptAmount": 0, 
    "TaxBase": 301.72, 
    "TaxBaseReduced": 0,
    "TaxBaseSumptuary": 0,
    "TaxAmount": 48.28, 
    "TaxPercent": 16, 
    "TaxPercentReduced": 8,  
    "TaxPercentSumptuary": 31,
    "Total": 350.00, 
    "IGTFBaseAmount": 350.00, 
    "IGTFAmount": 10.50,
    "IGTFPercentage": 3, 
    "GrandTotal": 360.50,
    "AmountLetters": "UN MIL SEISCIENTOS DIEZ CON 01/100", 
    
    "ConversionCurrency":"USD",
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "ExemptAmountVES": 0,
    "TaxBaseVES": 26.81,
    "TaxAmountVES": 4.29,
    "TotalVES": 32.03,
    "IGTFBaseAmountVES": 32.03,
    "IGTFAmountVES": 0.96,
    "GrandTotalVES": 32.99,
    "AmountLettersVES": "UN MIL SEISCIENTOS DIEZ CON 01/100",
    "ExchangeRate": 11.2548,
   
    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { },        
    "ShippingAddress":"{{$randomStreetAddress}}",

    //Propiedad muy importante para la creación de Notas de crédito, enviar el Nró. de Documento de la Factura a afectar
    "AffectedDocumentNumber":603,

    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 301.72,
            "Amount": 301.72,
            "TaxAmount": 48.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 301.72,
            "TotalAmount":350.00,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "bc0dd3b8-8870-4cd9-8636-0f5625f162ce",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Nota de Debito
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "ND", 
    "Number": {{$timestamp}}, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
    "Currency": "VES",
    "PreviousBalance": 0, 
    "Discount": 0, 
    "ExemptAmount": 100, 
    "TaxBase": 100, 
    "TaxAmount": 16, 
    "TaxPercent": 16, 
    "Total": 216, 
    "IGTFBaseAmount": 216, 
    "IGTFAmount": 6.48,
    "IGTFPercentage": 3, 
    "GrandTotal": 222.48,
    "AmountLetters": "UN MIL SEISCIENTOS DIEZ CON 01/100", 
    
    "ConversionCurrency":"USD",
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "ExemptAmountVES": 1125.48,
    "TaxBaseVES": 1125.48,
    "TaxAmountVES": 180.07,
    "TotalVES": 2431.03,
    "IGTFBaseAmountVES": 2431.03,
    "IGTFAmountVES": 72.9309,
    "GrandTotalVES": 2503.9609,
    "AmountLettersVES": "UN MIL SEISCIENTOS DIEZ CON 01/100",
    "ExchangeRate": 11.2548,
   
    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { },        
    "ShippingAddress":"{{$randomStreetAddress}}",
   
   //Propiedad muy importante para la creación de Notas de crédito, enviar el Nró. de Documento de la Factura a afectar
    "AffectedDocumentNumber":1,

    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 301.72,
            "Amount": 301.72,
            "TaxAmount": 48.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 301.72,
            "TotalAmount":350,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "7d5eeccd-7591-4cc1-9ad7-51d5c2fb0429",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Nota de Crédito/Débito afectando Factura previo a Imprenta Digital
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "NC", 
    "Number": 162, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748",
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
    "Currency": "VES",
    "PreviousBalance": 0, 
    "Discount": 0, 
    "ExemptAmount": 0, 
    "TaxBase": 301.72, 
    "TaxBaseReduced": 0,
    "TaxBaseSumptuary": 0,
    "TaxAmount": 48.28, 
    "TaxPercent": 16, 
    "TaxPercentReduced": 8,  
    "TaxPercentSumptuary": 31,
    "Total": 350.00, 
    "IGTFBaseAmount": 350.00, 
    "IGTFAmount": 10.50,
    "IGTFPercentage": 3, 
    "GrandTotal": 360.50,
    "AmountLetters": "UN MIL SEISCIENTOS DIEZ CON 01/100", 
    
    "ConversionCurrency":"USD",
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "ExemptAmountVES": 0,
    "TaxBaseVES": 26.81,
    "TaxAmountVES": 4.29,
    "TotalVES": 32.03,
    "IGTFBaseAmountVES": 32.03,
    "IGTFAmountVES": 0.96,
    "GrandTotalVES": 32.99,
    "AmountLettersVES": "UN MIL SEISCIENTOS DIEZ CON 01/100",
    "ExchangeRate": 11.2548,
   
    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { },        
    "ShippingAddress":"{{$randomStreetAddress}}",

    //Propiedad muy importante para la creación de Notas de crédito/Débito, enviar el Nró. de Documento de la Factura a afectar
    "AffectedDocumentNumber":603,  
    "AffectedDocumentType":"FA",
    "AffectedDocumentSerie":"0",
    "AffectedDocumentDate":"2025/07/07 20:20:33",
    "AffectedDocumentCurrency":"VES",
    "AffectedDocumentAmount":2356.52698,

    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 301.72,
            "Amount": 301.72,
            "TaxAmount": 48.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 301.72,
            "TotalAmount":350.00,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "bc0dd3b8-8870-4cd9-8636-0f5625f162ce",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Guía de Despacho
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "SucursalStrongId": "Obtener de GET /commercialOffice",
    "DocumentType": "GD", 
    "Number": {{$timestamp}}, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "PaymentType": "CONTADO",
    "TemplateName": "VensuplyGD",
    "Shipping": {
    "ShippingReason": "reparacion",
    "ProductType": "otros",
    "ProductOrigin": "ambos",
    "ProductDestiny": "especial",
    "DriverFiscalRegistryType": "J",
    "DriverFiscalRegistry": "12345678",
    "DriverVehiclePlate": "1",
    "Description": "Pruductos varios",
    "Volume" :"10.5",
    "DriverName" :"Unidigital",
    "DriverNumber" :"2578",
    "LicenceType" :"123456789",
    "DriverContact" :"Hpña1235695",
    "DriverVehicleType" :"Gris",
    "ShipperName" :"Unidigital",
    "ShipperFiscalRegistry" :"0321459697",
    "ShipperAddress": "215578411",
      },

    "Currency": "VES",
    "ExemptAmount": 0, 
    "TaxBase": 0, 
    "TaxAmount": 0, 
    "TaxPercent": 0, 
    "Total": 0, 
    
    "ConversionCurrency":"VES",
    "ExemptAmountVES": 0,
    "TaxBaseVES":0,
    "TaxAmountVES": 0,
    "TotalVES": 0,

    "GrandTotalVES": 0,
    "ExchangeRate": 1,
   
    //Especificar dirección Origen y Destino del cargamento, además de una razón

    "Extra": {
        "OriginWarehouse": {
          "Name": "Miranda",
          "Address": "Plaza Miranda"
        },
        "ReceivingWarehouse": {
          "Name": "Maracaibo",
          "Address": "Zona Industrial, Zulia"
        },
        "Reason" : "Reposición de mercancia"
    },
   
    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 0,
            "Amount": 0,
            "TaxAmount": 0,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 0,
            "TotalAmount":0,
            "ProductType": 1,
            "Extra": {
                "Material": "25487524",
                "Lote": "USADOS",
                "UnitMeasurement": "UN"
            }
        }
    ]
}
```

---

### POST Retencion de IVA
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createretention` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "DocumentType": "RI",
    "Number": 1,
    "EmissionDateAndTime": "2025-06-28T10:42:00Z",
    "Name": "CARLOS SALAZAR",
    "FiscalRegistryCode": "V",
    "FiscalRegistry": "18123456",
    "Address": "GIRARDOT (MARACAY) ARAGUA",
    "Phone": "584140750087",
    "EmailTo": "correo@gmail.com",

    "PerceiverType": "PN-RESIDENTE",
    "TaxBase": 300,
    "TaxAmount": 36,
    "TotalIGTF": 0,
    "AmountRetained": 21,

    "SystemReference": "",

    "Documents": [
        {
            "EmissionDate": "12/12/2023",
            "Number": "0000099068",
            "DocumentType": "FA",
            "Serie": "0",
            "ControlNumber": "00-0565012",
            "AffectedDocumentNumber": "",
            "Currency": "VES",
            "ExemptAmount": 20,
            "Total": 356,

            "IVA": [
                {
                    "TaxCode": "G",
                    "TaxBase": 150,
                    "TaxAmount": 24,
                    "Total": 174,
                    "TaxPercent": 75,
                    "AmountRetained": 18,
                    "Extra": {}
                },
                {
                    "TaxCode": "R",
                    "TaxBase": 150,
                    "TaxAmount": 12,
                    "Total": 162,
                    "TaxPercent": 75,
                    "AmountRetained": 9,
                    "Extra": {}
                }
            ],
            
            "ISLR": []
        }
    ]
}
```

---

### POST Retencion de ISLR
- **Category:** Documentos Fiscales > Creacion > En linea
- **Endpoint:** `POST {{core_url}}/documents/createretention` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "DocumentType": "RR",
    "Number": 3513,
    "EmissionDateAndTime": "2025-10-31T18:34:22Z",
    "Name": "LABORATORIO CLINICO ALFA C.A",
    "FiscalRegistryCode": "J",
    "FiscalRegistry": "307048670",
    "Address": "AV. CARABOBO LOCAL Nº 13-29 SECTOR LA ROMERA SAN CRISTOBAL ESTADO TACHIRA",
    "Phone": "02763446997",
    "EmailTo": "atencionalcliente@laboratorioalfa.com.ve",
    "PerceiverType": "PJ-DOMICILIADA",
    "TaxBase": 0,
    "TaxAmount": 0,
    "TotalIGTF": 0,
    "AmountRetained": 199.58,
    "SystemReference": "",
    "Documents": [
        {
            "EmissionDate": "21/10/2025",
            "Number": "0000099068",
            "DocumentType": "FA",
            "Serie": "0",
            "ControlNumber": "00-0565012",
            "AffectedDocumentNumber": "",
            "Currency": "VES",
            "ExemptAmount": 0,
            "Total": 9978.89,
            "IVA": [],
            "ISLR": [
                {
                    "ConceptCode": "055",
                    "TaxBase": 9978.89,
                    "Total": 9978.89,
                    "TaxPercent": 2.00,
                    "AmountRetained": 199.58,
                    "SubtrahendPN": 0.00,
                    "Extra": {}
                }
            ]
        }
    ]
}
```

---

### POST Abrir Ciclo
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Endpoint:** `POST {{core_url}}/batch/open` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "SerieStrongId": "{{var_company_serie_strongid}}"
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "77dd7b0a-be9d-4adb-8dde-35711f0138de",
    "information": [
        "Batch abierto con éxito 77dd7b0a-be9d-4adb-8dde-35711f0138de"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Agregar Documentos al Ciclo
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Endpoint:** `POST {{core_url}}/documents/create` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "BatchStrongId": "{{var_company_current_working_batch}}",
    "Docs": [
       {    
        "DocumentType": "FA", 
        "Number": 617, 
        "EmissionDateAndTime": "{{$isoTimestamp}}", 
        "Name": "{{$randomFirstName}}", 
        "FiscalRegistryCode": "J", 
        "FiscalRegistry": "297182748", 
        "Address": "{{$randomStreetAddress}}", 
        "Phone": 2123310585, 
        "EmailTo": "api@unidigital.global", 
        "EmailCc": "api@unidigital.global", 
        "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",

        "Currency": "USD",
        "ExemptAmount": 10, 
        "TaxBase": 8, 
        "TaxBaseReduced": 2,
        "Subtotal": 20,
        "Discount": 0, 
        "PreviousBalance": 0,
        "SubtotalPlusDiscount": 20, 
        "TaxPercent": 16, 
        "TaxPercentReduced": 8,
        "TaxPercentSumptuary": 31,
        "TaxAmount": 1.28, 
        "TaxAmountReduced": 0.16,
        "TaxAmountSumptuary": 0,
        "Taxes": 1.44,
        "Total": 21.54, 
        "IGTFBaseAmount": 21.44, 
        "IGTFAmount": 0.6432,
        "IGTFPercentage": 3, 
        "GrandTotal": 22.0832,
        "AmountLetters": "", 
        
        "ConversionCurrency":"VES",
        "ExemptAmountVES": 1000,
        "TaxBaseVES": 800,
        "TaxBaseReducedVES": 200,
        "TaxPercentSumptuaryVES": 0,
        "SubtotalVES": 2000,
        "PreviousBalanceVES": 0, 
        "DiscountVES": 0,
        "SubtotalPlusDiscountVES": 2000,
        "TaxAmountVES": 128,
        "TaxAmountReducedVES": 16,
        "TaxAmountSumptuaryVES": 0,
        "TotalVES": 2144,
        "IGTFBaseAmountVES": 2144,
        "IGTFAmountVES": 64.32,
        "GrandTotalVES": 2208.32,
        "AmountLettersVES": "",

        "ExchangeRate": 100,

        "SystemReference": "",            
        "Note1": "",
        "Note2": "",
        "Note3": "",
        "Extra": { }, 
        "Details": [
            {
                "Description": "{{$randomProductName}}",
                "Quantity": 1,
                "UnitPrice": 10,
                "Amount": 10,
                "TaxAmount": 0,
                "TaxPercent": 0,
                "TaxCode": "E",
                "IsExempt": true,
                "OperationCode": "C001",
                "AmountPlusDiscount": 10,
                "TotalAmount": 10,
                "ProductType": 1
            },
            {
                "Description": "{{$randomProductName}}",
                "Quantity": 1,
                "UnitPrice": 8,
                "Amount": 8,
                "TaxAmount": 1.28,
                "TaxPercent": 16,
                "TaxCode": "G",
                "IsExempt": false,
                "OperationCode": "C001",
                "AmountPlusDiscount": 8,
                "TotalAmount": 9.28,
                "ProductType": 1
            },
            {
                "Description": "{{$randomProductName}}",
                "Quantity": 1,
                "UnitPrice": 2,
                "Amount": 2,
                "TaxAmount": 0.16,
                "TaxPercent": 8,
                "TaxCode": "R",
                "IsExempt": false,
                "OperationCode": "C001",
                "AmountPlusDiscount": 2,
                "TotalAmount": 2.16,
                "ProductType": 1
            }
        ]
      }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "strongId": "78f44036-e821-4375-8e4d-d9d7ba97f07a",
            "serie": "0",
            "serieStrongId": "a1a81b57-d2a3-4025-bf49-cf714354d468",
            "documenType": "Factura",
            "number": 606,
            "systemReference": ""
        }
    ],
    "information": [
        "Documentos creados satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **400** (Status: 400 Bad Request)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "internalPosition": 1,
            "documentType": "FA",
            "number": 606,
            "fiscalRegistry": "J297182748",
            "name": "Hal",
            "emissionDateAndTime": "2025-04-14T17:59:58.803Z",
            "address": "003 Rohan Hill",
            "currency": "VES",
            "systemReference": "",
            "errors": [
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "NumberMustBeUnique",
                    "errorMessage": "Analizando  Tipo: FA Serie: 0 Nro: 606 Rif: J297182748 StrongId: 473daa86-caf6-4a58-93cd-a08171f6c1fe ya esta registrado con  Tipo:  Serie:  Nro: 606 Rif: J297182748 StrongId: 78f44036-e821-4375-8e4d-d9d7ba97f07a"
                },
                {
                    "errorType": "BusinessRule",
                    "whatIsEval": "EnsureNumberCorrelativeByDocumentType",
                    "errorMessage": "El documento  Tipo: FA Serie: 0 Nro: 606 Rif: J297182748 StrongId: 473daa86-caf6-4a58-93cd-a08171f6c1fe que intenta agregar no tiene el numero correcto, deberia ser 607 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 606 Rif: J297182748 Cliente: Jayden Direccion: 45196 Providenci Freeway StrongId: 78f44036-e821-4375-8e4d-d9d7ba97f07a, verifique por favor que este generando los numeros de documento de manera secuencial"
                }
            ],
            "message": "BusinessRule NumberMustBeUnique Analizando  Tipo: FA Serie: 0 Nro: 606 Rif: J297182748 StrongId: 473daa86-caf6-4a58-93cd-a08171f6c1fe ya esta registrado con  Tipo:  Serie:  Nro: 606 Rif: J297182748 StrongId: 78f44036-e821-4375-8e4d-d9d7ba97f07a\nBusinessRule EnsureNumberCorrelativeByDocumentType El documento  Tipo: FA Serie: 0 Nro: 606 Rif: J297182748 StrongId: 473daa86-caf6-4a58-93cd-a08171f6c1fe que intenta agregar no tiene el numero correcto, deberia ser 607 ya que el documento inmediatamente anterior tiene los siguientes datos  Documento: 606 Rif: J297182748 Cliente: Jayden Direccion: 45196 Providenci Freeway StrongId: 78f44036-e821-4375-8e4d-d9d7ba97f07a, verifique por favor que este generando los numeros de documento de manera secuencial\n",
            "code": "000",
            "extra": "",
            "batch": "77dd7b0a-be9d-4adb-8dde-35711f0138de"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Cerrar Ciclo
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Endpoint:** `POST {{core_url}}/batch/close` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Id": "{{var_company_current_working_batch}}"
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "77dd7b0a-be9d-4adb-8dde-35711f0138de",
    "information": [
        "Batch cerrado con éxito"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Aprobar Ciclo
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Endpoint:** `POST {{core_url}}/batch/approve` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Id": "{{var_company_current_working_batch}}"
}
```

---

### POST Cancelar Ciclo
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Endpoint:** `POST {{core_url}}/batch/cancel` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Id": "{{var_company_current_working_batch}}",
    "Errors":""
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "77dd7b0a-be9d-4adb-8dde-35711f0138de",
    "information": [
        "Batch cancelado con éxito"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### GET Primer documento del Ciclo
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Endpoint:** `GET {{core_url}}/batch/{{var_company_current_working_batch}}/documents/first` 
- **Body Mode:** `raw` 

---

### GET Ultimo documento del Ciclo
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Endpoint:** `GET {{core_url}}/batch/{{var_company_current_working_batch}}/documents/last` 
- **Body Mode:** `raw` 

---

### GET Obtener Ciclo
- **Category:** Documentos Fiscales > Creacion > Por lotes
- **Endpoint:** `GET {{core_url}}/batch/{{var_company_current_working_batch}}` 
- **Body Mode:** `raw` 

---

### POST Nota de Crédito afectando Factura dentro de Imprenta
- **Category:** Documentos Fiscales > Reglas de negocio > Documento afectado debe existir
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "a1a81b57-d2a3-4025-bf49-cf714354d468", 
    "DocumentType": "NC", 
    "Number": 162, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748",
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
    "Currency": "VES",
    "PreviousBalance": 0, 
    "Discount": 0, 
    "ExemptAmount": 0, 
    "TaxBase": 301.72, 
    "TaxBaseReduced": 0,
    "TaxBaseSumptuary": 0,
    "TaxAmount": 48.28, 
    "TaxPercent": 16, 
    "TaxPercentReduced": 8,  
    "TaxPercentSumptuary": 31,
    "Total": 350.00, 
    "IGTFBaseAmount": 350.00, 
    "IGTFAmount": 10.50,
    "IGTFPercentage": 3, 
    "GrandTotal": 360.50,
    "AmountLetters": "UN MIL SEISCIENTOS DIEZ CON 01/100", 
    
    "ConversionCurrency":"USD",
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "ExemptAmountVES": 0,
    "TaxBaseVES": 26.81,
    "TaxAmountVES": 4.29,
    "TotalVES": 32.03,
    "IGTFBaseAmountVES": 32.03,
    "IGTFAmountVES": 0.96,
    "GrandTotalVES": 32.99,
    "AmountLettersVES": "UN MIL SEISCIENTOS DIEZ CON 01/100",
    "ExchangeRate": 11.2548,
   
    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { },        
    "ShippingAddress":"{{$randomStreetAddress}}",

    //Propiedad muy importante para la creación de Notas de crédito/Débito, enviar el Nró. de Documento de la Factura a afectar
    "AffectedDocumentNumber":603,  

    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 301.72,
            "Amount": 301.72,
            "TaxAmount": 48.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 301.72,
            "TotalAmount":350.00,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "bc0dd3b8-8870-4cd9-8636-0f5625f162ce",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Nota de Crédito afectando Factura previo a Imprenta
- **Category:** Documentos Fiscales > Reglas de negocio > Documento afectado debe existir
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "a1a81b57-d2a3-4025-bf49-cf714354d468", 
    "DocumentType": "NC", 
    "Number": 162, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748",
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
    "Currency": "VES",
    "PreviousBalance": 0, 
    "Discount": 0, 
    "ExemptAmount": 0, 
    "TaxBase": 301.72, 
    "TaxBaseReduced": 0,
    "TaxBaseSumptuary": 0,
    "TaxAmount": 48.28, 
    "TaxPercent": 16, 
    "TaxPercentReduced": 8,  
    "TaxPercentSumptuary": 31,
    "Total": 350.00, 
    "IGTFBaseAmount": 350.00, 
    "IGTFAmount": 10.50,
    "IGTFPercentage": 3, 
    "GrandTotal": 360.50,
    "AmountLetters": "UN MIL SEISCIENTOS DIEZ CON 01/100", 
    
    "ConversionCurrency":"USD",
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "ExemptAmountVES": 0,
    "TaxBaseVES": 26.81,
    "TaxAmountVES": 4.29,
    "TotalVES": 32.03,
    "IGTFBaseAmountVES": 32.03,
    "IGTFAmountVES": 0.96,
    "GrandTotalVES": 32.99,
    "AmountLettersVES": "UN MIL SEISCIENTOS DIEZ CON 01/100",
    "ExchangeRate": 11.2548,
   
    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { },        
    "ShippingAddress":"{{$randomStreetAddress}}",

    //Propiedad muy importante para la creación de Notas de crédito/Débito, enviar el Nró. de Documento de la Factura a afectar
    "AffectedDocumentNumber":603,  
    "AffectedDocumentType":"FA",
    "AffectedDocumentSerie":"0",
    "AffectedDocumentDate":"2025/07/07 20:20:33",
    "AffectedDocumentCurrency":"VES",
    "AffectedDocumentAmount":2356.52698,


    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 301.72,
            "Amount": 301.72,
            "TaxAmount": 48.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 301.72,
            "TotalAmount":350.00,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "bc0dd3b8-8870-4cd9-8636-0f5625f162ce",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Descargar archivo de numeros de control
- **Category:** Números de control
- **Endpoint:** `POST {{core_url}}/batch/controlNumbersfile?batch={{var_company_current_working_batch}}` 
- **Query Parameters:**
  - `batch`: {{var_company_current_working_batch}}

---

### GET Obtener números de control por ciclo
- **Category:** Números de control
- **Endpoint:** `GET {{core_url}}/batch/0F0947E3-3BDF-4030-B3F5-0A19E13A5958/documents?Number=2&Size=10` 
- **Query Parameters:**
  - `Number`: 2 (Numero de página)
  - `Size`: 10 (Resultados por página)
- **Body Mode:** `raw` 
- **Responses:**
  - **Obtener documentos de un ciclo** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "batchStrongId": "fdd85f08-ee09-4119-8a6b-4c57155515c6",
        "created": "2024-10-11T15:43:24.857",
        "createdBy": "api@unidigital.global",
        "currentStatus": 4,
        "opened": "2024-10-11T15:43:24.8599449",
        "closed": "2024-10-11T15:43:24.9288977",
        "approved": "2024-10-11T15:43:24.9315707",
        "assigned": "2024-10-14T10:28:03.7876658",
        "documents": {
            "number": 1,
            "totalPages": 1,
            "pageSize": 10,
            "totalCount": 1,
            "filters": [],
            "orders": [],
            "result": [
                {
                    "strongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e",
                    "documentType": "FA",
                    "number": 1,
                    "control": 1,
                    "fiscalRegistry": "J297182748",
                    "name": "Jany",
                    "currency": "VES",
                    "exemptAmount": 100,
                    "taxBase": 100,
                    "taxBaseReduced": 2,
                    "taxAmount": 16,
                    "total": 216,
                    "igtfBaseAmount": 0,
                    "igtfAmount": 0,
                    "grandTotal": 0
                }
            ]
        }
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```
  - **Obtener documentos por ciclo paginación** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "batchStrongId": "0f0947e3-3bdf-4030-b3f5-0a19e13a5958",
        "created": "2025-01-17T12:18:17.03",
        "createdBy": "api@unidigital.global",
        "currentStatus": 4,
        "opened": "2025-01-17T12:18:17.0338021",
        "closed": "2025-01-17T12:23:11.5598532",
        "approved": "2025-01-17T12:23:21.740888",
        "assigned": "2025-01-17T12:24:04.0451794",
        "documents": {
            "number": 2,
            "totalPages": 2,
            "pageSize": 10,
            "totalCount": 12,
            "filters": [],
            "orders": [],
            "result": [
                {
                    "strongId": "d0e6a9ad-af4a-4dd7-b29d-89d62cff4bd7",
                    "documentType": "FA",
                    "number": 62,
                    "control": 63,
                    "fiscalRegistry": "J297182748",
                    "name": "Lennie",
                    "currency": "USD",
                    "exemptAmount": 100,
                    "taxBase": 100,
                    "taxBaseReduced": 0,
                    "taxAmount": 16,
                    "total": 216,
                    "igtfBaseAmount": 0,
                    "igtfAmount": 0,
                    "grandTotal": 0
                },
                {
                    "strongId": "d62831d8-282f-4c45-8f97-a601764e20fa",
                    "documentType": "FA",
                    "number": 63,
                    "control": 64,
                    "fiscalRegistry": "J297182748",
                    "name": "Name",
                    "currency": "USD",
                    "exemptAmount": 100,
                    "taxBase": 100,
                    "taxBaseReduced": 0,
                    "taxAmount": 16,
                    "total": 216,
                    "igtfBaseAmount": 0,
                    "igtfAmount": 0,
                    "grandTotal": 0
                }
            ]
        }
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Obtener numeros de control por fecha
- **Category:** Números de control
- **Endpoint:** `GET {{core_url}}/documents/controlnumbers?fromDate=2024-01-01 00:00:00&toDate=2024-10-10 23:59:59` 
- **Query Parameters:**
  - `fromDate`: 2024-01-01 00:00:00
  - `toDate`: 2024-10-10 23:59:59
- **Body Mode:** `raw` 
- **Responses:**
  - **Obtener numeros de control por fecha** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "strongId": "4a828b73-582a-4a7f-87b1-84108a243dcd",
            "documentType": "FA",
            "number": 1,
            "controlNumber": 5001,
            "isAnulled": false,
            "creationDate": "2024-10-14T10:28:03.893"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### POST documents/view (return url)
- **Category:** Ver Documentos
- **Endpoint:** `POST {{core_url}}/documents/view/?documentStrongId=a1b9deb6-11a9-4e4f-8d33-a349db640d8c` 
- **Query Parameters:**
  - `documentStrongId`: a1b9deb6-11a9-4e4f-8d33-a349db640d8c
- **Body Mode:** `raw` 

---

### POST documents/view (return stream)
- **Category:** Ver Documentos
- **Endpoint:** `POST {{core_url}}/documents/view/79AF8347-A61D-4DBD-A777-B3FA08C8CBF8` 
- **Body Mode:** `raw` 

---

### POST documents/viewjson
- **Category:** Ver Documentos
- **Endpoint:** `POST {{core_url}}/documents/viewjson/61802b84-a3cf-477a-87dd-d3c25191d45b` 
- **Body Mode:** `raw` 

---

### POST documents/short
- **Category:** Ver Documentos
- **Endpoint:** `POST {{core_url}}/documents/short/61802b84-a3cf-477a-87dd-d3c25191d45b` 
- **Body Mode:** `raw` 

---

### POST Documentos
- **Category:** Búsquedas
- **Endpoint:** `POST /documents/search` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "number": 1, // Pagina

    "from": "2025-11-01 00:00:00", // ISO8601 - Fecha Desde
    "to": "2025-11-30 00:00:00", // ISO8601 - Fecha Hasta
    "dateType": 1, // 1-Transmision, 2-Emision 3-Asignacion

    // Campos opcionales
    "strongId": null, // GUID - StrongId del documento
    "documentNumber": null, // INT - Numero de documento
    "serie": null, // STRING - Nomre de la serie, ejemplo: "A"
    "fiscalRegistry": null, // STRING - Registro fiscal del cliente
    "systemReference": null, // STRING
    "controlNumber": null, // INT
    "batchStrongId": null, // GUID - StrongId del ciclo
    "documentTypes": null, // STRING[] - null = Cualquiera. Puede aceptar estos valores. ["FA", "NC", "ND", "GD", "RI", "RR"],
    // "documentTypes": ["NC", "ND"] // Buscar solo notas de credito y notas de debito
    "isThird": -1, // INT, -1 = Cualquiera, 0 = No terceros, 1 = Solo de terceros,
    "annulled": -1, // INT, -1 = Cualquiera, 0 = No anulados, 1 = Solo anulados

    // Tipo de participacion de la compania
    // Emitidos: Documentos que la compania emite
    // Recibidos: Documentos emitidos a la compania
    // Terceros: Documentos donde la compania aparece como un tercero
    "participantTypes": [2] // 0 = Emitidos, 1 = Recibidos, 2 = Tercero
}
```

---

### GET Por StrongId
- **Category:** Búsquedas
- **Endpoint:** `GET {{core_url}}/documents?strongId=de3e77dd-208b-4e04-a030-00932b27be07` 
- **Query Parameters:**
  - `strongId`: de3e77dd-208b-4e04-a030-00932b27be07
- **Responses:**
  - **Por StrongId 200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "4a828b73-582a-4a7f-87b1-84108a243dcd",
        "codeName": "FA",
        "serieStrongId": "bff47ea8-ec26-4e31-82dd-4c162eb04201",
        "serie": "A",
        "number": 1,
        "fiscalRegistry": "J-30182976-0",
        "name": "ASOCIACION VENEZOLANA DE INTERPRETES Y PRODUCTORES DE FONOGRAMAS AVINPRO",
        "currency": "VES",
        "exemptAmount": 0,
        "taxBase": 0,
        "taxBaseReduced": 0,
        "taxAmount": 0,
        "total": 0,
        "igtfBaseAmount": 0,
        "igtfAmount": 0,
        "grandTotal": 0,
        "controlNumber": 5001,
        "batchStrongId": "2a6be516-a72e-43df-9a85-b0114c463843",
        "status": "Assigned"
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Ultimo documento creado
- **Category:** Búsquedas
- **Endpoint:** `GET {{core_url}}/documents/last` 
- **Responses:**
  - **Ultimo documento creado** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "3494066b-a110-478a-afaf-2c0feb8864fb",
        "codeName": "FA",
        "serie": "0",
        "number": 3,
        "fiscalRegistry": "J297182748",
        "name": "Sandrine",
        "currency": "VES",
        "exemptAmount": 100,
        "taxBase": 100,
        "taxBaseReduced": 2,
        "taxAmount": 16,
        "total": 216,
        "igtfBaseAmount": 216,
        "igtfAmount": 6.48,
        "grandTotal": 222.48,
        "controlNumber": 3
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Por Numero de Control
- **Category:** Búsquedas
- **Endpoint:** `GET {{core_url}}/documents/controlnumber/3` 
- **Responses:**
  - **Por Numero de Control** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "3494066b-a110-478a-afaf-2c0feb8864fb",
        "control": 3,
        "number": 3,
        "emissionDate": "2024-10-15T15:22:38.955",
        "documentType": "FA",
        "name": "Sandrine",
        "total": 216,
        "currency": "VES",
        "annulled": false
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### POST Rif de Cliente Final
- **Category:** Búsquedas
- **Endpoint:** `POST {{core_url}}/documents/searchbyrif` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "FiscalRegistry":"J297182748"
}
```

---

### POST Serie y Nro Documento
- **Category:** Búsquedas
- **Endpoint:** `POST {{core_url}}/documents/searchbynumberandserie` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Number":1,
    "Serie":"0",
    "DocumentType":"FA"
}
```
- **Responses:**
  - **Buscar documento por Serie y Nro Documento** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "strongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e",
            "control": 1,
            "number": 1,
            "emissionDate": "2024-10-11T19:43:31.594",
            "documentType": "FA",
            "name": "Jany",
            "total": 216,
            "currency": "VES",
            "annulled": true
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### POST Nro de Documento
- **Category:** Búsquedas
- **Endpoint:** `POST {{core_url}}/documents/searchbynumber` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Number":23,
    "DocumentTypeStrongId":"C8D3E058-FE5A-4D38-853E-834EE49BA9FB"
}
```

---

### POST Nro de Control
- **Category:** Búsquedas
- **Endpoint:** `POST {{core_url}}/documents/searchbycontrolnumber` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Number":1
}
```
- **Responses:**
  - **Buscar documento por Nro de Control** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "strongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e",
            "control": 1,
            "number": 1,
            "emissionDate": "2024-10-11T19:43:31.594",
            "documentType": "FA",
            "name": "Jany",
            "total": 216,
            "currency": "VES",
            "annulled": true
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### POST SystemReference
- **Category:** Búsquedas
- **Endpoint:** `POST {{core_url}}/documents/searchbysystemreference` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "SystemReference":"VE05264"
}
```

---

### POST Código de Operación
- **Category:** Búsquedas
- **Endpoint:** `POST {{core_url}}/documents/searchbyoperationcode?Code=112702908&FiscalRegistry=V090986992` 
- **Query Parameters:**
  - `Code`: 112702908
  - `FiscalRegistry`: V090986992
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Number":23,
    "DocumentTypeStrongId":"C8D3E058-FE5A-4D38-853E-834EE49BA9FB"
}
```

---

### POST Documentos soportados
- **Category:** Operaciones Básicas
- **Endpoint:** `POST {{core_url}}/documenttypes/list` 

---

### POST Series configuradas
- **Category:** Operaciones Básicas
- **Endpoint:** `POST {{core_url}}/series/list` 

---

### GET Contadores de las Series
- **Category:** Operaciones Básicas
- **Endpoint:** `GET {{core_url}}/series/counters` 

---

### GET Metodos de Pago
- **Category:** Operaciones Básicas
- **Endpoint:** `GET {{core_url}}/companies/paymentMethod` 
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "name": "Pago movil",
            "code": "p2p",
            "id": 1
        },
        {
            "name": "Efectivo",
            "code": "cash",
            "id": 2
        },
        {
            "name": "Tarjeta de Debito",
            "code": "tdd",
            "id": 3
        },
        {
            "name": "Tarjeta de Credito",
            "code": "tdc",
            "id": 4
        },
        {
            "name": "Otros",
            "code": "other",
            "id": 5
        },
        {
            "name": "Vuelto",
            "code": "change",
            "id": 6
        },
         {
            "name": "Transferencia",
            "code": "trf",
            "id": 7
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Impuestos o Alicuotas
- **Category:** Operaciones Básicas
- **Endpoint:** `GET {{core_url}}/companies/tax` 
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "name": "Alícuota General 16%",
            "percentage": 16,
            "appliesTo": "Product",
            "regulatedCode": "G",
            "created": "2025-05-12T11:36:33.54",
            "createdBy": "stefan.castillo@unidigital.global",
            "id": 1
        },
        {
            "name": "Alícuota Reducida 8%",
            "percentage": 8,
            "appliesTo": "Product",
            "regulatedCode": "R",
            "created": "2025-05-12T11:36:33.54",
            "createdBy": "stefan.castillo@unidigital.global",
            "id": 2
        },
        {
            "name": "Alícuota Adicional de Lujo 31%",
            "percentage": 31,
            "appliesTo": "Product",
            "regulatedCode": "A",
            "created": "2025-05-12T11:36:33.54",
            "createdBy": "stefan.castillo@unidigital.global",
            "id": 3
        },
        {
            "name": "Exento, Exonerado o No Gravado",
            "percentage": 0,
            "appliesTo": "Product",
            "regulatedCode": "E",
            "created": "2025-05-12T11:36:33.54",
            "createdBy": "stefan.castillo@unidigital.global",
            "id": 4
        },
        {
            "name": "IGTF",
            "percentage": 3,
            "appliesTo": "Product",
            "regulatedCode": "IGTF",
            "created": "2025-05-12T11:36:33.54",
            "createdBy": "stefan.castillo@unidigital.global",
            "id": 5
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Unidad de Medidas
- **Category:** Operaciones Básicas
- **Endpoint:** `GET {{core_url}}/companies/unitMeasure` 
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "id": 1,
            "name": "kg/m²",
            "description": "Kilogramo por metro cuadrado",
            "code": "28"
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Monedas
- **Category:** Operaciones Básicas
- **Endpoint:** `GET {{core_url}}/companies/currency` 
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "isoName": "VES",
            "description": "Bolivar",
            "strongId": "e997fe99-d6f0-4d16-b9eb-f82720a1db97",
            "bName": "La moneda",
            "id": 1
        },
        {
            "isoName": "USD",
            "description": "Dolar Americano",
            "strongId": "91e46bf4-449d-409d-82c0-3bf86968ef26",
            "bName": "La moneda",
            "id": 2
        },
        {
            "isoName": "EUR",
            "description": "Euro",
            "strongId": "1f458a75-21e5-4fb0-984d-289b0a65dca9",
            "bName": "La moneda",
            "id": 3
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Codigos de Retencion ISLR
- **Category:** Operaciones Básicas
- **Endpoint:** `GET {{core_url}}/companies/retentionCodes` 
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "isoName": "VES",
            "description": "Bolivar",
            "strongId": "e997fe99-d6f0-4d16-b9eb-f82720a1db97",
            "bName": "La moneda",
            "id": 1
        },
        {
            "isoName": "USD",
            "description": "Dolar Americano",
            "strongId": "91e46bf4-449d-409d-82c0-3bf86968ef26",
            "bName": "La moneda",
            "id": 2
        },
        {
            "isoName": "EUR",
            "description": "Euro",
            "strongId": "1f458a75-21e5-4fb0-984d-289b0a65dca9",
            "bName": "La moneda",
            "id": 3
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Sucursales
- **Category:** Operaciones Básicas
- **Endpoint:** `GET {{core_url}}/commercialOffice` 

---

### GET Estados
- **Category:** Operaciones Básicas
- **Endpoint:** `GET {{core_url}}/commercialOffice/states` 

---

### POST documents/anulled
- **Category:** Anular documentos
- **Endpoint:** `POST {{core_url}}/documents/anulled` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
 "Control": 100
}
```
- **Responses:**
  - **documents/anulled 200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e"
    },
    "information": [
        "Documento anulado satisfactorimente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **documents/anulled 404** (Status: 404 Not Found)
    - **Response Headers:** `Content-Type: application/json`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "code": "0000",
            "message": "No existe un Documento asociado al Numero de Control indicado",
            "extra": ""
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Enviar documento a un correo
- **Category:** Otras operaciones
- **Endpoint:** `POST {{core_url}}/documents/notified` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "serie": "0",
    "documenttype":"FA",
    "number":2,
    "emails": ["stefan@unidigital.global"]
}
```
- **Responses:**
  - **Enviar documento a un correo** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "value": "771e12ef-e108-4ae1-b7eb-faf977800f93"
    },
    "information": [
        "Documento encolado para notificación"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### GET Listar correos
- **Category:** Otras operaciones
- **Endpoint:** `GET {{core_url}}/documents/mails?DocumentType=-1` 
- **Query Parameters:**
  - `DocumentType`: -1 (Tipo de Documento (Obligatorio))

---

### GET Obtener documento por el número del documento
- **Category:** Otras operaciones
- **Endpoint:** `GET {{core_url}}/documents/serie/{serie:Guid}/type/{documentType}/number/{documentNumber}/anulled/{false/true}` 
- **Body Mode:** `raw` 
- **Responses:**
  - **Obtener documento por el número del documento** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "771e12ef-e108-4ae1-b7eb-faf977800f93",
        "control": 2,
        "number": 2,
        "emissionDate": "2024-10-14T14:22:27.864",
        "documentType": "FA",
        "name": "Santos",
        "total": 216,
        "currency": "VES",
        "annulled": false,
        "batchStatus": "Assigned"
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Listar lotes
- **Category:** Otras operaciones
- **Endpoint:** `GET {{core_url}}/batch` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
   "Status": 1,
   "Date": "2023-11-14"
}
```
- **Responses:**
  - **Listar lotes** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "number": 1,
        "totalPages": 1,
        "pageSize": 10,
        "totalCount": 1,
        "filters": [],
        "orders": [],
        "result": [
            {
                "id": 639429,
                "strongId": "35c03839-25ca-4606-99ac-353c6dcb5520",
                "minControlNumber": 3,
                "maxControlNumber": 3,
                "totalDocuments": 1,
                "fileName": "Api-Core",
                "serieName": "0",
                "created": "2024-10-15T11:36:12.44",
                "createdBy": "3mit@unidigital.global",
                "currentStatus": 4
            }
        ]
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### POST Listar documentos
- **Category:** Otras operaciones
- **Endpoint:** `POST {{core_url}}/documents/list?page=1&thefrom=2024-10-01 00:00:00&theTo=2024-10-30 23:59:59` 
- **Query Parameters:**
  - `page`: 1
  - `thefrom`: 2024-10-01 00:00:00
  - `theTo`: 2024-10-30 23:59:59
- **Body Mode:** `raw` 
- **Responses:**
  - **Listar documentos** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "data": [
            {
                "strongId": "3494066b-a110-478a-afaf-2c0feb8864fb",
                "id": 9517482,
                "serie": "0",
                "documenType": "FA",
                "number": 3,
                "controlNumber": 3,
                "emissionDate": "2024-10-15T15:22:38.955",
                "name": "Sandrine",
                "fiscalRegistry": "J297182748",
                "address": "033 D'''angelo Gardens",
                "phone": "2123310585",
                "emailTo": "api@unidigital.global",
                "emailCc": "api@unidigital.global",
                "paymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
                "currency": "VES",
                "previousBalance": 0,
                "discount": 0,
                "exemptAmount": 100,
                "taxBase": 100,
                "taxPercent": 16,
                "taxAmount": 16,
                "total": 216,
                "igtfBaseAmount": 216,
                "igtfPercentage": 3,
                "igtfAmount": 6.48,
                "grandTotal": 222.48,
                "amountLetters": "UN MIL SEISCIENTOS DIEZ CON 01/100",
                "conversionCurrency": "USD",
                "exchangeRate": 11.2548,
                "previousBalanceVES": 0,
                "discountVES": 0,
                "exemptAmountVES": 1125.48,
                "taxBaseVES": 1125.48,
                "taxPercentVES": 16,
                "taxAmountVES": 180.07,
                "totalVES": 2431.03,
                "igtfBaseAmountVES": 2431.03,
                "igtfAmountVES": 72.93,
                "grandTotalVES": 2503.96,
                "amountLettersVES": "UN MIL SEISCIENTOS DIEZ CON 01/100",
                "systemReference": "",
                "note1": "",
                "note2": "",
                "note3": "",
                "customerIdentificationType": {
                    "id": 1,
                    "description": "RIFCEDULA",
                    "label": "RIF / C.I."
                },
                "affectedDocumentNumber": 0,
                "details": [
                    {
                        "operationCode": "C001",
                        "description": "Small Fresh Car",
                        "quantity": 1,
                        "unitPrice": 301.72,
                        "amount": 301.72,
                        "taxAmount": 48.28,
                        "taxPercent": 16,
                        "isExempt": false
                    }
                ]
            },
            {
                "strongId": "771e12ef-e108-4ae1-b7eb-faf977800f93",
                "id": 9516743,
                "serie": "0",
                "documenType": "FA",
                "number": 2,
                "controlNumber": 2,
                "emissionDate": "2024-10-14T14:22:27.864",
                "name": "Santos",
                "fiscalRegistry": "J297182748",
                "address": "261 Renner Valley",
                "phone": "2123310585",
                "emailTo": "api@unidigital.global",
                "emailCc": "api@unidigital.global",
                "paymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
                "currency": "VES",
                "previousBalance": 0,
                "discount": 0,
                "exemptAmount": 100,
                "taxBase": 100,
                "taxPercent": 16,
                "taxAmount": 16,
                "total": 216,
                "igtfBaseAmount": 0,
                "igtfPercentage": 0,
                "igtfAmount": 0,
                "grandTotal": 0,
                "conversionCurrency": "USD",
                "exchangeRate": 0,
                "previousBalanceVES": 0,
                "discountVES": 0,
                "exemptAmountVES": 1125.48,
                "taxBaseVES": 1125.48,
                "taxPercentVES": 16,
                "taxAmountVES": 180.07,
                "totalVES": 2431.03,
                "igtfBaseAmountVES": 0,
                "igtfAmountVES": 0,
                "grandTotalVES": 2503.96,
                "systemReference": "PRUEBA/123",
                "customerIdentificationType": {
                    "id": 1,
                    "description": "RIFCEDULA",
                    "label": "RIF / C.I."
                },
                "affectedDocumentNumber": 0,
                "details": [
                    {
                        "operationCode": "C001",
                        "description": "Licensed Soft Keyboard",
                        "quantity": 1,
                        "unitPrice": 301.72,
                        "amount": 301.72,
                        "taxAmount": 48.28,
                        "taxPercent": 16,
                        "isExempt": false
                    }
                ]
            },
            {
                "strongId": "4a828b73-582a-4a7f-87b1-84108a243dcd",
                "id": 9516740,
                "serie": "A",
                "documenType": "FA",
                "number": 1,
                "controlNumber": 5001,
                "emissionDate": "2024-10-10T02:00:00",
                "name": "ASOCIACION VENEZOLANA DE INTERPRETES Y PRODUCTORES DE FONOGRAMAS AVINPRO",
                "fiscalRegistry": "J-30182976-0",
                "address": "AV. EL CENTRO CON AV. ROMULO GALLEGOS EDIFICO TORRE MEGA IV, PISO 6, LOS DOS CAMINOS",
                "phone": "-",
                "emailTo": "luiscuzzi1999@gmail.com",
                "emailCc": "luiscuzzi1999@gmail.com",
                "paymentType": "15 DIAS",
                "currency": "VES",
                "previousBalance": 0,
                "discount": 0,
                "exemptAmount": 0,
                "taxBase": 0,
                "taxPercent": 12,
                "taxAmount": 0,
                "total": 0,
                "igtfBaseAmount": 0,
                "igtfPercentage": 0,
                "igtfAmount": 0,
                "grandTotal": 0,
                "amountLetters": "",
                "conversionCurrency": "VES",
                "exchangeRate": 1,
                "previousBalanceVES": 0,
                "discountVES": 0,
                "exemptAmountVES": 0,
                "taxBaseVES": 0,
                "taxPercentVES": 12,
                "taxAmountVES": 0,
                "totalVES": 0,
                "igtfBaseAmountVES": 0,
                "igtfAmountVES": 0,
                "grandTotalVES": 0,
                "amountLettersVES": "",
                "creditNoteText": "",
                "note2": "",
                "sucursal": "SANTA  FE",
                "customerIdentificationType": {
                    "id": 1,
                    "description": "RIFCEDULA",
                    "label": "RIF / C.I."
                },
                "affectedDocumentNumber": 0,
                "details": [
                    {
                        "operationCode": "SAF001",
                        "description": "AFILIACION LABORAL SERVICIO MÉDICO BÁSICO",
                        "quantity": 22,
                        "unitPrice": 1,
                        "amount": 0,
                        "taxAmount": 0,
                        "taxPercent": 0,
                        "isExempt": true
                    }
                ]
            },
            {
                "strongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e",
                "id": 9516727,
                "serie": "0",
                "documenType": "FA",
                "number": 1,
                "controlNumber": 1,
                "emissionDate": "2024-10-11T19:43:31.594",
                "name": "Jany",
                "fiscalRegistry": "J297182748",
                "address": "00257 Agustin Keys",
                "phone": "2123310585",
                "emailTo": "api@unidigital.global",
                "emailCc": "api@unidigital.global",
                "paymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
                "currency": "VES",
                "previousBalance": 0,
                "discount": 0,
                "exemptAmount": 100,
                "taxBase": 100,
                "taxPercent": 16,
                "taxAmount": 16,
                "total": 216,
                "igtfBaseAmount": 0,
                "igtfPercentage": 0,
                "igtfAmount": 0,
                "grandTotal": 0,
                "conversionCurrency": "USD",
                "exchangeRate": 0,
                "previousBalanceVES": 0,
                "discountVES": 0,
                "exemptAmountVES": 1125.48,
                "taxBaseVES": 1125.48,
                "taxPercentVES": 16,
                "taxAmountVES": 180.07,
                "totalVES": 2431.03,
                "igtfBaseAmountVES": 0,
                "igtfAmountVES": 0,
                "grandTotalVES": 2503.96,
                "customerIdentificationType": {
                    "id": 1,
                    "description": "RIFCEDULA",
                    "label": "RIF / C.I."
                },
                "affectedDocumentNumber": 0,
                "details": [
                    {
                        "operationCode": "C001",
                        "description": "Handcrafted Wooden Computer",
                        "quantity": 1,
                        "unitPrice": 301.72,
                        "amount": 301.72,
                        "taxAmount": 48.28,
                        "taxPercent": 16,
                        "isExempt": false
                    }
                ]
            }
        ],
        "totalPages": 1,
        "currentPage": 1
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Informacion de documento
- **Category:** Otras operaciones
- **Endpoint:** `GET {{core_url}}/documents/info/1F970F1B-50B1-4CAE-9D59-FEAF34316D3E` 
- **Body Mode:** `raw` 
- **Responses:**
  - **Informacion de documento** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e",
        "id": 9516727,
        "serie": "0",
        "documenType": "FA",
        "number": 1,
        "controlNumber": 1,
        "emissionDate": "2024-10-11T19:43:31.594",
        "name": "Jany",
        "fiscalRegistry": "J297182748",
        "address": "00257 Agustin Keys",
        "phone": "2123310585",
        "emailTo": "api@unidigital.global",
        "emailCc": "api@unidigital.global",
        "paymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",
        "currency": "VES",
        "previousBalance": 0,
        "discount": 0,
        "exemptAmount": 100,
        "taxBase": 100,
        "taxPercent": 16,
        "taxAmount": 16,
        "total": 216,
        "igtfBaseAmount": 0,
        "igtfPercentage": 0,
        "igtfAmount": 0,
        "grandTotal": 0,
        "conversionCurrency": "USD",
        "exchangeRate": 0,
        "previousBalanceVES": 0,
        "discountVES": 0,
        "exemptAmountVES": 1125.48,
        "taxBaseVES": 1125.48,
        "taxPercentVES": 16,
        "taxAmountVES": 180.07,
        "totalVES": 2431.03,
        "igtfBaseAmountVES": 0,
        "igtfAmountVES": 0,
        "grandTotalVES": 2503.96,
        "customerIdentificationType": {
            "id": 1,
            "description": "RIFCEDULA",
            "label": "RIF / C.I."
        },
        "affectedDocumentNumber": 0,
        "details": [
            {
                "operationCode": "C001",
                "description": "Handcrafted Wooden Computer",
                "quantity": 1,
                "unitPrice": 301.72,
                "amount": 301.72,
                "taxAmount": 48.28,
                "taxPercent": 16,
                "isExempt": false
            }
        ]
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### GET Obtener un Batch
- **Category:** Otras operaciones
- **Endpoint:** `GET {{core_url}}/batch/FDD85F08-EE09-4119-8A6B-4C57155515C6` 
- **Body Mode:** `raw` 
- **Responses:**
  - **Obtener un Batch** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "fdd85f08-ee09-4119-8a6b-4c57155515c6",
        "created": "2024-10-11T15:43:24.857",
        "createdBy": "api@unidigital.global",
        "currentStatus": 4,
        "opened": "2024-10-11T15:43:24.8599449",
        "closed": "2024-10-11T15:43:24.9288977",
        "approved": "2024-10-11T15:43:24.9315707",
        "assigned": "2024-10-14T10:28:03.7876658",
        "serieName": "0",
        "serieStrongId": "a1a81b57-d2a3-4025-bf49-cf714354d468",
        "fileName": "Api-Core",
        "minControlNumber": 1,
        "maxControlNumber": 1
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### PUT Editar campo Extra
- **Category:** Otras operaciones
- **Endpoint:** `PUT {{core_url}}/documents/extra/b82ec0dd-3d4e-4f72-9e80-af7b3660d310` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{  
    "ThirdPartyTax": false,  
    "SpecialTaxPayer": true, 
    "Port": "Caracas"
}
```

---

### POST Iniciar sesión
- **Category:** Tutoriales > Facturación en línea
- **Endpoint:** `POST {{core_url}}/user/login` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "UserName": "{{var_user_name}}",
    "Password": "{{var_user_password}}"
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "userName": "miusuario@unidigital.global",
    "accessToken": "tu-jwt",
    "refreshToken": "",
    "series": [
        {
            "name": "0",
            "mailTemplateFile": "",
            "strongId": "a1a81b57-d2a3-4025-bf49-cf714354d468"
        },
        {
            "name": "A",
            "mailTemplateFile": "",
            "strongId": "bff47ea8-ec26-4e31-82dd-4c162eb04201"
        },
        {
            "name": "B",
            "mailTemplateFile": "",
            "strongId": "a9f067df-0eb9-415d-9b5c-33c067a895bc"
        }
    ],
    "templates": [
        {
            "name": "SandboxBS-USD",
            "description": "Template",
            "created": "Aug 21 202"
        }
    ],
    "information": [
        "Por favor comunique la siguiente información a soporte@unidigital.global",
        "La serie 0 con strongid a1a81b57-d2a3-4025-bf49-cf714354d468 no tiene configurada una plantilla de correo",
        "La serie A con strongid bff47ea8-ec26-4e31-82dd-4c162eb04201 no tiene configurada una plantilla de correo",
        "La serie B con strongid a9f067df-0eb9-415d-9b5c-33c067a895bc no tiene configurada una plantilla de correo"
    ],
    "environment": "QA"
}
```
  - **401** (Status: 401 Unauthorized)
    - **Response Headers:** `Content-Type: application/json`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "code": "0000",
            "message": "El usuario o la contraseña son incorrectos",
            "extra": ""
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Crear Factura
- **Category:** Tutoriales > Facturación en línea
- **Endpoint:** `POST {{core_url}}/documents/createandapprove` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{    
    "SerieStrongId": "{{var_company_serie_strongid}}", 
    "DocumentType": "FA", 
    "Number": {{$timestamp}}, 
    "EmissionDateAndTime": "{{$isoTimestamp}}", 
    "Name": "{{$randomFirstName}}", 
    "FiscalRegistryCode": "J", 
    "FiscalRegistry": "297182748", 
    "Address": "{{$randomStreetAddress}}", 
    "Phone": 2123310585, 
    "EmailTo": "api@unidigital.global", 
    "EmailCc": "api@unidigital.global", 
    "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",

    "Currency": "USD",
    "ExemptAmount": 10, 
    "TaxBase": 8, 
    "TaxBaseReduced": 2,
    "Subtotal": 20,
    "Discount": 0, 
    "PreviousBalance": 0,
    "SubtotalPlusDiscount": 20, 
    "TaxPercent": 16, 
    "TaxPercentReduced": 8,
    "TaxAmount": 1.28, 
    "TaxAmountReduced": 0.16,
    "Taxes": 1.44,
    "Total": 21.44, 
    "IGTFBaseAmount": 21.44, 
    "IGTFAmount": 0.6432,
    "IGTFPercentage": 3, 
    "GrandTotal": 22.0832,
    "AmountLetters": "", 
    
    "ConversionCurrency":"VES",
    "ExemptAmountVES": 1000,
    "TaxBaseVES": 800,
    "TaxBaseReducedVES": 200,
    "SubtotalVES": 2000,
    "PreviousBalanceVES": 0, 
    "DiscountVES": 0,
    "SubtotalPlusDiscountVES": 2000,
    "TaxAmountVES": 128,
    "TaxAmountReducedVES": 6,
    "TotalVES": 2144,
    "IGTFBaseAmountVES": 2144,
    "IGTFAmountVES": 64.32,
    "GrandTotalVES": 2208.32,
    "AmountLettersVES": "",

    "ExchangeRate": 100,

    "SystemReference": "",            
    "Note1": "",
    "Note2": "",
    "Note3": "",
    "Extra": { },        
    "ShippingAddress":"{{$randomStreetAddress}}",
   
    "Details": [
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 10,
            "Amount": 10,
            "TaxAmount": 0,
            "TaxPercent": 0,
            "TaxCode": "E",
            "IsExempt": true,
            "OperationCode": "C001",
            "AmountPlusDiscount": 10,
            "TotalAmount": 10,
            "ProductType": 1
        },
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 8,
            "Amount": 8,
            "TaxAmount": 1.28,
            "TaxPercent": 16,
            "TaxCode": "G",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 8,
            "TotalAmount": 9.28,
            "ProductType": 1
        },
        {
            "Description": "{{$randomProductName}}",
            "Quantity": 1,
            "UnitPrice": 2,
            "Amount": 2,
            "TaxAmount": 0.16,
            "TaxPercent": 8,
            "TaxCode": "R",
            "IsExempt": false,
            "OperationCode": "C001",
            "AmountPlusDiscount": 2,
            "TotalAmount": 2.16,
            "ProductType": 1
        }
    ]
}
```
- **Responses:**
  - **Status 200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": "e0a9e8ff-40a8-4952-ae2b-f5a03b3f39f0",
    "information": [
        "Documento creado y aprobado satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### GET Obtener Nro. de Control
- **Category:** Tutoriales > Facturación en línea
- **Endpoint:** `GET {{core_url}}/documents?strongId=de3e77dd-208b-4e04-a030-00932b27be07` 
- **Query Parameters:**
  - `strongId`: de3e77dd-208b-4e04-a030-00932b27be07
- **Responses:**
  - **Por StrongId 200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "4a828b73-582a-4a7f-87b1-84108a243dcd",
        "codeName": "FA",
        "serieStrongId": "bff47ea8-ec26-4e31-82dd-4c162eb04201",
        "serie": "A",
        "number": 1,
        "fiscalRegistry": "J-30182976-0",
        "name": "ASOCIACION VENEZOLANA DE INTERPRETES Y PRODUCTORES DE FONOGRAMAS AVINPRO",
        "currency": "VES",
        "exemptAmount": 0,
        "taxBase": 0,
        "taxBaseReduced": 0,
        "taxAmount": 0,
        "total": 0,
        "igtfBaseAmount": 0,
        "igtfAmount": 0,
        "grandTotal": 0,
        "controlNumber": 5001,
        "batchStrongId": "2a6be516-a72e-43df-9a85-b0114c463843",
        "status": "Assigned"
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### POST Anular documento
- **Category:** Tutoriales > Facturación en línea
- **Endpoint:** `POST {{core_url}}/documents/anulled` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
 "Control": 100
}
```
- **Responses:**
  - **documents/anulled 200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e"
    },
    "information": [
        "Documento anulado satisfactorimente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **documents/anulled 404** (Status: 404 Not Found)
    - **Response Headers:** `Content-Type: application/json`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "code": "0000",
            "message": "No existe un Documento asociado al Numero de Control indicado",
            "extra": ""
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Iniciar sesión
- **Category:** Tutoriales > Facturación por lote
- **Endpoint:** `POST {{core_url}}/user/login` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "UserName": "{{var_user_name}}",
    "Password": "{{var_user_password}}"
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "userName": "miusuario@unidigital.global",
    "accessToken": "tu-jwt",
    "refreshToken": "",
    "series": [
        {
            "name": "0",
            "mailTemplateFile": "",
            "strongId": "a1a81b57-d2a3-4025-bf49-cf714354d468"
        },
        {
            "name": "A",
            "mailTemplateFile": "",
            "strongId": "bff47ea8-ec26-4e31-82dd-4c162eb04201"
        },
        {
            "name": "B",
            "mailTemplateFile": "",
            "strongId": "a9f067df-0eb9-415d-9b5c-33c067a895bc"
        }
    ],
    "templates": [
        {
            "name": "SandboxBS-USD",
            "description": "Template",
            "created": "Aug 21 202"
        }
    ],
    "information": [
        "Por favor comunique la siguiente información a soporte@unidigital.global",
        "La serie 0 con strongid a1a81b57-d2a3-4025-bf49-cf714354d468 no tiene configurada una plantilla de correo",
        "La serie A con strongid bff47ea8-ec26-4e31-82dd-4c162eb04201 no tiene configurada una plantilla de correo",
        "La serie B con strongid a9f067df-0eb9-415d-9b5c-33c067a895bc no tiene configurada una plantilla de correo"
    ],
    "environment": "QA"
}
```
  - **401** (Status: 401 Unauthorized)
    - **Response Headers:** `Content-Type: application/json`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "code": "0000",
            "message": "El usuario o la contraseña son incorrectos",
            "extra": ""
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

### POST Abrir Ciclo
- **Category:** Tutoriales > Facturación por lote
- **Endpoint:** `POST {{core_url}}/batch/open` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "SerieStrongId": "{{var_company_serie_strongid}}"
}
```

---

### POST Agregar Documentos al Ciclo
- **Category:** Tutoriales > Facturación por lote
- **Endpoint:** `POST {{core_url}}/documents/create` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "BatchStrongId": "{{var_company_current_working_batch}}",
    "Docs": [
       {    
        "DocumentType": "FA", 
        "Number": 617, 
        "EmissionDateAndTime": "{{$isoTimestamp}}", 
        "Name": "{{$randomFirstName}}", 
        "FiscalRegistryCode": "J", 
        "FiscalRegistry": "297182748", 
        "Address": "{{$randomStreetAddress}}", 
        "Phone": 2123310585, 
        "EmailTo": "api@unidigital.global", 
        "EmailCc": "api@unidigital.global", 
        "PaymentType": "CONVENIMIENTO DE PAGO 04 CUOTAS",

        "Currency": "USD",
        "ExemptAmount": 10, 
        "TaxBase": 8, 
        "TaxBaseReduced": 2,
        "Subtotal": 20,
        "Discount": 0, 
        "PreviousBalance": 0,
        "SubtotalPlusDiscount": 20, 
        "TaxPercent": 16, 
        "TaxPercentReduced": 8,
        "TaxPercentSumptuary": 31,
        "TaxAmount": 1.28, 
        "TaxAmountReduced": 0.16,
        "TaxAmountSumptuary": 0,
        "Taxes": 1.44,
        "Total": 21.54, 
        "IGTFBaseAmount": 21.44, 
        "IGTFAmount": 0.6432,
        "IGTFPercentage": 3, 
        "GrandTotal": 22.0832,
        "AmountLetters": "", 
        
        "ConversionCurrency":"VES",
        "ExemptAmountVES": 1000,
        "TaxBaseVES": 800,
        "TaxBaseReducedVES": 200,
        "TaxPercentSumptuaryVES": 0,
        "SubtotalVES": 2000,
        "PreviousBalanceVES": 0, 
        "DiscountVES": 0,
        "SubtotalPlusDiscountVES": 2000,
        "TaxAmountVES": 128,
        "TaxAmountReducedVES": 16,
        "TaxAmountSumptuaryVES": 0,
        "TotalVES": 2144,
        "IGTFBaseAmountVES": 2144,
        "IGTFAmountVES": 64.32,
        "GrandTotalVES": 2208.32,
        "AmountLettersVES": "",

        "ExchangeRate": 100,

        "SystemReference": "",            
        "Note1": "",
        "Note2": "",
        "Note3": "",
        "Extra": { }, 
        "Details": [
            {
                "Description": "{{$randomProductName}}",
                "Quantity": 1,
                "UnitPrice": 10,
                "Amount": 10,
                "TaxAmount": 0,
                "TaxPercent": 0,
                "TaxCode": "E",
                "IsExempt": true,
                "OperationCode": "C001",
                "AmountPlusDiscount": 10,
                "TotalAmount": 10,
                "ProductType": 1
            },
            {
                "Description": "{{$randomProductName}}",
                "Quantity": 1,
                "UnitPrice": 8,
                "Amount": 8,
                "TaxAmount": 1.28,
                "TaxPercent": 16,
                "TaxCode": "G",
                "IsExempt": false,
                "OperationCode": "C001",
                "AmountPlusDiscount": 8,
                "TotalAmount": 9.28,
                "ProductType": 1
            },
            {
                "Description": "{{$randomProductName}}",
                "Quantity": 1,
                "UnitPrice": 2,
                "Amount": 2,
                "TaxAmount": 0.16,
                "TaxPercent": 8,
                "TaxCode": "R",
                "IsExempt": false,
                "OperationCode": "C001",
                "AmountPlusDiscount": 2,
                "TotalAmount": 2.16,
                "ProductType": 1
            }
        ]
      }
    ]
}
```
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": [
        {
            "strongId": "d62831d8-282f-4c45-8f97-a601764e20fa",
            "serie": "0",
            "serieStrongId": "a1a81b57-d2a3-4025-bf49-cf714354d468",
            "documenType": "Factura",
            "number": 63
        }
    ],
    "information": [
        "Documentos creados satisfactoriamente"
    ],
    "success": [],
    "hasErrors": false
}
```

---

### POST Cerrar Ciclo
- **Category:** Tutoriales > Facturación por lote
- **Endpoint:** `POST {{core_url}}/batch/close` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Id": "{{var_company_current_working_batch}}"
}
```

---

### POST Aprobar Ciclo
- **Category:** Tutoriales > Facturación por lote
- **Endpoint:** `POST {{core_url}}/batch/approve` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Id": "{{var_company_current_working_batch}}"
}
```

---

### POST Cancelar Ciclo
- **Category:** Tutoriales > Facturación por lote
- **Endpoint:** `POST {{core_url}}/batch/cancel` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
    "Id": "{{var_company_current_working_batch}}",
    "Errors":""
}
```

---

### GET Obtener Nros. de Control
- **Category:** Tutoriales > Facturación por lote
- **Endpoint:** `GET {{core_url}}/batch/0f0947e3-3bdf-4030-b3f5-0a19e13a5958/documents?number=1&size=10` 
- **Query Parameters:**
  - `number`: 1
  - `size`: 10
- **Responses:**
  - **200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "batchStrongId": "fdd85f08-ee09-4119-8a6b-4c57155515c6",
        "created": "2024-10-11T15:43:24.857",
        "createdBy": "api@unidigital.global",
        "currentStatus": 4,
        "opened": "2024-10-11T15:43:24.8599449",
        "closed": "2024-10-11T15:43:24.9288977",
        "approved": "2024-10-11T15:43:24.9315707",
        "assigned": "2024-10-14T10:28:03.7876658",
        "documents": {
            "number": 1,
            "totalPages": 1,
            "pageSize": 10,
            "totalCount": 1,
            "filters": [],
            "orders": [],
            "result": [
                {
                    "strongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e",
                    "documentType": "FA",
                    "number": 1,
                    "control": 1,
                    "fiscalRegistry": "J297182748",
                    "name": "Jany",
                    "currency": "VES",
                    "exemptAmount": 100,
                    "taxBase": 100,
                    "taxBaseReduced": 2,
                    "taxAmount": 16,
                    "total": 216,
                    "igtfBaseAmount": 0,
                    "igtfAmount": 0,
                    "grandTotal": 0
                }
            ]
        }
    },
    "information": [],
    "success": [],
    "hasErrors": false
}
```

---

### POST Anular documento
- **Category:** Tutoriales > Facturación por lote
- **Endpoint:** `POST {{core_url}}/documents/anulled` 
- **Body Mode:** `raw` 
- **Body Payload:**
```json
{
 "Control": 100
}
```
- **Responses:**
  - **documents/anulled 200** (Status: 200 OK)
    - **Response Headers:** `Content-Type: application/json; charset=utf-8`
    - **Response Body:**
```json
{
    "result": {
        "strongId": "1f970f1b-50b1-4cae-9d59-feaf34316d3e"
    },
    "information": [
        "Documento anulado satisfactorimente"
    ],
    "success": [],
    "hasErrors": false
}
```
  - **documents/anulled 404** (Status: 404 Not Found)
    - **Response Headers:** `Content-Type: application/json`
    - **Response Body:**
```json
{
    "result": null,
    "errors": [
        {
            "code": "0000",
            "message": "No existe un Documento asociado al Numero de Control indicado",
            "extra": ""
        }
    ],
    "information": [],
    "success": [],
    "hasErrors": true
}
```

---

