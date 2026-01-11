function actualizarInterfaz() {
    const select = document.getElementById('tipoEvento');
    if (!select) return;
    const esHoras = select.options[select.selectedIndex].getAttribute('data-es-horas') === 'true';
    const label = document.getElementById('labelTiempo');
    label.innerText = esHoras ? 'N° de Horas:' : 'N° de Noches / Días:';
    calcularTotal();
}

function calcularTotal() {
    const select = document.getElementById('tipoEvento');
    const personas = parseInt(document.getElementById('numPersonas').value) || 0;
    const tiempo = parseInt(document.getElementById('cantidadTiempo').value) || 0;
    const esFeriado = document.getElementById('esFeriado').checked;

    const pPersona = parseFloat(select.options[select.selectedIndex].getAttribute('data-persona'));
    const pHora = parseFloat(select.options[select.selectedIndex].getAttribute('data-hora'));
    const pFijo = parseFloat(select.options[select.selectedIndex].getAttribute('data-fijo'));
    const esHoras = select.options[select.selectedIndex].getAttribute('data-es-horas') === 'true';

    let total = 0;
    if (esHoras) {
        total = (personas * pPersona) + (tiempo * pHora);
    } else {
        total = (personas * pPersona * tiempo) + (pFijo * tiempo);
    }
    if (esFeriado) total = total * 1.25;

    document.getElementById('resultadoTotal').innerText = total.toLocaleString('en-US', {minimumFractionDigits: 2});
}

function enviarWhatsApp() {
    // 1. Obtenemos los datos actuales del simulador
    const select = document.getElementById('tipoEvento');
    const evento = select.options[select.selectedIndex].text;
    const personas = document.getElementById('numPersonas').value;
    const tiempo = document.getElementById('cantidadTiempo').value;
    const total = document.getElementById('resultadoTotal').innerText;
    const labelTiempo = document.getElementById('labelTiempo').innerText;
    const esFeriado = document.getElementById('esFeriado').checked ? " (Temporada Alta)" : "";

    // 2. Definimos tu número de WhatsApp (cámbialo por el tuyo con código de país)
    // Ejemplo: 593987654321 para Ecuador
    const miNumero = WHATSAPP_CASA;
    
    // 3. Armamos el mensaje
    const mensaje = `¡Hola! Me interesa reservar la casa para un evento:%0A` +
                    `*Evento:* ${evento}${esFeriado}%0A` +
                    `*Personas:* ${personas}%0A` +
                    `*Duración:* ${tiempo} ${labelTiempo}%0A` +
                    `*Presupuesto estimado:* $${total}%0A` +
                    `¿Podría confirmarme disponibilidad?`;

    // 4. Abrimos la URL de WhatsApp
window.open(`https://wa.me/${WHATSAPP_CASA}?text=${mensaje}`, '_blank');
}