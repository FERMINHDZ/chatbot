"""Genera data/corpus_upq.csv (columnas: texto, intencion, respuesta).

Las respuestas se basan en informacion publica de la UPQ (https://www.upq.mx).
Antes de entregar, verifica/actualiza cada respuesta contra el sitio oficial.
"""
import csv, os

R = {
"inicio_ciclo": "El ciclo escolar de la UPQ, 1°,4°,7° y 10° cuatrimestre inician la primer semana de Septiembre. 2°, 5° y 8° cuatrimestre inician la primer semana de Enero. 3°, 6° y 9° cuatrimestre inician la primer semana de Mayo. Para fechas exactas consulta el calendario oficial en https://www.upq.mx",
"ubicacion": "La Universidad Politécnica de Querétaro (UPQ) se encuentra en Carretera Estatal 420 s/n, Colonia El Rosario, C.P. 76240, en el municipio de El Marqués, Querétaro.",
"contacto": "Puedes comunicarte al conmutador de la UPQ: (442) 101 9000. Más datos de contacto por área en el sitio oficial: https://www.upq.mx",
"oferta_educativa": "La UPQ ofrece ingenierías, licenciaturas y maestrías. Entre sus programas se encuentran Ingeniería Mecatrónica, Ingeniería en Sistemas Computacionales, Ingeniería en Tecnología Automotriz y la Licenciatura en Negocios Internacionales. Consulta la oferta vigente en https://www.upq.mx",
"ingenierias": "La UPQ cuenta con cinco ingenierías; entre ellas Ingeniería Mecatrónica, Ingeniería en Sistemas Computacionales e Ingeniería en Tecnología Automotriz. Revisa el listado completo y los planes de estudio en https://www.upq.mx",
"licenciaturas": "La UPQ imparte licenciaturas, por ejemplo la Licenciatura en Negocios Internacionales. Consulta el listado completo y los planes de estudio vigentes en https://www.upq.mx",
"posgrados": "La UPQ ha ofrecido programas de maestría para egresados y profesionistas. Consulta qué posgrados están abiertos, sus requisitos y fechas en https://www.upq.mx",
"admision": "El proceso de admisión se publica mediante una convocatoria oficial con fechas, requisitos, registro y resultados. Consúltala en https://www.upq.mx o llama al (442) 101 9000.",
"becas": "La UPQ ofrece becas de excelencia y de manutención. Más información en https://www.upq.mx",
"tramites_escolares": "Los trámites escolares (inscripción, reinscripción, constancias, credencial, kárdex y similares) se atienden en el área de servicios escolares. Revisa los requisitos y fechas vigentes en https://www.upq.mx o llama al (442) 101 9000.",
"vinculacion_industria": "La UPQ tiene fuerte vinculación con la industria, en especial la automotriz y aeroespacial: cuenta con alianzas con el Clúster Automotriz de Querétaro, el Aeroclúster de Querétaro y el Vórtice IT Clúster, y con empresas como Autoliv, ZF, Huawei y Brose. Para prácticas, estadías o bolsa de trabajo pregunta en el área de vinculación.",
"historia_upq": "La UPQ es una universidad pública del estado de Querétaro, conocida como la \"universidad automotriz\" por su relación con ese sector. En 2022 cumplió 16 años de formar profesionales y a esa fecha tenía 4,705 egresados.",
"pase_directo": "En julio de 2026 la UPQ firmó un convenio de pase directo con la Universidad Tecnológica de Corregidora y la Universidad Politécnica de Santa Rosa Jáuregui, para que aspirantes sin lugar por capacidad puedan continuar su formación en esas instituciones sin repetir el proceso. Pide los detalles en https://www.upq.mx",
"titulacion_egresados": "Para titulación, la UPQ realiza ceremonias periódicas; en agosto de 2026 tituló a 838 egresados (486 de ingenierías y 352 de licenciaturas). Consulta los requisitos y opciones de titulación vigentes en https://www.upq.mx",
"saludo": "¡Hola! Soy el asistente virtual de información oficial de la UPQ. Pregúntame por ubicación, carreras, admisión, becas, trámites o contacto.",
"despedida": "¡Hasta luego! Si tienes más dudas sobre la UPQ, aquí estaré.",
"agradecimiento": "¡De nada! ¿Hay algo más de la UPQ en lo que pueda ayudarte?",
"duracion_carreras": "La ingeniería en la UPQ dura 3 años y 4 meses (10 cuatrimestres). Más información en https://www.upq.mx",
}

