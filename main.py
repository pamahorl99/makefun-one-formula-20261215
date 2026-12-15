import os

# One reusable formula (996 chars, gate max 1000): verbatim face, style
# and light locks, template slots with defaults, Maya in three scenes,
# and a pass/fail checklist catching likeness, light and palette drift.
ENTRY = """SAME FACE: locks verbatim; swap [slots] only.
FACE LOCK (never reword): Maya, 34, heart-shaped face, tapered chin; wide-set almond hazel eyes, straight dark brows; small straight nose; full lower lip, mole left cheek; warm-olive skin with pores; black centre-part bob, widow's peak, jaw-length; half-smile.
STYLE+LIGHT LOCK: editorial photo, 85mm, shallow depth, fine grain, no plastic skin; palette ivory/terracotta/deep teal only; warm 3200K key camera-left 45°, cool teal rim right, catchlights.
TEMPLATE: [FACE]+[STYLE+LIGHT], [pose=three-quarter], [wardrobe=cream linen], [camera=eye-level close-up], [scene=ivory studio], [prop=none]. New face: swap name+anchors.
SCENES: 1 Maya, cream linen, ivory studio, cup. 2 Same Maya, rust coat, rainy teal street, dusk. 3 Same Maya, black dress, gallery, laughing. Locks unchanged.
CHECK—PASS iff all YES: mole/bob/eye-spacing/brows/nose/lips identical? Key warm-left, rim teal-right? Only 3 colours? Skin textured, hands natural, no jewellery/text?"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
