## Instituto Tecnológico de Costa Rica
---
## Profesor: 
### Gerardo Nereo Campos Araya
---
## Estudiantes:
### Manuel Calero Ríos 2022082503
### Brandon Mora Díaz 2022164409
### Kendall Rodríguez Camacho 2022049438
### Fabían Vargas Cascante 2018160243
---
## Curso:
### Bases de Datos II
---
## Fecha de entrega:
### 27 de abril del 2024
---

# Componentes implementados

Para el desarrollo y ejecución del proyecto, hace falta tener instaladas ciertas aplicaciones esenciales, a continuación se nombran cuales son junto a sus métodos de instalación:

1.  Docker:
 - Ingresar al siguiente link: [https://www.docker.com/get-started/](https://www.docker.com/get-started/)
- Una vez dentro, seleccionar el dispositivo en el que será utilizado y descargar el .exe. Además de ello deberá de seleccionar la opción de “Get Started” y crear una cuenta para poder hacer uso de Docker. 

<img src="https://lh7-us.googleusercontent.com/0gYbuFbu5FF7hX-GBaM9joDARo9eB3yPY381xqSXeDW5EaqLq6St4zD_Qecfdi9RlgFFGwZAocpw6Hw-LNyqrw9spPwEAMEIrmxZdrDx97zPrnubVZ5_98YV0le8fuBOjMAR7lVHX3kn6Vj7gq4n_RE" width="700" />

- Durante la instalación, debe darle continuar a todo, una vez termine la instalación, Docker iniciará y le desplegará una encuesta, además le pedirá que inicie sesión nuevamente.

- Una vez completados esos pasos, solo hace falta instalar Kubernetes, para ello seleccione la tuerca de arriba a la derecha. Una vez dentro seleccione la opción de la izquierda llamada Kubernetes

<img src="https://lh7-us.googleusercontent.com/4LU4VlvHCxFhivaLPp9y8iI5LKTutENwWYguZGem3byjOMtg-mju8U4ixB4JsokgNcUb8g-6O0m0y9cHyTGwN9Lnp7O4TMX00TVtUhL3d0wqnhpTSXyhP9bZH3zH-tnx2eo53JrZ5KfElcQ2O2uCRLI" width="700" />

- Una vez seleccionado, se debe seleccionar la opción de “Enable Kubernetes” y presionar la opción de abajo a la derecha.

<img src="https://lh7-us.googleusercontent.com/RV6f0wmwpp6mTgqJXr60gW6xYiRh9vItoAf47aFXkHipgQ6Uc8wLb0f7JtVtv9wuWpjLSMzl4BnV4bQrSNINevEOcv_SyVgpf5iDSPyM2crA8AY7n2cyBpyS67MW-EUWGz1nSu73LgTJCAOVtMcobCU" width="700" />

- Una vez seleccionado, toca esperar unos minutos a que finalice la instalación. Una vez finalizada se debe reiniciar el Docker o bien la computadora para que Kubernetes funcione. Para reiniciar Docker, debe presionar el símbolo de apagado ubicado abajo a la izquierda.

<img src="https://lh7-us.googleusercontent.com/DBYgXB0c12fSX8HV_uGxA2tJSbDkUM7QxtY-oBBNzW_Iz52u5qlJLnM1M76F8y0wkRA72413t8v8B66Z8x9wvUX_8LVrfPildTFCM71-kPWJhohUC-8ukdpytWrAV80esgZPk6cYlFYiLcPl_wLBha0" width="700" />

2.  WinRAR:

- Ingresar al siguiente link: [https://www.winrar.es/descargas](https://www.winrar.es/descargas)

- Puede usar el descompresor de archivos de su preferencia, en este caso usaremos WinRAR para el ejemplo. Una vez ingresado al link, debe descargar el archivo que más se adapte a sus necesidades.

<img src="https://lh7-us.googleusercontent.com/Ce8zQmUiTJlzLQzZlHNkBoB8ZhgMgjXnGN2M3WFdObuX7O_zFBX0GwjmltmS555I2wF4FXOK4g7WH3mYuYr75tL0p8-acPSGq0tKDrObiqK2d05I9OIkIh0hzNhNKxXZ7hLxmLDsJ3sxtvMU22WrDtg" width="700" />

- Una vez descargada solo debe de instalarla. Ya con eso tendrá el descompresor de datos listo para ser utilizado.

3. Helm:

- Ingresar al siguiente link: [https://helm.sh/docs/intro/install/](https://helm.sh/docs/intro/install/)

- Una vez dentro, debe bajar y seleccionar “release”

<img src="https://lh7-us.googleusercontent.com/7r5khisSQi14742qwlKBCODvKs9AM8_lutJjQsoyGk_MSvXjlFE7iRXLv7Z8-vk-lhHgXKNdtiStGygzcjNltFwV8ycnvlzcBXlVUBdKdIzKr-gInBkQQjwhUEmCIQ9tm2RU5gzwfJYF5Z08UVk8oZI" width="700" />

- Al entrar, se redirigirá a GitHub, ahí saldrán las versiones de Helm, debe seleccionar la adecuada para su dispositivo.

<img src="https://lh7-us.googleusercontent.com/xlyzA7FcczehOkHCKh76ALaamY3jSy6p7xgoKevtMtQTGnGJxbz2MuJCbPU1gnFzKiEkzwBY2YDRrJUjHTfN6AtcNm-XUK3DPWYGxZXz6urR-REZ3LazTB2hGqFXI9C6pW1X27gn3tI-NtaHj_0_hm4" width="700" />

- Una vez descargado, debe descomprimir el archivo. Una vez hecho debe abrir la carpeta y buscar el archivo helm.exe. Una vez localizado, debe obtener la ruta o ubicación del sitio donde está guardado el helm.exe. La marca amarilla es una guía de dónde estará la dirección del helm.exe.

<img src="https://lh7-us.googleusercontent.com/qA_rSVatETtcbpb4_GaOcBCIniB4TT97DITVY9jkWvCkmGyZ3QL99pfeQTVdNRnzW48QEbEUmb6m4q7a-GNsGYgMjyFVKkJWYER36qMJLDgevHcx8-fO7eUkOdn5UA7BO65siB1bRqO5dbzyexQg3LA" width="700" />

- Ahora, debe buscar el editor de variables del sistema de su dispositivo. Una vez dentro debe buscar el elemento llamado Path e incluir la dirección del sitio donde está almacenado el helm.exe, dicho proceso debe realizarse tanto en el Path de arriba, como el de abajo. Una vez realizado le da en aplicar y aceptar todo. Al realizar esto, tendrá instalado Helm y listo para usar por comandos.

<img src="https://lh7-us.googleusercontent.com/9UwVChpT29UkswhFz3m_zVSmTKZOzrb3j-NbbcdSfOBnmhNAiS612ZapKEIdPkz8BrUQMQAlOF2wY5LnexBt_1M0zBfOjq6izjtFhTsDGB6IPXcHkgEV6CmCFEXFmdFdCgIKUANBeNShm8pfjlCjnYs" width="400" />

<img src="https://lh7-us.googleusercontent.com/QMPvgtzMZxzDDZECO8kuK0RJwKgWW6kxo0ypvUBO0yq2UVdM1S2nn8wmSvh8YeSiagWMp7NC4-1AFYi2uJSnlr3gqTq_DyrNEtCW_YgWZBMFQbeVPkxiNhd4zS2nSBm4ZGsiwev8xibRmVg2j1Chv2A" width="400" />

<img src="https://lh7-us.googleusercontent.com/S1SPQJkPjmxBZIzGiUWWD7rnmq0RiOAjZqeCsj3P6nQuxnM8Sf7Wl-TPG8y6X5ZYRe9EFoSznMqg36ZgtMdMnpFe-7X-YFudagE_RqpPiSqzNZgyXefwTGlFLMPMlIETUW8wFmhpG6HfOUF3TuaWcXs" width="400" />

4.  Lens:

- Ingresar al siguiente link: [https://k8slens.dev/](https://k8slens.dev/)

- Una vez dentro, seleccionar la opción de descargar para su dispositivo

<img src="https://lh7-us.googleusercontent.com/1g98137F1q3NCKBwXPOUMmvMwsyf1GE7GHiKCrAJ7UdMgjuAYiBvisRFpaCv9U1GIYbrFsLtFQzVu-Vx7IJr5FYXFbosGZQ7UdNf9uITN1MzkWdlYNeiDDamWhH0GGeOS96WUeNcIrL36UMwMI7HTDg" width="700" />

- Una vez dentro le va a pedir que inicie sesión, cuando lo hace ya tendría listo para utilizar Lens. No necesita configurar nada, pero si necesita ingresar a otros sitios, pero más adelante se le explicará.

5.  Python:

- Ingresar al siguiente link: [https://www.python.org/downloads/](https://www.python.org/downloads/)

- Una vez dentro, le da a descargar la última versión.

<img src="https://lh7-us.googleusercontent.com/iXFNaU_jEwmNprkyxKp5-CvF9AVB70OhhLJWYWbkI9odh2gNVHXjHZEdzXzcwB85iAldS3l-rCnFhHVA3XQgkgofyOUPt_BbjLhEIdYgtHHk1AYrmL1K6ysk8PGIxafSrz_f97sanwe-DpyUaJEpcKg" width="700" />

- Durante el proceso de instalación, solo es importante marcar las siguientes opciones.

<img src="https://lh7-us.googleusercontent.com/avQ_c2N8wT0mr6--ym1x8El5uMFZHwfSDdKJMizmzDpVZ5XD3BZcq9O0XtzgXbfo7oOm84FOlt11_3JHx7u-FwAM2ozClIzQgalaUaTja7GEVsE_N9bLcFswIgQrI6YhSvCMa0h742Bpu3oE9cUQDOQ" width="400" />

- Una vez seleccionadas, continua con el proceso de instalación, dándole continuar hasta que termine la instalación.
    
---
# Instrucciones de ejecución

1.  Se debe ingresar al repositorio de GitHub: [https://github.com/BAMDH/2024-01-IC4302](https://github.com/BAMDH/2024-01-IC4302)

2.  Una vez dentro, se debe realizar lo siguiente:

- Seleccionar la opción verde llamada “Code”

<img src="https://lh7-us.googleusercontent.com/oi8ts8Wmb2qYQ1sWNlXoueAFBqMbq3ihgvpNSZ1tnVgU4ucb2cZKCtpZzeMsH-fxA2RcokPZ3ZuRKe1cjoQYGRXhMeAZ9u61_sYCBtZZV3ja_rukMNaG0-Me4noDsq9wBAYdna_lm-8hx_sPTSCsPdw" width="700" />

- Una vez seleccionado, se debe descargar el proyecto en la parte indicada con rojo

<img src="https://lh7-us.googleusercontent.com/L1EAYfM3wmB7co4EjETzDJPuY8wZACZaLDvgI5nFg3HpXiQqwY3SmjBkYG1KCpXhrfKi19w4mi1equTrH2mG3m6ALU20WaQG5N97MDJREKuwutETINXGmAe2z_MxKFzZ-CzU5xKlooNcNrU1Jl7bUrc" width="700" />

- Con esto se descargará el proyecto, el cual debería abrirse con el editor de código de referencia.

3.  Cuando se abre el archivo, debe aparecer lo siguiente:

<img src="https://lh7-us.googleusercontent.com/Ah1BpzWWjV_sfK4wdrDjwHvHw71BiqP9T0lb3S3gRJDFaPatVQoGB_Bf_4Wlt1Vos_KKzSPzdqeeXBF2a6QT_xY79rGPP4zcWPIv4vK1b3RmEfYQJNbkkf_9Zu5RdLExm7xrKpTT7cLBKDKlwrFw9VM" width="300" />

4.  Se debe seleccionar el archivo llamado install.sh y ejecutar en la línea de comandos lo indicado dentro del archivo, pero antes se debe realiza:

- Primero se debe tener abierto o en ejecución la aplicación de Docker

- Una vez en ejecución, se debe de ingresar en la línea de comandos (cmd) e ingresar a la ubicación de la carpeta P1.

- Cuando se esté dentro de la carpeta, ya se puede ejecutar lo que indica el install.sh.

<img src="https://lh7-us.googleusercontent.com/y563NnbL_xdd-dRKs9NW1s6l8fBVumGUgOUKs22mz7y97zTBAT9HaYvg_DR4j2zLZ3FfRVhQPL4ZEuqLbFHVX4loJZs8ucPYHnhxROqT-tRS1t8G17iamm-yfuAOMpX-9h6l9g7apZ9WPaqpVYfm8Rc" width="500" />

5.  Cuando se ejecute, se comenzará la instalación de cada uno de los componentes, por lo que se deberá de abrir la aplicación Lens y seleccionar la opción de Docker, para ello:

- Se debe seleccionar la segunda opción y se desplegarán varios elementos

<img src="https://lh7-us.googleusercontent.com/g_Wcxrssbgh4W4ea-yqDMNeIf2ZZUwwDD9LEBeAJoPDrmisXu5DPJvEmrvz2XNS3CpCy9offf3wTaZ8n8mi1ZGEbeBcDeZMXwyfccT8FWbKr_ICs5uotXuGVPvEggBI0yJTmH3mVaQ_wKRehcW2jGQU" width="400" />

- Ahí se debe seleccionar el llamado “docker-desktop”

<img src="https://lh7-us.googleusercontent.com/fdMwiRB0VE7t6FdE5jBwXVUe25R2jS88S4n4BeUZ1Ws3u-2nf9rhN0cAoNVxZvHab7HNuRkpj1UyjHyr3K3f1fFLzjwGQy1E1Bjiwq3OifKoPsC2iQx7dhdK4fqW91vDFwQo7K10yVfRx0dJmKlSHUA" width="400" />

- Con eso de abrirá el Docker en Lens y se mostrarán diversos de sus elementos, se debe seleccionar el llamado “Workloads”, el cual desplegará una serie de elementos, de los cuales se seleccionará el llamado “Pods”

<img src="https://lh7-us.googleusercontent.com/ejV5n64bA7M_S3O9o_x7NzWLGFADlpiIeAwFbAUrZNe2Cu33IQZoVgF3veV8MhNh-joSqwoWjtz6_G-fMnN2YZEYOsK-7788DPiDRtCFFTr8l4OD6l7b4nhHYy_smKrmJd9O7D48rIDjtUgbtbArdgo" width="200" />

6.  Una vez ingresado en Docker y seleccionada la opción de Pods, se debe buscar el elemento cuyo nombre posea la palabra “Kibana”

<img src="https://lh7-us.googleusercontent.com/sb01rXQstKrRvQ4Yo40ADZskvNsxfyYcjxF685LRa9plfdSMM2hzE0QyEjBDSgLaTjwkFGlFDHnPgR1smB5C0iSDAU4t2bOHNA0BTuTOF9rYYl7oC9lPFrasv-Z-SdMY8zCYcUlq1IUyuzVoGMQyMmw" width="400" />

7.  Una vez seleccionado se mostrará un menú a la derecha, el cual bajaremos hasta hallar la opción de puertos y seleccionar el número que sale en celeste

<img src="https://lh7-us.googleusercontent.com/RX_-PkH7jiXmrocsBTcuk9k-fOtMlAeGE2sLpSHtLwmzQBgzVfASTw3XQO_Nbo9IbNqUUhMnivpOnCaI5mE9pHjxL6la1l6D6XZXkeNlnJxtQLQF5NynKm2ndTTv4kiP7crPnwoknHY4t0VvxlAtnuk" width="700" />

8.  Cuando se selecciona, se redirecciona al navegador predeterminado del sistema, en dicho sitio iremos al sitio de la izquierda, en dicho menú buscaremos la opción llamada “Management”, dentro de ahí se seleccionará el llamado “Dev Tools".

<img src="https://lh7-us.googleusercontent.com/GOkxRP_AVyIDBO0aXbtMd_fSsgOhGUdY-g_uKzUwW6J-DuaCxEeaYC8LVl7biLleH1HAcoEcQS9dhne6fMs2AtzuXVMunDkAciDkR3Qj7jPWZhZ2fb-_b6qLqB21CXvZUUOg_p63sDi68F7ZGzGVfUA" width="200" />

9.  Al seleccionarlo se desplegará el sitio que permite controlar Elasticsearch mediante Kibana, ahí se deberán de realizar la inserción de datos. En la carpeta llamada P1 hay un archivo llamado “comandosElastic.txt” que contiene lo necesario para realizar pruebas en Kibana y Elasticsearch, por lo que deberá copiar lo ubicado en dicho archivo y pegarlo en Dev Tools.

<img src="https://lh7-us.googleusercontent.com/e98l0RzQsBSZdQsWH5qIvpokKUB_8RVWIdk8aM4g2byyyBLGDa3rlOX2MJbDQkx7h2L10pAbUoEmLaRR9WPwGiyVZXSuKWsKqE7kqMXfGRI_H0YeqfZNXZtQR5marPqGbVj88hOM51MxBKSpOwFJ0CA" width="400" />

<img src="https://lh7-us.googleusercontent.com/ggzApIG3776peeVuKDvrmwUcZSIB_fPNrfNHUFf6aM1p3pyHQ4uMzvCYU54TTh4TCROGghIY4xCkQZtkjqhJYSAraQFjijg-hM7OZEyWyrFOh2cE5g6ydGcOqdvuOyrHAAze-Z6CxXaGwJaCKoQxGaI" width="400" />

10.  Ya con eso tendremos los comandos para realizar pruebas dentro de Kibana, con esto estamos listos para poder realizar los procedimientos del proyecto, por lo que tenemos que volver a P1 y ejecutar el archivo python llamado crearDatos.py.

<img src="https://lh7-us.googleusercontent.com/BMCGEGdfvaHJqm-gelbI_J4D9nUna18BnY7H_LpMrUU30f4dUNOqQxrp8BfSL3JDqV-i-cBL0Nz366NACqvp2pc_ethyM23xZcYa14WtW6L9qZLiEGsTU1gsXBexPxBU5i3_962odNVE_dCsr3_fNdg" width="400" />

11.  Una vez ejecutado, se debe desplegar el mensaje que indique la inserción de datos en MySQL

<img src="https://lh7-us.googleusercontent.com/avM0QKJ_kvYXZ9YW6G8plpFOFL9M3X80wuTtFYxq4v3zaa-C9Zmv0J-vMcRkQ7pzID7meNEpoCrVwl4AfunStdey1Ad-C2sd4-CxEdMjVbCJpNXq8Kwt5V4ggLefGPUaGHa5KVET44qEtAVPA3vNQ1k" width="400" />

12.  Ya con eso terminaríamos la ejecución de documentos dentro de P1 y nos centraremos en Dev Tools. Con los datos pegados previamente en Dev Tools, buscamos uno llamado “POST /jobs/_doc”, en dicho sitio deberemos insertar el JSON que se posea para datos, pero en este caso ya se posee uno de ejemplo, por lo que simplemente se deberá de ejecutar

<img src="https://lh7-us.googleusercontent.com/GLixFBvE19Oav3oI9qQ8Xiydq_N1tZDo5H9_5EKUz7lhyuiRYSPYFWC8jsQmohZRk6E2SAcynJaOvcT0sz9erTI755W1SgO0or2lgmLWqaP8oSyD8QjkU8V7MWufR6ORhJ6lpndmsOQe7ZBEhyc-7Tk" width="700" />

13.  Una vez ejecutado, el proyecto comenzará su proceso de automatización. Para poder observar su procedimiento se pueden escribir 4 comandos. El primero mostrará los datos ingresados en el índice persona, el segundo muestra los datos del índice groups, el tercero indica los datos del índice jobs y el último muestra los índice existentes. Resaltando que la diferenciación de cada comando se hace a partir de donde comienza y termina el GET en cada caso. El índice persona es parte del ejemplo propuesto, pero este puede variar dependiendo del JSON, existiendo dos maneras de saber que consulta realizar, la primera sería buscar en todo el JSON el elemento llamado “index_name” y obtener su nombre manualmente. La otra manera es ejecutar el cuarto comando el cual brindaría todos los índices existentes, siendo jobs y groups predeterminados del proyecto.

<img src="https://lh7-us.googleusercontent.com/t6apmYB6s4TKV_7N3SNyEEsSiRkQbC0Oxix8BFui2ZO4Eps10N0rWP-4d_mxRyF_ef456MFL2LMirz37DcGA26PC51_dW2W0nNM9u-_ho_xV4gzcLo61NCZajcghjzgr-ITAOzjsGOFcZIMKVJqdfOI" width="400" />

14.  Durante el proceso se irán eliminando datos del groups hasta que quedar en 0 y se añadirán los elementos en el índice persona, el cual no contenía elementos anteriormente, en el elemento “value” se encuentran los elementos totales de cada index

<img src="https://lh7-us.googleusercontent.com/W4Wv1vDbBgeCLd5Is-svD3j66IkFiPTMA4BEAX7niJzFul3zF7rWVgfdWVJ1UdEtSXx3LIpdTLfFkW8X3mKRxro7j77sYy7e9sNPIpNhzUger1Mpv1UV0bPaP3MmkIHb8AgMolJD_0vcXEzJB6n6_yM" width="200" />

<img src="https://lh7-us.googleusercontent.com/neA3cZV7hOLV8cweEleDj8F38k42jRl0flHVEeDHcZllRBU79TTLai4pSnvhB7HLTp2qCw_jzM-tSIEgDMAyIaGBXVvzQtuYy9RbPS6XCvCrLv7HbhD7RQIXKIQfGFp3m9Jd_1xf60dbBqDCftEq3qA" width="200" />

<img src="https://lh7-us.googleusercontent.com/L8zdgTJoPSX27jKCfeZ3jjaSKBrIxuQ4f-vmBRgyZLEgJwamtc51Mv_x6FbdQI3ptDR77HYnPesUEaBhQAzxnC1vsal06ug0g27sJ8U0fo4rJpgMX5n4OJB1wiApPfembuGUJYS8y2EG3pN3p9Hy7HE" width="200" />

15.  Con el proceso anterior comprobamos el cumplimiento del programa. Ahora se procede a inspeccionar las métricas de Grafana y Prometheus. Para ello vuelva a Lens, en Pods y seleccione la opción que tenga en su nombre Grafana, una vez seleccionado, busque el puerto y presione los números.
<img src="https://lh7-us.googleusercontent.com/tNtDzUs6c-RUDR1RdX5jdxbQfmcsMJl7nPfeB-ju-Zj5f2xIi29dRhyYBjULaI5W8EPZh9hp1A_QqBJMf2ekMjh3m52Iliazznw9RhriKnO3urKHUhC_9AwLmjF-2HQca3I3qHf-DmmcMGcwOdMDO3o" width="700" />

16.  Una vez dentro, se solicita usuario y contraseña, para obtenerlo presione en los ojos que salen en el Pod de Grafana, ahí mostrará el usuario y contraseña que debe ingresar.
<img src="https://lh7-us.googleusercontent.com/hTFybmYTekuX52E-WboR-IJN4bKAu7ckmAsHxiXw4AZAtbPDe7z8-TogIEc6FbAp0n_GYQMe1uB8MD93HKCsRpole36wImEhi0Ye5Oz8dUiXvkR55227l0xiqD9kPUOLnCclgnwozPs9gOvjCLTs6Bs" width="400" />

17.  Al ingresar el usuario y contraseña se desplegará el menú del Grafana, ahora debe ir a la parte de la izquierda y seleccionar “Connections”, ahí dentro debe darle a “Add new connection”. Una vez seleccionado, debe presionar la lupa y buscar “Prometheus”.
<img src="https://lh7-us.googleusercontent.com/3B0_bgupjz9pT9TE8p4-jIxVaXck4A1r4DHMM16GDZDAHwc73fS8P34-FBmx6bcaYv0yjpPahOZah-CEpkjNg1k_8rW8TRDflx_S5S1LBDuYrKgeRdyLHLl0XfnCOI1YFADcBq7x9eretUXSWqNs96I" width="700" />

18.  Una vez seleccionado, hace falta configurarlo, por lo que debe de introducir el puerto de Prometheus y crear la conexión.
<img src="https://lh7-us.googleusercontent.com/XXLKntFTh4SqXiPV9yAG9DlSLzgr-EB8a1yW8FoanBthBTpxgfN8Pqa-ck42aaRDDbTfyytfYcOI8Jy0yZbp9v6qeqowsmgg8N1XIvh0VOz8wSkija_QycIajfwZQUkMMO2rG3l-JsWV1_9iLbjMeYA" width="700" />

<img src="https://lh7-us.googleusercontent.com/mA5WNGN90UxPaU_N7yuVuRh2gvS-9zMkmpTeQOetdF1E-3Gp8o_ze7pGp8LTFO64aR2NFnZMlUJwXLFYVz0nBAIycYFHdOFWlPr9DjpOG-dPKFX21x247Y2bvXoo8G_eR1tTt4veNk7bMyKmmzOW19Q" width="700" />

19.  Una vez configurado, nos iremos a la parte de “Dashboards” en la izquierda y darle a “Create Dashboard”. Ahí dentro debe darle a “Add visualization”.
<img src="https://lh7-us.googleusercontent.com/jcvWFgWp3oK7ZzpT9HtD8YKkEomXzRFKaD_5R5AbGfM-FfXpML_73GmCLNFwQzH1QMlC35jLMIu4iQd3ItvECswH3xs7yAvjrTaV3AKZheCVQpHu9w__ISvq-hFEA4V7J6W0eI7AmCqRhQQZ-Xt2pHI" width="700" />

<img src="https://lh7-us.googleusercontent.com/ewdvTadXiIIJ2GbP-55tMFsnsIGmX3dP-gS6mxSLsmJTs5liZmDIg2rtNPRAYaCdl6BimFAEbhl90evDqRcukIswcAKLLOoQlxfMXBJCH-tJGnmZnGhkG6uO1EmVsM4ZCVKH03xBEva933p6o0bJMVA" width="700" />

20.  Una vez hecho, se despliegan varias opciones, pero de momento nos interesa únicamente Prometheus, por lo que solo seleccionamos esa opción.
<img src="https://lh7-us.googleusercontent.com/MvjpdRPdzYa6Xywsp1uGlTjO4XwesRiG1UZ4l9kqaS8g8-NMuh7wgCo_b3fiYmOktbSYoTj1y0mrsDaUhltrjNqELt_p2Pv0Vx39QWG8UV4yaf2NFiztWZ0phKcfrjgE98lf-ic7J58KS3WE5209aB0" width="700" />

21.  Ahora se despliega un nuevo menú, aquí ya seleccionamos las métricas que deseamos ver, para ello seleccionamos la opción de “Metrics explorer”.
<img src="https://lh7-us.googleusercontent.com/BjMkrutD_qdBEqOCbkiHA0Bg5t_D8b2nCZaVgHDmE1xLdlcCwsVDTTSDNumN6KVyHy9RONNd6q0ODbIInjwwpAUGt5kQEvP_-8SlEveE4XHuDZgdM01AopaLuWk91xfRONZJ1SWcOdHlJKqHB01yHAg" width="700" />

22.  Cuando estemos dentro ya podemos seleccionar entre las muchas gráficas que hay o buscar una en específico, luego sería presionar el “Run queries”.
<img src="https://lh7-us.googleusercontent.com/Lf5yB47A4s5K4q1HCBhfaerF4i1_Aht5EN6ifTl1w7BVhjEXfdlJTsPSvu8HwP81PXCOWyCgA8DhK2xUbRYljsZf21Hvlym7PzpqBmKqzbdk0rEjmJ0CoLR9y6UDefT99Sje1Sdt9N3HMxrM2b4-nXY" width="700" />
<img src="https://lh7-us.googleusercontent.com/lbafVQrCDYdNRy6phNaVUULBLqukvSGtaQmOneSP18eHj1DuPBSGFyrQzp7HRcr7QDyrGFSxWEM1P_EBZcRhf4-nwUbOs__ast5Am2vUAKZ6zapFbF3iUFLf0POjv4bJmfy9gELifYHATSkhIy4bYRU" width="700" />

23.  Ya con eso hemos ejecutado todos los procesos disponibles en el proyecto.
---
# Pruebas realizadas con pasos

## Prueba 1
Para las pruebas se agregó el siguiente job a Elasticsearch, dicho job se encuentra dentro del mismo proyecto, el método para agregarlo se indicó en el proceso de ejecución del proyecto.

<img src="https://lh7-us.googleusercontent.com/hUFvoovUtvL43qf3uNcAA9Ve7hxRAqByRc4S83l3acGuBq8U-Od_0StL3Ca8JUxFuMa4qp3MslzHQx6rjMZm2t8uYDG4a6_VHpNJ5rP1EnQJ51XLqowEerYX0K5D5Qi5FZwR0l0qT-ksZBjtFvWVROo" width="700" />


Dicho job es leido por el orquestador y crea los grupos basandose en la cantidad de datos que hay en elastic y el tamaño de grupo indicado en el job.

<img src="https://lh7-us.googleusercontent.com/d4-klqUcoCC7ulybdDYxPEIt3jxmGTFjtlsfeyLURVpynqEEstV1AqAE8bfK-kO8wR0DIpFtUGP8AijUl6TKoZtdQi_oMLEWhLiEzZRazIeSH_PN6uifcfMG7NrUg6cYtK41e9qnMJ9AAmhE1CDFpsA" width="400" />

<img src="https://lh7-us.googleusercontent.com/BL8o6a5DkTOaKYHZllWggNnrLOC3JExitC3TITpdA673Z4qTQBj3JGRYUdwV8mQCvKXnbmo2fhahP6JQvR9Xp8J6beRx_idNrDz_wdWeswAjF0U6ajH3GRov0nltLQp28lvweBE_N8sCpTsu0KTp5eY" width="400" />

Luego SQLConnector lee los mensajes enviados por el orquestador mediante la cola de rabbitMQ y agrega a los grupos los datos que están en la MariaDB

<img src="https://lh7-us.googleusercontent.com/F1wC4DPnXp36EhMSdkx1j3gUFbIYF2Br4YerliD4piaFRJF5Bgte053mH99NirT69_rBJ0XvZXinf_lksFBgzNIbtb4XD6EIuUqUrHly8-1dmQepvzQwDNlm4-p_O-hZgMFp-Fl4ykBVLAfQLkcaE70" width="400" />

<img src="https://lh7-us.googleusercontent.com/WkOOm5u1UJfYoW6EZoLlPCrApNWfumW1TwknC90a4ZWsw-x9Jj4B4NVjvinQgt2tVx2dwm_Pigtrp5vWqUu6Pvb4lAw7N3fhUEmFm-IUr-XVyWQgmzR9BYDHGq_6O27atjKCYFM4qrA6nvzMNAjT5gc" width="400" />

Posteriormente SQLProcessor se encarga de agregarle la descripcion a los grupos conforme va recibiendo los mensajes enviados por SQLConnector

<img src="https://lh7-us.googleusercontent.com/I6qwND4GA1tnwUV7E7OvbM-O3b2dTya90sh3_V8x4an-gun83n4HIlxzjHulq0bzc_9k1NuJmc61-Qg1y_1rgHPtLTpBOeBZm53LJujRtzsxcmAbICW44e0XpYYJctvecfmQsdHXGAPbfN2SvJd-GYw" width="400" />

<img src="https://lh7-us.googleusercontent.com/MsJ3VHgpc9ibyEnIAXmP30GuM4LiBaEv3pEjFkNFOc3SPqbeVTu0SC2yWbyXVBhmRvzHg_gXWrDk9BUH8bjxlOcp6JDbHIAl9EzIfBpG8hQwWXcAlPzbxkYDSU_A0M5m_U3qEdLHqYLCZ1Ks095OvzQ" width="400" />

Una vez se han actualizado el campo description a los elementos que conforman los grupos, el regex processor se encarga de extraer la placa, basandose en la expresión indicada en el job, y la agrega al doc para actualizarlo en ElasticSearch

<img src="https://lh7-us.googleusercontent.com/z0ba3ATUQnDgA-ORBoe7lNC6QDh4mg83a2wplywqFuZkg0Xq1IMAUSGOoBpWl0Ma9wRoQkOMaP1VCXjH0avWpNXIda2l8KxOEBZ2yalffHlmqNEwrOi-kxuueMIHR__y0IBQuAHNVvzqCa7UFzglCgc" width="400" />

<img src="https://lh7-us.googleusercontent.com/4C_pvWIHlAKNyrjnAu_8lP5ot9xuXQSBdtbi4jgAFVkg7_X34JMqAinQp2JkIOjrcHTtYCuVXxgAUke9HFn0UgvlrUr5u7Z4T2QiETF_P5Jry__dSO_io6d-7Nd8-ilZCnMBxCglvTywaL9wLgcGxls" width="400" />

Finalmente ElasticPublisher mueve los documentos al indice persona y los elimina del indice groups

<img src="https://lh7-us.googleusercontent.com/3ifYwwvGVrt7L-35FCVYe2FOU8e8dT8MrjZvTmritjSFbrtC6e0dFGNgu9-OI50F2uOZDHc4alpc5WUZWx8Fk5BoHsSVk77Y4UaQZCJOGpy5TfQjDqFIhRYF6S5PbHQgCEtgWcSnVFzk9XYte86hDEg" width="400" />

<img src="https://lh7-us.googleusercontent.com/cB9nIcNqJBBZNv-0rJYiyxod1rsAClOB6cwr_t303TuJbCt2WVa7rH35NKsdeKIdV2TcVK0Zb07_6vk2htJNPxOJsrpkrv583U8yLPPNFbZaLwNzHNEoVlHx_D5deJ_MQzizY_aVHeoxDg728Rxh9dc" width="400" />

<img src="https://lh7-us.googleusercontent.com/gPKZrPseMIsyBwVWx9ZIuSS7jkG9TxBldadexbqGUe9Xsmmy-x1MtwcYGvmFjLyaYWJSnCTK7fVRlXAm0BiYbRDVw4fAxh4ISek1eikq0s_fJ0uR9U-y_or0Q_097u0q-OOpVlKMir4JNJOqUOrHfJQ" width="400" />

## Prueba 2
En esta segunda prueba se utilizará la misma estructura del job, con dos excepciones, se realiza una sustitución de tres valores. El primero es cambiar el job_id, luego sustituir el "expression" para que se muestren resultados diferentes en los datos, por último se hace una sustitución en “grp_size” para que cambie la cantidad de elementos. El nuevo JSON sería:

<img src="https://lh7-us.googleusercontent.com/daOLzw0C1Pw0FYA0KmDzxjJZ_4w1WKq93yixFIW0TFv5HYK0rfE251vcbuZ4xsb4otqVdzcXMJp_AA1O6Bhq0tMv249zHP-4QmAt6M4p14XgnEROT8mpwR8vlHPXh7noxaSrKg9DOZ-gONNxHg2WPyk" width="400" />

En la prueba 1 se muestran los pasos realizados a nivel interno de código, con el fin de no exceder en extensión la explicación, se considera que la prueba 1 fue leída, así que solo se mostrarán los procedimientos mostrados por Kibana.
Una vez ingresados los datos dentro de Elasticsearch por medio de Kibana, se debe esperar hasta que “status” sea sustituido por “in-progress”.

<img src="https://lh7-us.googleusercontent.com/yyqptcTzKHD9aVwDP6rTTG7JT2dsvCUavKaykpvwRQ2DziVTn2SfeHoevrD_gdpAuwUEmmWVuiaTKZ5Uvqz0SJuHBr7P6DfN2HsbCdX_77rgnMVbBuOjXwZHVst3CCwX7TaWw18ne2oiBV5gHCD2x3s" width="200" />

Ya que se muestra, indica que los demás componentes están realizando su trabajo en la adición de componentes en los otros índices.
Si observamos el índice groups de manera constante, se evidenciará que la cantidad de elementos van a irse disminuyendo dentro del grupo.

<img src="https://lh7-us.googleusercontent.com/KAGmssEW_gswKjNjAw6s2w_STs7GAIhwVCZ7kWiH3L4bs8IJbRgE1Ucy58DZSoKjpDTaImz6bBfueilVJpMx7p0XdGtoH69Ls0XvDHMhNn9Fx6Wqa9OzF6qcN5OWFLNlpBKojgRMlzOhkzYJIiU2izo" width="200" />

<img src="https://lh7-us.googleusercontent.com/WhRqTRp2FLmCSwIt_gZYatngX1jUCFlsMAhCw7Aby8QGUG5fYADvc67HA_Y4wUFK-Yjef7m4YiFoqhKWsRm2N3sB4uphcz01bj0HSiE0T4XKt7C-c7lxaXhfcKPHJ0sJoyTI9DaGxpGfXxoYhz8Uid4" width="200" />

Ahora, al observar el índice persona podemos observar cómo este va en aumento.

<img src="https://lh7-us.googleusercontent.com/5g77kl68SilDvn7ugOrS7ebwLq8hCpvGgeLpqfGGj_a5zEFK90NA45CayADrpedO1NM0Ly8eV1FYMLSyickMZeLkIHnCcjAhqWchfPlfG0HwrYxRLKCcmju_qEb1aJIsReFijiTdFIM7i-LtzkyhTE4" width="200" />

<img src="https://lh7-us.googleusercontent.com/5vi4_8gFpnj4uowVOu07TvYc6VFuBS9wiVFEtDcze5JL4ZsYQdhBFVh-BVna7alrlGR44Wc_AUsRs15aMqWDC9SkIyYJfGTmdO5wxOqKEWkbrJnH3WuABneyUAHyIYOXFh9DvN2XE6XnG2IlFBTaiP8" width="200" />

Una vez que groups quede sin elementos, queda como indicativo que el proceso del proyecto finalizó.

<img src="https://lh7-us.googleusercontent.com/8cuycnBILE5myn3P2hCJF-FjqHcAGNYGAxJILpc3_zzRnU1MLKFWcfbXgiShZq-9lz1H5ZK27MdLPaGL6M1E-cOLJ1ATNeohL1s_h8hJGg110sij5wH1XkHw8zq5SDITDsEi5moadokCL9sJiGZJuT0" width="200" />

Ahora, como se indicó, se realizó una sustitución en “expression”, con esto los datos que se ingresan en el nuevo índice deben ser diferentes, esto considerando que en las pruebas 1 y 2 se utilizó “prueba” como índice destino, así que si observamos el último elemento de la prueba 1 y el primero de la prueba 2 observamos que hay más en elementos en uno que el otro. Esto se debe ya que el primero realizaba una consulta de todos los elementos, mientras que el segundo de solo el “id”. Para más pruebas, solo haría falta sustituir el id por otro elemento de la base de datos, como lo es cantón.

<img src="https://lh7-us.googleusercontent.com/kAvqG4fWcPByGVj3AiPu0kWpmJ97J4ygbfOBt4wcnG1lEujM2FZi2TWhiwZZt4p9TFu1QuFdTugui8k9KzmjK-S_crsc_DU4lpF3O8HeLYmlegOSWCRux9oq3Di7Vc2972z2CvUDZR_d0p9CqYJ8RxY" width="200" />

## Prueba 3:
Esta prueba es distinta a las demás, ya que las otras ingresaban datos en Elasticsearch para que los componentes del proyecto hicieran su trabajo de manera automatizada, pero esta prueba considera ambas pruebas, ya que pone en práctica los elementos de observabilidad dentro del proyecto.
Como primer instancia, ingresamos desde Lens en el pod cuyo nombre contenga la palabra “Prometheus” y seleccionamos su puerto, el método de ingreso a jobs ya se indicó en las instrucciones de ejecución del proyecto.

<img src="https://lh7-us.googleusercontent.com/GtO8zrKLWnx0_9h3QRM_kiTEsxAEOS7ov4UkoKB40s_-1ZOCRlVXCQDF9PkWOOPz6lOfsBm9potD_PyfNNTiICI6hauQMnmkA--AfYaGBChL4e0bS6xlgX4aqOGXCIn5XskqFMUkMsGU6QQoxp6vFNo" width="700" />

Una vez dentro, solo seleccionamos el menú de Prometheus y buscamos la métrica a consultar, en este caso se selecciona una de Elasticpublisher.

<img src="https://lh7-us.googleusercontent.com/eOFnCwfUUx6ZQUp581rz2ayfKZipB3ldOAywKThVC6IRk7ut_i7vODZW41SNhw5wuMNRmYO5XtORhDMMTCglbyv2i49JpYGEqiASYbYAPOcwfRe0dVTdNedLeq4dvKsS_2TIZo3CxVJhDBGNq4qjKaQ" width="700" />

<img src="https://lh7-us.googleusercontent.com/UIla9CzK2Rbo0BfQDgjlH4q62LVjTUF_M2l2vHcIKgLgfj1SaA2IRYiU3vaWrjaGwrN3VtzHtoR21sInjfk3vVGHWgPFY5fM7F3aig5KmI0_m4z_CK3xce9LbVBmh16H0UmPyvhPijIIIhyxFDY0k40" width="700" />

<img src="https://lh7-us.googleusercontent.com/4EF1ZplD6kT5YIlsk8QJqz3ESbUEoBKZwhEIH9AruiYCfSVaV_N8HLTHfzdbWkKqy1GmdbR1hbhcCDhOfLP5KAjID8v3v7MezWZigAF8hfpgmr0v_aZIuYnXfkEgaj3JgfDmqQuF7Hasg43D09oOL88" width="700" />

<img src="https://lh7-us.googleusercontent.com/oSW-LrScAwUX-RvCxr_sEkZ1zUW33AaE8Op7eRrDJyx_sS0rAEUdPVZ4i6Q1Y3RveT73jVUc49gcwvobnBMYnR7sv3u1AFK-K5aqEv24g33lGvmJNQI6O0yKmmmKVfNNZSMEc0X5hCufPm4OUc5GiSM" width="700" />

Este es el proceso dentro de Prometheus, ahora podemos consultarlo desde Grafana. Una vez dentro seleccionamos la misma métrica que consultamos desde Prometheus, con la diferencia que podemos seleccionar la forma en la cual observar la gráfica, como se indica en el círculo rojo.

<img src="https://lh7-us.googleusercontent.com/Pu7O1WwR4C83exM-dLQFIJlQhFdJlXO8YPSbzEWSYbnRUV-IIS8w7xYnezH29R7dmO3eGS1WypByW0AMS-kswEuJLLOuLILd8pmcBV2pwXvHYpjINt9Z3_CiF9hDJvdfCBQP8G-1kbnZ-7C0Nzj8c7s" width="700" />

<img src="https://lh7-us.googleusercontent.com/fLZwSoxgnud9AU6UrUmMMjnS2zrtgZLJ53Qy-X9m-ftYB5uTZ6EsJUiVaaDi_hdN4WPCkONh4QSlyfIVhLMr35uDxpxVQg19P2lH3UCPKZ5Sc4g8Mi35BlAie6UFZO7kLFi0J7ts0K9avkVgcYYzCOY" width="700" />

<img src="https://lh7-us.googleusercontent.com/IXIpNr5-LMUiFSRxbSudQAktyP0plbk3xz-yxAaVvmyGMhZaUq73fsqJlBskhZ7etsrEseGUUp-W7kZEgiVlvibS_UojLhwQWoCAzZVBm9YVF4JHUBWfLeAH-mIesgVUSgpNWWImV2MBBiZCOGCVrNc" width="700" />

# Resultados pruebas unitarias

## Orchestator

Se decidió hacer esta prueba con la función que genera la cantidad de grupos que procesará el sistema, como parámetros se le pasa la cantidad de archivos y el tamaño del grupo. Los casos en los que falla esta prueba es en caso de que se le pase como parámetros datos que sean de un tipo distinto a int, o que el tamaño de los grupos sea 0.

Para la primera prueba el total de archivos será 24 y el tamaño del grupo 8

<img src="https://lh7-us.googleusercontent.com/5yUwRRIsGjM24KVAmZ3fgZnGD11oqm1uP_aAei_Og1jskgRhygf1fsAFRY9seyx_f4plLXEai5c5c7YS_GLCJfeqDz3MEg-E7oAKKY6L05SJgDJBwDJ421zF0FAGgGlYf2VxaqNg-lcBM5UVGNqMNok" width="300" />

Para la segunda prueba el total de archivos será 304 y el tamaño del grupo 3

<img src="https://lh7-us.googleusercontent.com/jWckut8DePLK7sfJvF1h454Z_xwGUnR1MU-X6wpQCTsgYSjKhmk_3lJ-9w55wJCsWLPdXq0oHu-NKlzSsMTMleG9qB8FWPr7L_40E3SKjxuKpdtI8bL5B8V17Jd15_dgPBrTyhvitqTRilFJUSeIVkA" width="300" />

Para la tercera prueba el total de archivos será 304 y el tamaño del grupo 0

<img src="https://lh7-us.googleusercontent.com/nx4sro28m9cu9VJR46FV9ThL5mXG1dG9ushCeEha0EXf_V_CUo-K9hHihSgr5eZlxPLPJzin-rWSbw_5iJSGPFOOfH_mtU9fRelSHUX94Uz0nFl7iodMwKbTg5bl-LFgS_KFYoA9U2s6_nrkokfjaPk" width="300" />

Para la cuarta prueba el total de archivos será 304 y el tamaño del grupo "3"

<img src="https://lh7-us.googleusercontent.com/5M4sMhqnArmKhPMthqyx9sw5qvN8v5c7CJ_C8nr8PcjB9riq5vU8L1IiU-MUI6sld4G4SUh6JwSH8p1v1AjWePvXGWa0eNQXrlp3nVVbieQt4E7VGNHsHDxsCJ-WbPFuTT-ZdmDPIr49Z8rK0pMU77Q" width="300" />

## MySQLConnector

Se decidió hacer esta prueba con la función que obtiene el valor de la transformación en la que se debe buscar la destination_queue en la que publicará los mensajes para MySQLProcessor. Esta prueba recibe como parámetro una expresión que tiene la siguiente estructura "%{transform->transformation->nombre}%", el valor que retorna la función debe ser la expresión dividida en una lista donde se encuentre el valor nombre, en caso de cambiar -> por otro elemento, fallará el test.

Para la primera prueba la expresión es "%{transform->transformation->add_car}%"

<img src="https://lh7-us.googleusercontent.com/DuGVlOzsjCa5b8XtWzsnUjFVeqm74Xov2tnzM5-8gaDopgNpLsT3CwHuifnClqz8DhwGWIjpOMgOo6q9E13VPIZoNr7m_gz9YOBRBrHBYN4mC4Wr5T4d-3h6i0xZu4EaSoG8lZSXEqwGFp1WSu9Zz8g" width="300" />

Para la segunda prueba la expresión es "%{transform->transformation->regex}%"

<img src="https://lh7-us.googleusercontent.com/3614S8RAy9TzXke9roX1UnOPnbp7ablgk1t4D8nIg25JZgEmxTHYIeYwqXU4hvJqdjGoxC9jeNax36vE0ZpeRul2MYPGL92386mR1Kr0WaDykbv9-T2Lfow8-TGbQDUAMP6bGGihVYsAAf955iPIWNU" width="300" />

Para la tercera prueba la expresión es "%{transform,transformation,regex}%"

<img src="https://lh7-us.googleusercontent.com/MArZNAfF8n7B4R1pxnHRUV4R1BqFPlGC2_hTwn2HKokA7Zne9aG31nilGuBB6AxCqbqH2oUZfQbSL1g7DwHUQOY5A8OU3TsAmVHeIHrUQTb-RjR8sr4mWlojv7l5kEepfstXN-Hg30fW3NmK1mfUiMg" width="300" />

## MySQLProcessor

Se decidió hacer esta prueba con la función que obtiene los valores que se usarán para hacer el query que pedirá los datos a MariaDB. Esta prueba recibe como parámetro una expresión que tiene la siguiente estructura "SELECT %{field_description}% FROM %{table}% WHERE %{field_owner}% = %{doc_field}%", retorna una lista con todos los valores que se encuentran entre %{}%, falla si la expresión no tiene ningún valor entre %{}%.

Para la primera prueba la expresión es "SELECT %{field_description}% FROM %{table}% WHERE %{field_owner}% = %{doc_field}%"

<img src="https://lh7-us.googleusercontent.com/uGeHC28QvSx0jDfT1AOLJDFW0Yh8M8rpQ43_3Y9f6r4EniiocSppv0gti5xlimwVFkvlNfjXxu8uShkdxvfAYJGoALMuSrIW_MU6GZ0qd5E_S3_zyoX5xncmzkVP0zJNMy9LCC95o8tCtLVWoF2GcT4" width="300" />

Para la segunda prueba la expresión es "SELECT %{description}% FROM %{car}% WHERE %{owner}% = %{doc}%"

<img src="https://lh7-us.googleusercontent.com/ewnt2koXKJFOY_Ag9Zqn5qW1H3xeGrLlbfS7mKMY-_YFSkhYHgrnG7sRDn4MfNenRNyeYVtzdSC8ECn-Ue-4SeZFjrTbaRK7OS9tPL7-WNfDmd44F8_PvLWXZdoxCtJXnM7tRPri55oFPiaHbl4veuc" width="300" />

Para la tercera prueba la expresión es "SELECT description FROM car WHERE owner = doc"

<img src="https://lh7-us.googleusercontent.com/VbmuW4IplWtaytvKQZfKVnTFjtJfaGgX5t5IN8sl4_BNyLbWIBb08cgQrbNY9QZsJT8WqDqqJoQmJ94aOTrsWby8A4ZN9Lnwxro5HsL3XQVzeeqLODNr25XWWQiUNZozqXPAIcS_x-RK6SxfYINHCF4" width="300" />

## RegexProcessor

Se decidió hacer esta prueba con la función que procesa la expresión de regex y agrega los valores obtenidos a los documentos que recibe, retorna los documentos con sus nuevos valores, los cuales posteriormente serán actualizados en ElasticSearch por otra función, esta función recibe como parámetros un grupo de documentos que contiene varios json con información, la expresión de regex, el campo del json en el que se aplicará dicha expresión, el match de la expresión de regex, el nuevo campo a agregar. Dará error en caso de que alguno de los valores que no sean el último o primero sea erróneo.

Para la primera prueba se tienen los siguientes valores:

Documentos: [{

"cedu1a":"206150538",

"nombre":"Nereo Campos",

"id":"658",

"provincia":"Cartago",

"canton":"Cartago",

"description": "Toyota Corollacross BWC-166,Blanco Perlado"

},

{

"cedu1a":"369570589",

"nombre":"Juan Perez",

"id":"589", "provincia":"Alajuela", "canton":"Alajuela",

"description":"Honda CRV HUJ-987,Dorado"}]

Expresión regex: '([a-zA-z]{3}-[0-9]{3})'

Campo donde se aplica la expresión: "description"

Match: '1'

Nuevo campo:  "placa"

<img src="https://lh7-us.googleusercontent.com/cSky2DOBa-VVeoT-oo-dIh7oiOGWyQNjcSCrrO4q3HOOWBy3koy-revYLmfUitqOtNto5I9LZA2eKPrw2IImAPMwzVbzABFL-gVWNpne1ke-Mw6_l9oORA1pGwA9aYqHt_ZmMBorhT6PJ1wdJ6RDi2w" width="700" />

En la segunda prueba se utilizan los mismos datos que la primera pero se cambia la expresión de regex por la siguiente '([0-9]{3})'

<img src="https://lh7-us.googleusercontent.com/6CEJtESVJ4UtxZV3WWQHzII_4VZUym2rePTRzZldO6uD4tIPhWoKJcvINAbp52WYRFNTQdwgQEH7ws8MCFYQlYEBYMUfjle0ol0RqSW_LrBldh_nWTvMXHWunVxabeHwpTwHUybhn3tV2_26i_fNPUk" width="700" />

En la tercera prueba se utilizan los mismos datos que la primera pero se cambia el campo donde se aplica la expresión por "id"

<img src="https://lh7-us.googleusercontent.com/CJuusrDvT-t_3huLY10t6xswXFs1FBorcg68HtKGR9T-5ZEIt_zEVHIk28Q8Fh_wOi0e5chaxTipIqfXH82gDzYREVJqdTFEZcSsZbLjlwsJ8At2g8cMqEQ3LMACWwlP1iA2_g64yT4w383TeJN48yE" width="300" />

En la cuarta prueba se utilizan los mismos datos que la primera pero se cambia el match por '2'

<img src="https://lh7-us.googleusercontent.com/1oEc6aDxemdcT8jrHY0gNl400p1V9bxInudWNYrCNAAVFrgQ02EmBDLYTOJYlGtZG7pLEWDh2nQzFmIGaK2e_JxqK_oiwoXb1AuKEK2O5qd-C4Uw9tgbVK-1XqXeJVof2vXTd6uoPcTd5bylxil1NcM" width="300" />

En la quinta prueba se utilizan los mismos datos que la primera pero en los documentos se remueve el campo "description" de los json que contiene

<img src="https://lh7-us.googleusercontent.com/h08ftQA2LywrjCX9BjmQkK6enfdcTI5C6QRjMEiIPRC9a_Z__6P4AV2m4mxSR8Y35VY4tAqU7KddQnst9Ey4mzg15WafaGYkdt-iCbAeIdFNuG0n1GJ7HWBhfjhWE6o9P80deriGkrA0pzSWvNGIwTY" width="300" />

En la sexta prueba se utilizan los mismos datos que la primera pero el nuevo campo es "importante"

<img src="https://lh7-us.googleusercontent.com/lYAWq3p6eUs898NK0YsWtZNAJ9_Oa5DoW-OlPwXEVq1Yk_qnmCimYoUBsWXoo3lTz2rmAYlrfvf4x6NBP2399XU3ZZ_oPpi1XndTsbjQHOrwNHTDF1Aqpugw20fCeCD3U208u4fmdtPXle3df3EilZw" width="700" />

## ElasticSearchPublisher

En este caso no se pudieron hacer pruebas unitarias debido a que todas las funcionalidades de ElasticSearchPublisher dependen de una conexión con ElasticSearh, la cual no se logra dentro de la creación de una imagen.

# Recomendaciones y conclusiones (10)
## Recomendaciones
1.  Se recomienda utilizar un entorno de desarrollo como Visual Studio Code, ya que es práctico y permitirá ejecutar de manera sencilla cada una de las partes del programa.
    
2.  Debe seguir los pasos indicados en el método de ejecución del programa, ya que realizarlos en otro orden puede ocasionar que ciertos elementos o el proyecto como tal no funcione.
    
3.  La versión de python debe ser superior a la 3.10 debido a que posee un proceder distinto en diferentes instancias del código, esto principalmente si desea crear las imágenes usted mismo.
    
4.  En caso de realizar modificaciones variadas, como agregar o quitar print para un pod y observarlo en el logs de Lens, debe ejecutar el app.py utilizando comandos de docker. En este caso, se recomienda limpiar el Dockerhub en línea, ya que en ocasiones daba error al crear imágenes y la solución que se encontró fue limpiarlo.
    
5.  Si desea ejecutar el proyecto de manera local, debe considerar sustituir las variables que hacen conexiones. En este caso, se utilizan NodePort que son diferentes para cada pod, así que debe buscar dentro del Service en Lens el de cada pod, además considere que cada que hace una instalación nueva usando Helm, estos puertos pueden variar.
    
6.  Sobre temas de rendimiento, se estableció el cpu de 1 y el límite en 2, se recomienda mantener en ese margen o aumentarlo, pero si se disminuye hay posibilidades de problemas de rendimiento al ejecutar el proyecto.

<img src="https://lh7-us.googleusercontent.com/B7-A3tZ9jJ8n0wvjLfSgpWIu-Acc4Y_oyVYSdCuJOz3W49Z6l-XeL2C27v70sFxcyntSYssprQwD5nQKnPmU0JuSym2EMI_VTtlK4Fux8eufd3OkEingmmjg7EaqjdaLCbwbQJQH0jivIPmLDV9fua4" width="400" />

7.  En caso de desinstalar el application se recomienda borrar los elementos del índice jobs y groups, esto porque puede presentar errores ya que pueden quedar valores intermedios de la anterior ejecución. Los comandos para ello, se encuentran dentro del proyecto en el archivo comandosElastic.txt.
    
8.  En la carpeta dashboard dentro del proyecto, al querer ejecutar alguno de los ejemplos dentro del Grafana, van a presentar un error de ejecución, esto se debe a que cada archivo JSON que genera el Grafana contiene un id especial por cada inicio de sesión, así que se recomienda sustituir el id de cada JSON de ejemplo por el suyo y así pueda consultar los ejemplos.
    
9.  Si consulta el Prometheus, puede en ocasiones no observar algunas métricas en específico, esto ocurre principalmente a la hora de instalar el application o el observability, dicho problema ocurre porque aún el proceso no ha llegado a Prometheus, por lo que se recomienda que, si ocurre dicho problema, se actualice la página pasados unos 30 segundos para así ver todas las métricas.
    
10.  Si desinstala el observability debe considerar que al ejecutarlo nuevamente y abrir el Grafana, podrá observar que no tendrá el dashboard aún teniendo la conexión a Prometheus. El problema que ocurre es que se desvincula el service, por lo que deberá introducir el service nuevamente dentro del Grafana para así tener nuevamente el dashboard.
## Conclusiones

Para una parte de las conclusiones, se hará uso de 5 dashboards de Grafana, estos se ubican dentro del proyecto, en el apartado de dashboards.

 <img src="https://lh7-us.googleusercontent.com/dEUu01hzdRUBCmLY6Tk4B0Di8aEe0g-9_xiQHrcZRen-5UYNQmNVkBN4JmsvNR59T6t6KUtidTiUAtBZ73G09N_Jc_IaOob2M-WEEkN-sEHglPscfargzYrpCvl7_JoGQpbuVUhHaLJhotkcIppLZFI" width="700" />

1.  avg_groups_procesed: A continuación, se muestran las gráficas extraídas de los diferentes elementos del proyecto, en este caso, se ordenarán con las que cuesta entenderlas y se terminará con la más sencilla de entender.
    
<img src="https://lh7-us.googleusercontent.com/FparT7dtHYhdge2Cz9GwoxhXVuKDjIYb-IX9MIRik7reYLdV6p7c5BOxt7Xfp61_AT-J8jXmXtKXVktiBHFvLdpS1znOdrFkhdT4cyUCr0VSvV4WNh7rBgLMzpWdZik71t5hM4vT3KTBjX2d35xlgOU" width="700" />

<img src="https://lh7-us.googleusercontent.com/rlspqskRY8mqqMcOfx4_at36RvMhpHyY2jAZiqlSnm-10ZV0wupdhcdUgx3wi2dEUFgsUzdCjJvf-uIpywFn9N4Dvhjk7N8N4Utew-HzZXLYKfjme0WiNMdBWVpB7uQUaSXlCi-yKAFImBbTp61BHK4" width="700" />

<img src="https://lh7-us.googleusercontent.com/RsrivhW5Cp39pusi80GZGtxE4iCM6BgutuK6B85q2RmvZfvyY62jp0PDz-N2NytnY_6rKxSYseIFULJO0JSFEC9HOdC1AL2OcFDv6x4GpF4_BkQc0oFMYFQnnyVbJF3vKC8HVOKZEe95z1-lg76ub0w" width="700" />

<img src="https://lh7-us.googleusercontent.com/PvZkiBXXRWjojf9CgJvDQXUeUU9-SAifjngb-r6FudhvgGgSdVivdvO2m8o19qOCYFPzEgDfNE82YnCgePUpgEwTp1Kw9_JyBhY8IsTX2g7txJRy68WBCRG4sNepGt_DzI6LTJOzVcJkneGR4g3VabQ" width="700" />

<img src="https://lh7-us.googleusercontent.com/8g3rtX5TrL77RAVW59VNAIquBLbQKVFW0rR68nCnQ3XYY6JsbHwoWa6bvM8noUp6OdS52enxmryQmvUDd3fGX1gYijxlPuQthZ_h-LYPY0pqb6tkkAkDzlHaDua0FGKeKfrTvxWM7sRC_1Hb1G6NWcw" width="700" />

La última gráfica es más sencilla de entender, debido a que da una imagen y los datos numéricos lo cual hace evidente el proceder de los datos. Gracias a las gráficas es posible determinar cómo se comportan los datos en el índice groups dentro del proyecto, como se logra observar ElasticPublisher maneja, en promedio, la mayor cantidad de datos procesados dentro del proyecto gracias a los datos numéricos y a nivel gráfico la diferencia se denota en el gráfico pastel. En el historigrama notamos que MySQLConnector también tiene un accionar grande en el procesamiento de los datos, incluso superando a ElasticPublisher, cosa que no muestran los demás gráficos. En conclusión, el proceso que más trabajo hace sobre los datos es el Elasticsearch, mientras que otros procesos como el MySQLConnector trabajan en datos, pero estos datos no necesariamente son los mismos en los que trabajan los demás componentes.

2.  cpu:
 <img src="https://lh7-us.googleusercontent.com/SXCrtGzwToguO4nXV7FM-vRl5brYdx4840FI0ySpgT_oO5w_hZAuNSlEAv9J4bf4qsQyNpVAKG112v8o8s9h5v2PNVlfe1TE5wYxxc5N1rJM_FtnCN3UTIiKAPHOQJF4qaGmmjdLaA86Qibm_947ziw" width="700" />

 <img src="https://lh7-us.googleusercontent.com/IUto-iZKAUnKpQDh-quKpLM0O7natjHPNQtlmSJOL4pLBhGLk3Mz23e6Y5JEzPpraLp5a222rXLi8Scw0y_gnLK2dclNcE9O-7XX2MPRLO1RTknizr6rXM0yjb4KUJKialsiozxLvrpgXyb39vRvju0" width="700" />

 <img src="https://lh7-us.googleusercontent.com/6LK4oiOoN8KRfFnHcGiJWigqVpXvzSgBSRy6i1zwJDgIhqo30pWoHaKB4vaWQyefwpDjvwnzWnIwTdGcxHN7vBrxymRWIHci5twEwx1JNerkDG2kjY9WDXAsrye-chE5YfRPj_rDJvkRSc7YP5D-2hU" width="700" />

 <img src="https://lh7-us.googleusercontent.com/Ba5toKDi8ZMFZO82D4x_rCE39llJAtezGsc6LJ5YPV58uAmqgmB4c6qngxwXjsDD6sag8XosRKGt4fWyFzHu9Cj46O-6obx5nXTYieQQ0mZeLvaHBIvUJiBtcDnkd9Y6p6JTDwxaEXxGk4z1-SQx5a0" width="700" />

 <img src="https://lh7-us.googleusercontent.com/SKxOZ7s9Ykw9lhRLOkTm71Li_xlwnTu2nstrSeHPg3I4ryifD8QItaNuMR8MWo9mPV7tvFbX0UZ6AFTqsHDm145wONyMmIhJuZ_ciqkTyFlLhSkEToz7ZM4Kobrco9Pg5QrYZwdDHDUGiNGHPp5nPEg" width="700" />

En el proceso anterior se nota que en comparación a MariaDB, ElasticPublisher requiere de un mayor uso del CPU, esto es evidente ya que debe realizar creaciones, inserciones y eliminaciones, mientras que MariaDB únicamente realiza consultas y en cierto momento inclusiones. En conclusión, debido a la gran cantidad de procesos que conlleva ElasticSearch internamente, se logra evidenciar la cantidad de CPU que requiere, además que deja en evidencia que sería malo reducir el CPU a utilizar ya que podría ocasionar problemas.

3.  data_processing:

 <img src="https://lh7-us.googleusercontent.com/sZYDKLGzc0Y4u76ehThqTluEAXd7Xa1_bAE52HIYdpaeGVbOYHGda5JTHnd0NjMEQ3cy3b9Ln3QKQGDj6J_r38YC8Wnk8ZqacScxclC5p15crHG26eK6ewCihGcYyO-TuNbCHQP2cKWjrrc67zwL_Dg" width="700" />

 <img src="https://lh7-us.googleusercontent.com/oEXoO1gGJ-hQctWRYuL7ypNb_uc8x0YBHkcRvnj9TkWwOdBl30QzygKfVVRSd7HIXKUWMUPG2OLphaQ0Ydmd5zA6KI_jgwT_FS6Rs9h1ugu3buEaXdQy-vnZNz2-_wvbzEBHSFv-CVyAfjTg4OZLSrQ" width="700" />

 <img src="https://lh7-us.googleusercontent.com/ZKXtFfQ4mtP6jW3BLmHRYxPbFbANYa0umSl136ONR3tN8cn0kkOkXWEBrvhSJXGvvEc52_9CScIMqBNbtTRYboi9q0V2PZ5DfYJrqVp_YPxDGbRc04yvoAw0AHB3cKEr9zlEHd8ZrdBXsgFk-GryTq0" width="700" />
 
 <img src="https://lh7-us.googleusercontent.com/MMJuNxRQvrXQAoXkmbSt7MT1UIaugoj9ROLVoEwEPKm9Y5hUO3MiKrtvnhl2N4XloOKwvTchErk38d3SV3Jxek9jx94IOaYD9-a5GGtZ3S8p20WT_z68xAf5maSVe8MsH60HUXZThOxQnNwX4sdQhxs" width="700" />

 <img src="https://lh7-us.googleusercontent.com/1xlHZDESORJHtK2ReVO_AEya4ddCqzhuMwlTxCFpBBD-rDQYHmcsQ_Quys4kxsbB3LY6V53mS-RfoOpb5OcGy__fgx5u5Eq-ZPkCDut4xT1NU8iynSExMsuDy5VJmLg_ihs8jTPsuMhdesBleJjrU84" width="700" />

Las gráficas anteriores realizan comparaciones de diferentes componentes del proyecto, en este caso hay muchas colas de rabbit, en las cuales podemos ver su proceder con los datos. La cola que más datos procesa es la de “ready” y existen algunas otras que se usaron para otras pruebas. En conclusión, las colas son las que realizan más procesos en el programa, por ello requieren más recursos.

4.  groups_processed_total:

 <img src="https://lh7-us.googleusercontent.com/CuvM8bqSa-MYwJj5fLw27J3G19tvDdSkcfb96GcH5hU1ybjrkjF-XDxi9dJRDO-MXgLdO99GKh01GcAeA-ibmZzot0gh00JHA7Q1-uooefkmeI7g0NW0nepGqM0Bo2iNq3So-G9C4RJHnrjLm6xU8oA" width="700" />

 <img src="https://lh7-us.googleusercontent.com/AWuvLiJem7fSp29ZnwIwlU4Zq8ju19LRolDAYnQy77rknISHDgIR2qPdOoADPeFlvlEEWNRtw7XLMjSFDmzpo9752RKJrRBSqti5ZO3VQb7Q-RM8EvMloWniJs47tQVdWlp_17gYAH3ayj0mE7S6jgE" width="700" />

 <img src="https://lh7-us.googleusercontent.com/bAarkohh86gJjQTUlsB0P56C_CDgnLcV9wqTSalXc3MT0KebiP96VM1xLdUOMM6YqU9TaJfJ5SRSzJfc_m7lIX_VpUXrDgbzMfZTGVTUn4YZGUbIzBCENo_YoQ7DiaWAZ-7fQLvpVxp_1awQ7hc_B_Y" width="700" />

 <img src="https://lh7-us.googleusercontent.com/GV_6W-o2Bt97Y0BX1I4DYcgockqmrnghAFfKiysdWj3ojyAZTbjxKtUoXE4K6n6j8rZ07xCsZ_dt5QaBcRNNoGWCmlg28GzU8_DH6ETXCJzsuEeXEsGiO76QFZhzoKUHXBiQdpQJ7upKr42eA4LtjOg" width="700" />

 <img src="https://lh7-us.googleusercontent.com/Wql5r0f4u-TeBTaDkosrtMO-PbkWUeKd27SbNsVvduymSOfNQYVAUqCdI2IwkLq7f3AjXM1cGsuJJUobxDkhf2xla0vBE1a2madDAYMHfYLZCCCbPi_QMbHefgmsKRpmJDoD_uZlEsJgDGPAYNyJSYE" width="700" />

Las gráficas anteriores evidencian los datos totales procesados en el índice groups, en dicho proceso observamos que los demás elementos procesan la misma cantidad de información en la mayoría de casos. En conclusión, los diversos elementos del proyecto realizan operaciones diferentes, pero los datos procesados al final resultan ser los mismos con ligeros cambios.

5.  total_processing_time_seconds:

 <img src="https://lh7-us.googleusercontent.com/4mw_Drc6C1VqczxGyQOWb1H9HzFotdENCQEiO37eD4HSRF73-g-Bb_KJm5HHvBonExZjadCpvM_aLHW5pv-Nfuu2O5yeZcHb-MU5hwEt6-t9pzGoaLsJ3EKeXLySWpxE7aKbEbLi3lPYoPq9bQsfMmM" width="700" />

 <img src="https://lh7-us.googleusercontent.com/CR0oz2hc-2vwiWwMYn9k12s8OoYDUz9o4qxDgXw_Oo4NKt6bm83jjMkLHH3hCDrPQXHEyDbnHElmuSLWXVQs-KqA22LS1ZDx_HWuAtvgoyOh3QIp9a6kNU7nS9DIXrUgf9KOt2HyWpyc3x8_P7VHY2Y" width="700" />

 <img src="https://lh7-us.googleusercontent.com/wrKeM8RabrHprPAnSK0m9YaOABHjnWgeaO36-Oma2Q8srukypiRPGukVE-zDZPjonNYEbCLAP39y2QeusAQS5EfiTfFpu-Nk8VPOdPbqdaPmRUj9x-EIBdFp-TCO4kOb97Pn9taX3SBf059Cu-vDsfQ" width="700" />

 <img src="https://lh7-us.googleusercontent.com/5U3OL0bMiWBWBlkGfSoD5cFkHLmaCuj4UrSMWNcgcsOdUvGU0_01eg7v0awkLIoWo2PFzQblL8QudcQYuZc81khE-a7ceFY-y37le8X4XYir7iBtZJFJCp9KBK8s5w-54Y8n_9OUT2K4Cf80a2Ys_4w" width="700" />

 <img src="https://lh7-us.googleusercontent.com/OfOw55j2fDX_22x61C6W6IJYvugWr86kPjBMr4qImJIjTgDyv96JWXHK0XUHsMT7hjQpU9P_lK46T3aR3wF6Aou1DEUnVunXwxgXrAhJ6J4vSn7Z8mtRUYAGi3IWhUPs2vOV-kwJ0NKLSAjUeFW917w" width="700" />

Con las gráficas anteriores

6.  Ahora, una vez vistos algunos ejemplos de gráficas que proporciona Grafana, la gráfica que más sirve a nivel visual es la de pastel, ya que hay unas que muestran datos confusos, además que Grafana implementa métodos para acercar y leer las gráficas, pero el detalle que distingue a la de pastel sobre los demás es que presionar un dato muestra información, en comparación a las otras gráficas.
    
7.  Un detalle interesante que nos dejó el proyecto, fue que el manejo de las colas de Rabbit, esto porque en ocasiones su manejo al intentar cambiar a otra resultaba complicado, por lo que se debía de realizar una doble conexión.
    
8.  Las variables globales no son recomendables para utilizar en los programas, pero en el proyecto logramos encontrar una utilidad, y era que nos permitía guardar valores de uso constante que evitaban un mayor consumo de recursos computacionales.
    
9.  Los ciclos en ocasiones pueden resultar malos al utilizarlos sin una condición que indique su fin, pero en el proyecto pudimos hallar un método que nos permitía utilizarlos sin un método de salida el cual consistía en la espera de información en servicios como las colas de Rabbit o incluso verificar conexiones.
    
10.  Pudimos observar que es importante tomar un tiempo para que se complete un proceso, por ello se implementaron Try Catch que repitieran el proceso de una función con el fin de garantizar que procesos de información se realicen de manera correcta ya que en ocasiones los datos se tardaban en actualizar o insertar y eso ocasionaba problemas en otros componentes.

# Referencias
Docker. “Get Started | Docker”. Docker. Accedido el 10 de abril de 2024. [En línea]. Disponible: [https://www.docker.com/get-started/](https://www.docker.com/get-started/)

Lens. “Lens | The Kubernetes IDE”. Lens | The Kubernetes IDE. Accedido el 10 de abril de 2024. [En línea]. Disponible: [https://k8slens.dev/](https://k8slens.dev/)

Python. “Download Python”. Python.org. Accedido el 10 de abril de 2024. [En línea]. Disponible: [https://www.python.org/downloads/](https://www.python.org/downloads/)

Helm. “Installing Helm”. Helm. Accedido el 10 de abril de 2024. [En línea]. Disponible: [https://helm.sh/docs/intro/install/](https://helm.sh/docs/intro/install/)

DevOps Made Easy. Install Helm On Windows. (24 de octubre de 2022). Accedido el 10 de abril de 2024. [Video en línea]. Disponible: [https://www.youtube.com/watch?v=ZKAlKoqlWac](https://www.youtube.com/watch?v=ZKAlKoqlWac)

mattfarina. “Releases · helm/helm”. GitHub. Accedido el 10 de abril de 2024. [En línea]. Disponible: [https://github.com/helm/helm/releases](https://github.com/helm/helm/releases)

WinRAR. “Descargar WinRAR - Descarga gratuita recomendada”. Soporte WinRAR - Sitio oficial WinRAR en español. Accedido el 1 de abril de 2024. [En línea]. Disponible: [https://www.winrar.es/descargas](https://www.winrar.es/descargas)