Q = {
"ubicacion": [
"¿Dónde está la UPQ?","¿Cuál es la dirección de la Universidad Politécnica de Querétaro?","¿Dónde queda la universidad?",
"¿Cómo llego a la UPQ?","dirección de la upq","ubicación de la universidad politécnica","¿En qué municipio se encuentra la UPQ?",
"¿Me puedes decir la dirección exacta de la universidad?","donde se ubica la politecnica de queretaro","¿Cuál es el código postal de la UPQ?",
"¿En qué carretera está la universidad?","¿La UPQ está en El Marqués?","quiero saber dónde queda la UPQ","¿Cuál es el domicilio de la universidad?",
"¿Dónde se localiza el campus de la UPQ?","¿En qué colonia está la UPQ?","pásame la ubicación de la universidad","¿A dónde tengo que ir para llegar a la UPQ?",
"¿Cómo puedo llegar a la politécnica desde Querétaro?","¿En qué parte de Querétaro queda la UPQ?","¿Cuál es la dirección del campus?","donde esta ubicada la upq",
"¿Dónde puedo encontrar la universidad en el mapa?","¿Hacia dónde queda la Universidad Politécnica de Querétaro?"],
"contacto": [
"¿Cuál es el teléfono de la UPQ?","¿Cómo me comunico con la universidad?","número de contacto de la upq","¿Tienen conmutador?",
"¿A qué número puedo llamar para pedir informes?","¿Cuál es la página web oficial de la UPQ?","quiero hablar con alguien de la universidad","¿Cómo contacto a la UPQ?",
"¿Tienen correo electrónico para informes?","dame el teléfono de la politécnica","¿Cuál es el sitio web de la universidad?","¿Dónde puedo pedir más información por teléfono?",
"¿Cuál es el número de la universidad?","¿Cómo puedo comunicarme con la UPQ?","telefono upq","¿Hay un correo de contacto de la universidad?",
"necesito un número para hablar a la upq","¿Cuál es la liga oficial de la universidad?","¿Con quién me comunico para pedir informes generales?","¿Puedo llamar a la universidad? ¿A qué número?",
"¿Me pasas los datos de contacto de la UPQ?","¿Cuál es la URL de la universidad?","¿Dónde puedo contactar a la UPQ?","pagina oficial de la upq"],
"oferta_educativa": [
"¿Qué carreras ofrece la UPQ?","¿Cuál es la oferta educativa de la universidad?","¿Qué puedo estudiar en la Politécnica de Querétaro?","¿Qué programas académicos tienen?",
"¿Qué carreras hay?","lista de carreras de la upq","¿Qué opciones de estudio ofrece la universidad?","¿Cuántas carreras tiene la UPQ?",
"quiero saber qué se puede estudiar en la upq","¿Qué programas educativos manejan?","¿Cuáles son las carreras disponibles?","¿Qué estudios imparte la universidad?",
"¿Qué área de estudio tiene la UPQ?","¿Qué se estudia en la UPQ?","¿Me pueden decir las carreras que tienen?","oferta academica upq",
"¿Qué licenciaturas, ingenierías y maestrías hay en la UPQ?","¿Qué planes de estudio tienen?","¿Cuáles son los programas de la Universidad Politécnica de Querétaro?","¿Qué carrera puedo elegir en la UPQ?",
"¿En qué carreras me puedo inscribir?","cuales son las carreras que ofrecen","¿Qué opciones académicas hay en la universidad?","¿Qué tipo de carreras tiene la UPQ?"],
"ingenierias": [
"¿Qué ingenierías ofrece la UPQ?","¿Tienen ingeniería mecatrónica?","¿Hay ingeniería en sistemas computacionales?","¿Cuántas ingenierías hay en la universidad?",
"¿Tienen ingeniería automotriz?","lista de ingenierías de la upq","¿Qué ingenierías puedo estudiar en la politécnica?","quiero estudiar una ingeniería, ¿cuáles hay?",
"¿La UPQ tiene ingeniería en tecnología automotriz?","¿Qué ingenierías tiene la universidad?","¿Cuáles son las carreras de ingeniería disponibles?","¿Hay ingeniería en software o computación?",
"¿Se puede estudiar mecatrónica en la UPQ?","ingenierias que hay en la upq","¿Qué ingenierías son las más demandadas en la UPQ?","¿Tienen carreras de ingeniería?",
"¿Cuántas ingenierías imparte la UPQ?","¿Qué ingeniería me recomiendan estudiar en la UPQ?","¿La UPQ ofrece ingeniería mecatrónica?","dime las ingenierías disponibles",
"¿Qué ingenierías relacionadas con la industria automotriz hay?","¿Qué carreras de ingeniería tienen?","¿Hay ingenierías en sistemas?","¿Cuáles son las cinco ingenierías de la UPQ?"],
"licenciaturas": [
"¿Qué licenciaturas ofrece la UPQ?","¿Tienen la licenciatura en negocios internacionales?","¿Cuántas licenciaturas hay?","lista de licenciaturas de la universidad",
"¿Qué licenciaturas puedo estudiar en la politécnica?","¿Hay licenciaturas en la UPQ o solo ingenierías?","¿Qué licenciaturas tiene la universidad?","quiero estudiar una licenciatura, ¿cuáles hay?",
"¿Se puede estudiar negocios internacionales en la UPQ?","licenciaturas upq","¿Cuáles son las licenciaturas disponibles?","¿La UPQ imparte licenciaturas?",
"¿Qué licenciaturas son de administración o negocios?","¿Cuántas licenciaturas imparte la UPQ?","¿Tienen carreras que no sean ingeniería?","¿Qué licenciatura me recomiendan?",
"¿Hay licenciatura en negocios?","dime las licenciaturas que tienen","¿Cuáles son las tres licenciaturas de la UPQ?","¿Qué otras licenciaturas ofrecen?",
"¿Existe la licenciatura en comercio internacional?","¿Qué licenciaturas hay en la Politécnica de Querétaro?","¿Me puedes decir las licenciaturas de la universidad?","¿Tienen licenciaturas en el área administrativa?"],
"posgrados": [
"¿Tienen maestrías en la UPQ?","¿Qué posgrados ofrece la universidad?","¿Hay maestría en la Politécnica de Querétaro?","¿Cuántas maestrías hay?",
"quiero estudiar una maestría en la upq","¿Qué maestrías tiene la UPQ?","¿Cuáles son los programas de posgrado?","¿Ofrecen doctorado?",
"¿Cómo puedo entrar a una maestría de la UPQ?","maestrias upq","¿Hay posgrados para ingenieros?","¿Qué requisitos piden para la maestría?",
"¿La UPQ tiene estudios de posgrado?","¿Cuáles son las maestrías que imparte la universidad?","¿Puedo hacer una maestría después de la ingeniería en la UPQ?","¿Cuándo abren convocatoria para maestría?",
"¿Qué maestrías puedo estudiar?","¿Existen especialidades o posgrados en la universidad?","informes sobre posgrados en la upq","¿Dónde veo los programas de maestría?",
"¿Tienen maestría en ingeniería?","¿La UPQ ofrece programas de maestría?","¿Qué estudios de posgrado hay?","¿Hay maestrías para egresados de la UPQ?"],
"admision": [
"¿Cómo me inscribo a la UPQ?","¿Cuáles son los requisitos de admisión?","¿Cuándo es la convocatoria de admisión?","¿Cómo puedo ingresar a la universidad?",
"¿Cómo es el proceso de admisión?","quiero entrar a la upq, ¿qué debo hacer?","¿Hay examen de admisión?","¿Cuándo abren inscripciones para nuevo ingreso?",
"¿Qué documentos necesito para ingresar?","proceso de admision upq","¿Cuál es el costo del examen de admisión?","¿Cómo me registro como aspirante?",
"¿Qué necesito para estudiar en la UPQ?","¿Cuándo salen los resultados de admisión?","¿Qué pasos debo seguir para ser aceptado?","¿Cuándo es el registro de aspirantes?",
"¿Cómo se entra a la Politécnica de Querétaro?","¿Cuál es el proceso para nuevo ingreso?","¿Dónde veo la convocatoria de admisión?","¿Piden promedio mínimo para entrar?",
"¿Hay curso propedéutico para ingresar?","informes de admisión","¿Cómo puedo ser alumno de la UPQ?","¿Cuáles son las fechas de admisión?"],
"becas": [
"¿Hay becas en la UPQ?","¿Cómo solicito una beca?","¿Qué becas ofrece la universidad?","¿Cuándo es la convocatoria de becas?",
"¿Qué apoyos económicos tienen para estudiantes?","¿Cuáles son los requisitos para una beca?","becas upq","¿Hay becas de excelencia académica?",
"¿Puedo obtener una beca si tengo buen promedio?","¿Dónde me informo sobre becas?","¿Hay apoyo económico para estudiar en la UPQ?","¿Cómo aplico a una beca de la universidad?",
"¿Ofrecen becas para alumnos de nuevo ingreso?","¿Qué tipos de becas existen?","¿Hay becas de transporte o manutención?","¿Cuándo abren las becas?",
"quiero una beca, ¿qué hago?","¿La UPQ da becas?","¿Existe algún programa de becas para estudiantes?","¿Cómo puedo pagar menos en la universidad? ¿Hay becas?",
"¿A quién pregunto por las becas?","¿Hay descuentos o becas?","informes sobre becas y apoyos","¿Qué requisitos piden para obtener beca?"],
"tramites_escolares": [
"¿Cómo hago mi reinscripción?","¿Cómo solicito una constancia de estudios?","¿Dónde tramito mi credencial de estudiante?","¿Cómo saco mi kárdex?",
"¿Cuándo es la reinscripción?","¿Qué trámites se hacen en servicios escolares?","¿Cómo pido una constancia con calificaciones?","trámite de credencial upq",
"¿Dónde pido mi historial académico?","¿Cómo doy de baja una materia?","¿Qué necesito para reinscribirme?","¿Cómo solicito mi boleta de calificaciones?",
"¿Cómo obtengo una constancia de estudios?","¿Dónde está servicios escolares?","¿Cómo hago un cambio de carrera?","¿Cómo pido una baja temporal?",
"servicios escolares upq","¿Qué documentos se piden para reinscribirme?","¿Cómo recupero mi credencial si la perdí?","¿Cómo reviso mis calificaciones?",
"¿Dónde hago el pago de la reinscripción?","¿Cómo solicito un documento oficial de la universidad?","¿Cuál es el calendario escolar?","¿Cuándo empiezan y terminan las clases?"],
"vinculacion_industria": [
"¿La UPQ tiene convenios con empresas?","¿Dónde puedo hacer mis prácticas profesionales?","¿Con qué empresas colabora la universidad?","¿Hay estadías en empresas?",
"¿Qué relación tiene la UPQ con la industria automotriz?","¿Tienen bolsa de trabajo?","empresas aliadas de la upq","¿Qué clústeres tienen convenio con la universidad?",
"¿Cómo hago mi estadía profesional?","¿La UPQ trabaja con el Clúster Automotriz?","¿Con qué empresas tiene alianzas la UPQ?","¿Puedo trabajar en una empresa mientras estudio?",
"¿Qué empresas contratan egresados de la UPQ?","¿Hay vinculación con el sector aeroespacial?","¿Cómo consigo prácticas en una empresa?","vinculación upq",
"¿Tienen convenio con Huawei o ZF?","¿Cómo me ayuda la universidad a conseguir empleo?","¿Qué es el área de vinculación?","¿Colaboran con empresas de tecnología?",
"¿La UPQ se relaciona con empresas de Querétaro?","¿Hay oportunidades laborales para los alumnos?","¿Por qué le dicen la universidad automotriz?","¿Tienen alianzas con el Aeroclúster?"],
"historia_upq": [
"¿Cuándo se fundó la UPQ?","¿Cuántos años tiene la universidad?","¿Cuál es la historia de la UPQ?","¿Cuántos egresados tiene la UPQ?",
"¿Quién creó la Universidad Politécnica de Querétaro?","cuéntame sobre la upq","¿Qué es la UPQ?","¿La UPQ es pública o privada?",
"¿Por qué se le conoce como la universidad automotriz?","¿Qué tipo de universidad es la UPQ?","¿Desde cuándo existe la universidad?","¿Cuántos alumnos han egresado de la UPQ?",
"háblame de la universidad politécnica","¿Cuál es la trayectoria de la UPQ?","¿Cuántos estudiantes tiene la universidad?","¿La UPQ es una universidad del gobierno?",
"¿Qué significa UPQ?","¿De qué año es la universidad?","información general de la upq","¿Qué es una universidad politécnica?",
"¿Cuál es el origen de la UPQ?","¿Qué tan grande es la UPQ?","¿Cuántos años lleva formando profesionales?","¿Qué reconocimientos tiene la universidad?"],
"pase_directo": [
"¿Qué es el pase directo?","¿Cómo funciona el convenio de pase directo?","Si no alcanzo lugar en la UPQ, ¿tengo otra opción?","¿Qué pasa si me quedo sin lugar en la universidad?",
"¿La UPQ tiene convenio con la Universidad Tecnológica de Corregidora?","¿Qué es el convenio con Santa Rosa Jáuregui?","pase directo upq","¿Puedo pasar a otra universidad si no me aceptan?",
"¿Qué universidades tienen convenio de pase directo con la UPQ?","¿Qué hago si no hay lugar para mi carrera?","¿Cómo me inscribo por pase directo?","¿Qué es el convenio de la UPQ con la UPSRJ?",
"¿Hay una segunda opción si no quedo en la UPQ?","¿Qué ocurre con los aspirantes sin lugar por capacidad?","¿En qué consiste el pase directo con la UTC?","convenio entre la upq y otras universidades",
"¿Puedo continuar mis estudios en otra politécnica sin repetir el proceso?","¿Si no me dan lugar en la UPQ me pasan a otra universidad?","¿Cuándo se firmó el convenio de pase directo?","¿Cómo se aplica el pase directo a la UTC?",
"¿Qué beneficios tiene el pase directo para aspirantes?","¿El pase directo es automático?","explícame el pase directo","¿Con qué universidades hay convenio de pase directo?"],
"titulacion_egresados": [
"¿Cómo me titulo en la UPQ?","¿Cuáles son las opciones de titulación?","¿Cuándo son las ceremonias de titulación?","¿Cuántos egresados se titularon este año?",
"¿Qué requisitos necesito para titularme?","titulación upq","¿Cuántas personas se titulan en la UPQ?","¿Cómo saco mi título profesional?",
"¿Cuánto tarda el trámite de titulación?","¿Dónde recojo mi título?","¿Qué documentos piden para titularse?","¿Cómo obtengo mi cédula profesional?",
"¿Hay ceremonia de titulación?","¿Cuántos titulados tuvo la UPQ en 2026?","¿Qué debo hacer al terminar la carrera para titularme?","¿Cómo me gradúo de la universidad?",
"egresados upq titulacion","¿Qué opciones tengo para titularme sin tesis?","¿Cómo me registro a la ceremonia de titulación?","¿Cuántos ingenieros y licenciados se titularon recientemente?",
"¿Qué pasos sigo después de egresar?","¿Cuándo es la graduación?","¿Hay seguimiento de egresados?","¿Cómo tramito mi título?"],
"saludo": [
"Hola","Buenos días","Buenas tardes","Buenas noches","Qué tal","Hola, ¿cómo estás?","Hey","Hola buenas","Saludos","Buen día",
"Holaa","¿Hay alguien ahí?","Hola, necesito ayuda","Hola asistente","Muy buenas","Hola, ¿me puedes ayudar?","Qué onda","Hola a todos","Buenas","Hola, buen día",
"Hello","Hola chatbot","Qué hay","Hola, tengo una duda"],
"despedida": [
"Adiós","Hasta luego","Nos vemos","Chao","Bye","Hasta pronto","Me despido","Eso es todo, adiós","Que tengas buen día","Hasta la próxima",
"Ya me voy","Nos vemos luego","Cuídate","Gracias, adiós","Listo, hasta luego","Es todo por hoy","Me tengo que ir","Hasta mañana","Que estés bien","Adiós, gracias por todo",
"Hasta luego, gracias","Termino aquí","Bye bye","Ya no necesito nada más, adiós"],
"agradecimiento": [
"Gracias","Muchas gracias","Te lo agradezco","Gracias por la información","Mil gracias","Qué amable, gracias","Excelente, gracias","Perfecto, gracias","Gracias por tu ayuda","Muy útil, gracias",
"Ok, gracias","Genial, muchas gracias","Gracias, me sirvió","Súper, gracias","Te agradezco mucho","Gracias por responder","Gracias, eso necesitaba","Muchísimas gracias","Gracias, está muy claro","Gracias por orientarme",
"Thanks","Muy amable","Ya entendí, gracias","Gracias, qué buen servicio"],
"duracion_carreras": [
"¿Cuánto dura la carrera en la UPQ?","¿Cuántos años dura la ingeniería?","¿Cuántos cuatrimestres son?","¿Cuánto tiempo tardo en terminar la carrera?",
"¿Cuánto dura el TSU?","¿Cuántos semestres tiene la universidad?","duración de las carreras upq","¿En cuánto tiempo me recibo?",
"¿Cuántos años tengo que estudiar en la UPQ?","¿Cuánto dura la licenciatura?","¿Cuánto tiempo dura la ingeniería en mecatrónica?","¿Es por cuatrimestres o por semestres?",
"¿Cuánto tarda en salir una carrera?","¿Cuántos años son para titularme?","¿Qué tan larga es la carrera?","tiempo para terminar la carrera en la upq",
"¿Cuánto dura la carrera de tecnología automotriz?","¿Cuántos periodos tiene el plan de estudios?","¿En cuántos años termino la ingeniería?","¿Cuánto duran los estudios en la UPQ?",
"¿Cuántos cuatrimestres tiene la licenciatura?","¿Cuánto dura el programa de estudios?","¿Cuánto tiempo dura el TSU antes de la ingeniería?","duración de la universidad",
],
"inicio_ciclo": [
"¿Cuándo inicia el ciclo escolar?","¿Cuándo comienzan las clases?",
"¿Cuándo empieza el semestre?","¿Cuándo inicia el cuatrimestre?",
"¿Cuándo es el inicio de clases?","inicio de ciclo escolar upq",
"¿Cuándo es el primer día de clases?","¿Cuándo inicia el periodo escolar?","¿Cuándo empieza el ciclo académico?",
"¿Cuándo inicia el periodo de clases?","¿Cuándo es el inicio del semestre?",
"¿Cuándo inicia el periodo de estudios?","¿Cuándo es el inicio del cuatrimestre?",
"inicio de clases upq","¿Cuándo empieza el periodo escolar?",
"¿Cuándo inicia el ciclo académico?","¿Cuándo es el inicio del periodo escolar?",
"¿Cuándo inicia el semestre académico?","¿Cuándo es el inicio del periodo de estudios?",
"inicio de cuatrimestre upq","¿Cuándo empieza el ciclo escolar?"],
}

os.makedirs("data", exist_ok=True)
with open("data/corpus_upq.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["texto", "intencion", "respuesta"])
    for k, qs in Q.items():
        assert len(qs) == len(set(qs)) and len(qs) >= 20, (k, len(qs))
        for q in qs:
            w.writerow([q, k, R[k]])
print(len(Q), "intenciones;", sum(len(v) for v in Q.values()), "ejemplos")
