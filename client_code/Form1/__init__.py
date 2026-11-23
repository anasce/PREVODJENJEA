import random
from ._anvil_designer import Form1Template
from anvil import *
import anvil.server
from .. import Prevodilac


class Form1(Form1Template):
  def __init__(self, **properties):
    super().__init__(**properties)
    self.server_je_budan = False
    
    self.column_panel_1.role = None
    self.column_panel_1.visible = True
    
    self.donji_razmak = Spacer(height=55)
    self.column_panel_1.add_component(self.donji_razmak)
    
    self.flow_desno = FlowPanel(align="right")
    
    izabrana_ikona = random.choice(["fa:coffee",   "fa:beer", "fa:glass"])

    
    self.coffee_btn = Button(
        text="Podrži nas ",
        icon=izabrana_ikona,
        icon_align="right",
        role="primary-button",
        bold=True
    )
    self.coffee_btn.set_event_handler("click", self.otvori_buymeacoffee)
    
    self.flow_desno.add_component(self.coffee_btn)
    self.column_panel_1.add_component(self.flow_desno)
    

  def otvori_buymeacoffee(self, **event_args):
    import anvil.js
    anvil.js.window.open("https://www.patreon.com/c/E2IPREVODILAC/shop", "_blank")
    

  @handle("text_area_1", "change")
  def text_area_1_change(self, **event_args):
    if not self.server_je_budan and len(self.text_area_1.text.strip()) >= 2:
      self.server_je_budan = True
      Prevodilac.probudi_server()

  @handle("button_1", "click")
  def button_1_click(self, **event_args):
    if not self.text_area_1.text.strip():
      return

    self.button_1.enabled = False
    result = Prevodilac.ijekavizuj_tekst(self.text_area_1.text)

    self.text_area_2.text = result
    self.button_1.enabled = True
    self.server_je_budan = False
import anvil.js

