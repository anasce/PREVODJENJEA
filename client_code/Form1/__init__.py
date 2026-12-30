import random
from ._anvil_designer import Form1Template
from anvil import *
import anvil.server
import anvil.media
import anvil.js
from .. import Prevodilac

class Form1(Form1Template):
  def __init__(self, **properties):
    super().__init__(**properties)

    self.column_panel_1.role = None
    self.column_panel_1.visible = True

    # Isključuje beskonačno širenje polja da bi se pojavio skrolbar
    self.text_area_1.auto_expand = False
    self.text_area_2.auto_expand = False

    self.akcije_panel = FlowPanel(align="left", spacing="small")

    self.copy_btn = Button(
      text="",
      icon="fa:copy",
      tooltip="Kopiraj prevedeni tekst",
      role="secondary-color"
    )
    self.copy_btn.set_event_handler("click", self.kopiraj_tekst)

    self.download_btn = Button(
      text="",
      icon="fa:download",
      tooltip="Preuzmi prevedeni .txt fajl",
      enabled=False
    )
    self.download_btn.set_event_handler("click", self.preuzmi_txt)

    self.upload_btn = Button(
      text="",
      icon="fa:upload",
      tooltip="Učitaj .txt fajl"
    )
    self.upload_btn.set_event_handler("click", self.otvori_upload)

    self.upload_loader = FileLoader(
      file_types=".txt",
      visible=False
    )
    self.upload_loader.set_event_handler("change", self.ucitaj_txt)

    self.broji_btn = Button(
      text="",
      icon="fa:bar-chart",
      tooltip="Prikaži statistiku teksta (karakteri, slova, riječi)"
    )
    self.broji_btn.set_event_handler("click", self.izbroj_na_klik)

    self.clear_btn = Button(
      text="",
      icon="fa:trash",
      tooltip="Obriši sve"
    )
    self.clear_btn.set_event_handler("click", self.obrisi_tekst)

    self.brojac_label = Label(text="", foreground="#666666", visible=False)
    self.vrijeme_prevoda = None


    self.akcije_panel.add_component(self.copy_btn)
    self.akcije_panel.add_component(self.download_btn)
    self.akcije_panel.add_component(self.upload_btn)
    self.akcije_panel.add_component(self.broji_btn)
    self.akcije_panel.add_component(self.clear_btn)
    self.akcije_panel.add_component(self.brojac_label)
    self.akcije_panel.add_component(self.upload_loader)

    self.column_panel_1.add_component(self.akcije_panel)

    self.donji_razmak = Spacer(height=55)
    self.column_panel_1.add_component(self.donji_razmak)

    self.flow_desno = FlowPanel(align="right")

    izabrana_ikona = random.choice(["fa:coffee", "fa:beer", "fa:glass", "fa:heart"])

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
    anvil.js.window.open("https://patreon.com", "_blank")

  def otvori_upload(self, **event_args):
    self.upload_loader.open_file_selector()

  def ucitaj_txt(self, file, **event_args):
    self.vrijeme_prevoda = None

    if not file:
      return
    try:
      sadrzaj = file.get_bytes().decode("utf-8")
    except Exception:
      sadrzaj = file.get_bytes().decode("windows-1250", errors="replace")
    self.text_area_1.text = sadrzaj
    self.text_area_2.text = ""
    self.download_btn.enabled = False
    self.brojac_label.text = ""
    self.brojac_label.visible = False
    Notification(f"Učitan fajl: {file.name}", timeout=2).show()

  def preuzmi_txt(self, **event_args):
    tekst = self.text_area_2.text or ""
    if not tekst.strip():
      return
    fajl = anvil.BlobMedia("text/plain; charset=utf-8", tekst.encode("utf-8"), name="prevedeno_ijekavica.txt")
    anvil.media.download(fajl)

  def azuriraj_brojac(self, tekst):
    br_karaktera = len(tekst)
    br_slova = sum(1 for c in tekst if c.isalpha())
    br_rijeci = len(tekst.split()) if tekst.strip() else 0
    vrijeme_str = f" | {self.vrijeme_prevoda}s" if self.vrijeme_prevoda is not None else ""
    self.brojac_label.text = f"{br_karaktera} karaktera | {br_slova} slova | {br_rijeci} riječi{vrijeme_str}"
    self.brojac_label.visible = True


  def izbroj_na_klik(self, **event_args):
    self.azuriraj_brojac(self.text_area_2.text or "")

  def kopiraj_tekst(self, **event_args):
    tekst = self.text_area_2.text or ""
    if not tekst.strip():
      return
    anvil.js.window.navigator.clipboard.writeText(tekst)
    Notification("Prevedeni tekst je kopiran!", timeout=2).show()

  def obrisi_tekst(self, **event_args):
    self.vrijeme_prevoda = None

    self.text_area_1.text = ""
    self.text_area_2.text = ""
    self.download_btn.enabled = False
    self.brojac_label.text = ""
    self.brojac_label.visible = False
    self.upload_loader.clear()

  @handle("button_1", "click")
  def button_1_click(self, **event_args):
    if not self.text_area_1.text.strip():
      return

    self.button_1.enabled = False
    self.download_btn.enabled = False
    self.brojac_label.text = ""
    self.brojac_label.visible = False
    self.vrijeme_prevoda = None

    result, dt = Prevodilac.ijekavizuj_tekst(self.text_area_1.text)
    self.vrijeme_prevoda = dt
    self.text_area_2.text = result
    self.download_btn.enabled = bool(result.strip())
    self.button_1.enabled = True


anvil.js.window.eval("""
(function() {
  if (document.getElementById('praznicni-prostor')) return;

  const style = document.createElement('style');
  style.textContent = `
    textarea.anvil-component {
      overflow-y: auto !important;
      max-height: 260px;
    }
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

  const simboli = [
    '🤶','🎅', '🦌', '⛄', '🎄',
    bijelaPahuljaSVG, bijelaPahuljaSVG, bijelaPahuljaSVG,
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
