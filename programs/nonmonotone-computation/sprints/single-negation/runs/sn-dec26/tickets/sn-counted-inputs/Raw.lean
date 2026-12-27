import Std

/-! Raw inputs can be used by both the pair test and the marker producers.
    Based on sn-all-pairs/Markers.lean at
    49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e.
    The seed guard value at the new word is completely unrestricted. -/
namespace CountedRaw
open Classical

abbrev Word (V : Type) := V → Prop
variable {V I : Type}
def sub (v w : Word V) := ∀ a, v a → w a
def pair (i j : V) (a : V) := a = i ∨ a = j
def inc (p : I → Word V → Prop) := ∀ r v w, sub v w → p r v → p r w
def image (v z : Word V) (i j : V) : Word V :=
  fun a => if pair i j a then ¬z a else v a

variable (F : I → Word V)
def E (i j : V) (r : I) := F r i ∧ F r j
def hits (X : Word V) (r : I) := ∃ a, X a ∧ F r a
def sep (X : Word V) :=
  ∀ a b, a ≠ b → ¬X a → ¬X b → ∃ r, E F a b r ∧ ¬hits F X r

variable (p q : I → Word V → Prop)
def K (v : Word V) :=
  ∃ a b, a ≠ b ∧ v a ∧ v b ∧ ∀ r, E F a b r → p r v

def L (v : Word V) :=
  ∀ a b, a ≠ b → v a ∨ v b ∨ ∃ r, E F a b r ∧ q r v

def gate (g : Word V → Prop) (v : Word V) := K F p v ∨ (g v ∧ L F q v)

-- Local identity for (4) with f = A ∨ (D ∧ ¬G).
theorem total (a d g k l : Prop) :
    (a ∨ k ∨ (d ∧ l ∧ ¬(k ∨ (g ∧ l)))) ↔
    (a ∨ k ∨ ((a ∨ (d ∧ ¬g)) ∧ l)) := by
  by_cases ha : a <;> by_cases hk : k <;> by_cases hl : l <;> simp [ha,hk,hl]

variable {F p q} {v z X C : Word V} {i j k : V} {g : Word V → Prop}

-- Logical order of both marker groups. No disjointness of X and C.
theorem ordered (F : I → Word V) (hx : X k) (hc : C j) (i : V) :
    sub (E F i j) (hits F C) ∧
    sub (fun r => ¬hits F X r) (fun r => ¬E F i k r) :=
  ⟨fun _ h => ⟨j, hc, h.2⟩, fun _ h hk => h ⟨k, hx, hk.2⟩⟩

theorem lowStart (se : sep F (pair i j)) (sx : sep F X) (base : sub X v)
    (off : ¬v i ∧ ¬v j) (pp : ∀ r, p r v ↔ E F i j r)
    (qq : ∀ r, q r v ↔ ¬hits F X r) : ¬K F p v ∧ L F q v := by
  have away : ∀ a, v a → ¬pair i j a := by
    rintro a ha (rfl | rfl)
    · exact off.1 ha
    · exact off.2 ha
  constructor
  · rintro ⟨a,b,ab,ha,hb,hp⟩
    obtain ⟨r,u,w⟩ := se a b ab (away a ha) (away b hb)
    exact w ⟨i,.inl rfl,((pp r).mp (hp r u)).1⟩
  · intro a b ab
    by_cases ha : v a
    · exact .inl ha
    by_cases hb : v b
    · exact .inr (.inl hb)
    obtain ⟨r,u,w⟩ := sx a b ab (ha ∘ base a) (hb ∘ base b)
    exact .inr (.inr ⟨r,u,(qq r).mpr w⟩)

theorem highStart (se : sep F (pair i j)) (sc : sep F C)
    (base : sub v (fun a => ¬C a)) (on : v i ∧ v j)
    (pp : ∀ r, p r v ↔ hits F C r) (qq : ∀ r, q r v ↔ ¬E F i j r) :
    ¬K F p v ∧ L F q v := by
  have away : ∀ a, ¬v a → ¬pair i j a := by
    rintro a ha (rfl | rfl)
    · exact ha on.1
    · exact ha on.2
  constructor
  · rintro ⟨a,b,ab,ha,hb,hp⟩
    obtain ⟨r,u,w⟩ := sc a b ab (base a ha) (base b hb)
    exact w ((pp r).mp (hp r u))
  · intro a b ab
    by_cases ha : v a
    · exact .inl ha
    by_cases hb : v b
    · exact .inr (.inl hb)
    obtain ⟨r,u,w⟩ := se a b ab (away a ha) (away b hb)
    exact .inr (.inr ⟨r,u,(qq r).mpr (fun h => w ⟨i,.inl rfl,h.1⟩)⟩)

-- The hypothesis about the seed guard g is solely at the original word.
-- In particular this proof allows testing a cell of a seed square.
theorem lowMarks (ij : i ≠ j) (ip : inc p) (pp : ∀ r, p r v ↔ E F i j r)
    (start : ¬K F p v ∧ L F q v) (low : ¬g v)
    (ok : gate F p q g (image v z i j) ↔ gate F p q g v) :
    z i ∨ z j := by
  by_cases zi : z i
  · exact .inl zi
  right
  apply Classical.byContradiction
  intro zj
  have up : sub v (image v z i j) := by
    intro a ha
    by_cases h : pair i j a
    · rcases h with rfl | rfl <;> simp [image,pair,zi,zj]
    simpa [image,h] using ha
  have hit : K F p (image v z i j) :=
    ⟨i,j,ij, by simp [image,pair,zi], by simp [image,pair,zj],
      fun r hr => ip r _ _ up ((pp r).mpr hr)⟩
  exact (ok.mp (.inl hit)).elim start.1 (fun h => low h.1)

theorem highMarks (ij : i ≠ j) (ip : inc p) (iq : inc q)
    (qq : ∀ r, q r v ↔ ¬E F i j r)
    (start : ¬K F p v ∧ L F q v) (high : g v)
    (ok : gate F p q g (image v z i j) ↔ gate F p q g v) :
    ¬z i ∨ ¬z j := by
  by_cases zi : z i
  · right
    intro zj
    have down : sub (image v z i j) v := by
      intro a ha
      by_cases h : pair i j a
      · rcases h with rfl | rfl <;> simp [image,pair,zi,zj] at ha
      simpa [image,h] using ha
    rcases ok.mpr (.inr ⟨high,start.2⟩) with ⟨a,b,ab,ha,hb,h⟩ | ⟨_,l⟩
    · exact start.1 ⟨a,b,ab,down a ha,down b hb,fun r hr => ip r _ _ down (h r hr)⟩
    · rcases l i j ij with s | t | ⟨r,u,w⟩
      · simp [image,pair,zi] at s
      · simp [image,pair,zj] at t
      · exact (qq r).mp (iq r _ _ down w) u
  · exact .inl zi

#print axioms total
#print axioms ordered
#print axioms lowStart
#print axioms highStart
#print axioms lowMarks
#print axioms highMarks
end CountedRaw
