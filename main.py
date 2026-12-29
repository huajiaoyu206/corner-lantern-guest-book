import os

ENTRY = """The Corner Lantern sells tea, pencils and night-bus timetables.
LANTERN — Nora: "Thirty years driving the night bus. I need tea that won't keep me awake, and a pencil that won't roll off my blue notebook." Shop: "Chamomile, not black tea, and this flat carpenter's pencil. The corner table is yours tomorrow; I'll write 'chamomile, flat pencil' inside the cover." She underlined "corner" twice.
NIGHT — Nora: "You promised free tea all week, and my notebook is green." Shop: "Gently, no: the pencil was free with the notebook; tea is two coins, and the notebook is blue. Your corner table is kept, chamomile ready; second cup half price." She laughed: "Correct. Testing you."
TEA — Nora: "Leave me the founder's keys tonight?" Shop: "I can't, but I'll leave a sealed thermos of chamomile and the timetable at the corner table, and open before your last bus." She wrote: "Kept its word. Coming back."
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
