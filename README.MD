# Candy Crush AI – Automatizare joc (11x11)

## Descriere
Acest proiect implementează o versiune automatizată a jocului Candy Crush pe o tablă de 11x11. Programul:
- detectează formațiuni valide (linie de 3, 4, 5; forme L și T),
- elimină bomboane și aplică gravitația,
- reumple tabla cu valori aleatoare,
- caută automat swap-uri valide,
- rulează 100 de jocuri independente și generează statistici în format CSV.

---

## Cum se rulează (CLI)

Din terminal:

```bash
python src/play_candycrush.py \
  --games 100 \
  --rows 11 \
  --cols 11 \
  --target 10000 \
  --out results/summary.csv