anvil.js.window.eval("""
(function() {
  if (document.getElementById('praznicni-prostor')) return;

  const style = document.createElement('style');
  style.textContent = `
    #praznicni-prostor {
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      pointer-events: none;
      z-index: 999999;
      overflow: hidden;
    }
    .lebdeci-elem {
      position: absolute;
      font-size: 24px;
      user-select: none;
      pointer-events: none;
      text-shadow: 0 0 6px rgba(0, 0, 0, 0.35);
      transition-property: top, left, transform;
      transition-timing-function: ease-in-out;
    }
  `;
  document.head.appendChild(style);

  const kontejner = document.createElement('div');
  kontejner.id = 'praznicni-prostor';
  document.body.appendChild(kontejner);

  const bijelaPahuljaSVG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round"><line x1="12" y1="2" x2="12" y2="22"/><line x1="2" y1="12" x2="22" y2="12"/><line x1="4.93" y1="4.93" x2="19.07" y2="19.07"/><line x1="19.07" y1="4.93" x2="4.93" y2="19.07"/></svg>';

  const sarenaKapicaSVG = '<svg viewBox="0 0 24 24" style="width:1em;height:1em;vertical-align:middle" fill="none" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="10 2 6.5 8 13.5 8" fill="#ff5252" stroke="#c62828"/><line x1="8.2" y1="5" x2="11.8" y2="5" stroke="#ffca28" stroke-width="1.4"/><line x1="7.3" y1="6.8" x2="12.7" y2="6.8" stroke="#4fc3f7" stroke-width="1.4"/><circle cx="10" cy="1.8" r="1" fill="#66bb6a"/><circle cx="10" cy="11" r="3" fill="#ffccbc" stroke="#a1887f"/><path d="M8.7 10.7l.7-.5.7.5M10.5 10.7l.7-.5.7.5" stroke="#37474f" stroke-width="0.9"/><path d="M9 12.3c.6.5 1.4.5 2 0" stroke="#c62828" stroke-width="1"/><path d="M6.5 21v-5c0-1.4 1.5-2.5 3.5-2.5s3.5 1.1 3.5 2.5v5" fill="#ff7043" stroke="#d84315"/><line x1="13.5" y1="16" x2="18.5" y2="11" stroke="#8d6e63" stroke-width="1.3"/><path d="M18.5 8v6M15.5 11h6M16.5 9l4 4M20.5 9l-4 4" stroke="#ffca28" stroke-width="1.2"/></svg>';

  const duvaUTrakuSVG = '<svg viewBox="0 0 24 24" style="width:1em;height:1em;vertical-align:middle" fill="none" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="8 2 5 8 11 8" fill="#26a69a" stroke="#00695c"/><line x1="6.2" y1="5.5" x2="9.8" y2="5.5" stroke="#ffca28" stroke-width="1.4"/><circle cx="8" cy="1.8" r="0.9" fill="#ff5252"/><circle cx="8" cy="11" r="3" fill="#ffccbc" stroke="#a1887f"/><circle cx="7.2" cy="10.5" r="0.5" fill="#37474f"/><circle cx="9.2" cy="10.5" r="0.5" fill="#37474f"/><path d="M4.5 21v-5c0-1.4 1.5-2.5 3.5-2.5s3.5 1.1 3.5 2.5v5" fill="#5c6bc0" stroke="#283593"/><path d="M10.5 12c2.5-.5 4.5-1.5 7-1.5 1.8 0 3 1 3 2.3 0 1.1-.9 1.9-2 1.9-.9 0-1.5-.6-1.5-1.4" stroke="#ec407a" stroke-width="2.2"/><path d="M10.5 12c2.5-.5 4.5-1.5 7-1.5" stroke="#ffca28" stroke-width="1" stroke-dasharray="1.5 1.5"/><circle cx="19" cy="7.5" r="0.8" fill="#ffca28"/><circle cx="21" cy="9" r="0.7" fill="#4fc3f7"/><circle cx="16.5" cy="7" r="0.7" fill="#66bb6a"/></svg>';

  const drustvoSlaviSVG = '<svg viewBox="0 0 24 24" style="width:1em;height:1em;vertical-align:middle" fill="none" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="7.5 3 5 8 10 8" fill="#ffca28" stroke="#f57f17"/><line x1="6" y1="6" x2="9" y2="6" stroke="#e53935" stroke-width="1.2"/><circle cx="7.5" cy="10.8" r="2.6" fill="#ffccbc" stroke="#a1887f"/><circle cx="6.7" cy="10.6" r="0.5" fill="#37474f"/><circle cx="8.3" cy="10.6" r="0.5" fill="#37474f"/><path d="M6.8 11.8c.4.4 1 .4 1.4 0" stroke="#c62828"/><path d="M4 21v-4.5c0-1.3 1.5-2.3 3.5-2.3s3.5 1 3.5 2.3V21" fill="#ec407a" stroke="#ad1457"/><polygon points="16.5 3 14 8 19 8" fill="#29b6f6" stroke="#0277bd"/><line x1="15" y1="6" x2="18" y2="6" stroke="#ffca28" stroke-width="1.2"/><circle cx="16.5" cy="10.8" r="2.6" fill="#ffccbc" stroke="#a1887f"/><circle cx="15.7" cy="10.6" r="0.5" fill="#37474f"/><circle cx="17.3" cy="10.6" r="0.5" fill="#37474f"/><path d="M15.8 11.8c.4.4 1 .4 1.4 0" stroke="#c62828"/><path d="M13 21v-4.5c0-1.3 1.5-2.3 3.5-2.3s3.5 1 3.5 2.3V21" fill="#66bb6a" stroke="#2e7d32"/><circle cx="12" cy="4" r="0.9" fill="#ff5252"/><circle cx="12" cy="7" r="0.8" fill="#ab47bc"/></svg>';

  const simboli = [
    '🤶','🎅', '🦌', '⛄', '🎄',
    bijelaPahuljaSVG, bijelaPahuljaSVG, bijelaPahuljaSVG,
    '🥳', '🥳', '💃', '🕺', '🙌', '👯',
    sarenaKapicaSVG, duvaUTrakuSVG, drustvoSlaviSVG,
    '🎅','🤶', '🦌', '⛄', '🎄',
    bijelaPahuljaSVG, bijelaPahuljaSVG, bijelaPahuljaSVG,
    '⭐', '🌟', '✨', '💫',
    '🎊', '🎉', '🎀', '🎁',
    '🥂', '🍾', '🎆', '🎇',
    '🔔', '🕯️', '❄️','🛷'
  ];


  simboli.forEach(function(simbol) {
    const el = document.createElement('div');
    el.className = 'lebdeci-elem';
    el.innerHTML = simbol;
    el.style.left = Math.random() * 95 + 'vw';
    el.style.top = Math.random() * 95 + 'vh';
    kontejner.appendChild(el);

    function pomjeriNasumicno() {
      const trajanje = 4 + Math.random() * 6;
      const novaLijeva = Math.random() * 94;
      const novaGornja = Math.random() * 94;
      const rotacija = (Math.random() * 60) - 30;

      el.style.transitionDuration = trajanje + 's';
      el.style.left = novaLijeva + 'vw';
      el.style.top = novaGornja + 'vh';
      el.style.transform = 'rotate(' + rotacija + 'deg)';

      setTimeout(pomjeriNasumicno, trajanje * 1000);
    }

    setTimeout(pomjeriNasumicno, 100);
  });
})();
""")
    
