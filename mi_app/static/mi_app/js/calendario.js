function renderizarCalendario(eventos) {
    var calendarEl = document.getElementById('calendar');
    if (!calendarEl) return;
    var calendar = new FullCalendar.Calendar(calendarEl, {
      initialView: 'dayGridMonth',
      locale: 'es',
      headerToolbar: {
        left: 'prev,next today',
        center: 'title',
        right: 'dayGridMonth,listWeek'
      },
      events: eventos
    });
    calendar.render();
}