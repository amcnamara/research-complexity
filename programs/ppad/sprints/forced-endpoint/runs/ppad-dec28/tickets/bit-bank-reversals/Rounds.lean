import Std

namespace BankReversals

abbrev Cell (X : Type) := X × X
variable {X : Type}

def edge (p q : Cell X) : Prop := p.1 ≠ q.1 ∧ p.2 ≠ q.2
def step (p q : Cell X) : Prop := p = q ∨ edge p q
def active (F : Cell X → Prop) (x : Cell X) : Prop := F x ∧ ∃ z, F z ∧ edge x z
def wide (F : Cell X → Prop) : Prop :=
  (∀ i j, ∃ z, F z ∧ z.1 ≠ i ∧ z.1 ≠ j) ∧
  (∀ i j, ∃ z, F z ∧ z.2 ≠ i ∧ z.2 ≠ j)

variable {F : Cell X → Prop} {x y : Cell X}

theorem back (e : edge x y) : edge y x := ⟨Ne.symm e.1, Ne.symm e.2⟩

theorem along (ax : active F x) (fy : F y) (s : step x y) : active F y := by
  rcases s with eq | e
  · exact eq ▸ ax
  · exact ⟨fy, x, ax.1, back e⟩

def three (F : Cell X → Prop) (x y : Cell X) : Prop :=
  ∃ a b, F a ∧ F b ∧ step x a ∧ step a b ∧ step b y

theorem sameRow (w : wide F) (ax : active F x) (ay : active F y) (row : x.1 = y.1) :
    three F x y := by
  obtain ⟨fx, a, fa, xa⟩ := ax
  obtain ⟨fy, b, fb, yb⟩ := ay
  have ya : y.1 ≠ a.1 := row ▸ xa.1
  have xb : x.1 ≠ b.1 := fun h => yb.1 (row.symm.trans h)
  by_cases ca : a.2 = y.2
  · by_cases cb : b.2 = x.2
    · by_cases rows : a.1 = b.1
      · obtain ⟨z, fz, zx, za⟩ := w.1 x.1 a.1
        by_cases col : z.2 = x.2
        · exact ⟨a, z, fa, fz, .inr xa,
            .inr ⟨Ne.symm za, fun h => xa.2 (col.symm.trans h.symm)⟩,
            .inr ⟨fun h => zx (h.trans row.symm), fun h => xa.2 (col.symm.trans (h.trans ca.symm))⟩⟩
        · exact ⟨z, b, fz, fb, .inr ⟨Ne.symm zx, Ne.symm col⟩,
            .inr ⟨fun h => za (h.trans rows.symm), fun h => col (h.trans cb)⟩, .inr (back yb)⟩
      · exact ⟨a, b, fa, fb, .inr xa, .inr ⟨rows, fun h => xa.2 (cb.symm.trans h.symm)⟩,
          .inr (back yb)⟩
    · exact ⟨b, y, fb, fy, .inr ⟨xb, Ne.symm cb⟩, .inr (back yb), .inl rfl⟩
  · exact ⟨a, y, fa, fy, .inr xa, .inr ⟨Ne.symm ya, ca⟩, .inl rfl⟩

theorem flipStep (s : step x y) : step x.swap y.swap := by
  rcases s with eq | e
  · exact .inl (congrArg Prod.swap eq)
  · exact .inr ⟨e.2, e.1⟩

theorem diameter (w : wide F) (ax : active F x) (ay : active F y) : three F x y := by
  by_cases r : x.1 = y.1
  · exact sameRow w ax ay r
  by_cases c : x.2 = y.2
  · let G := fun z : Cell X => F z.swap
    have wg : wide G := by
      constructor
      · intro i j
        obtain ⟨z, fz, a, b⟩ := w.2 i j
        exact ⟨z.swap, fz, a, b⟩
      · intro i j
        obtain ⟨z, fz, a, b⟩ := w.1 i j
        exact ⟨z.swap, fz, a, b⟩
    have ag : ∀ z, active F z → active G z.swap := by
      rintro z ⟨fz, v, fv, e⟩
      exact ⟨fz, v.swap, fv, e.2, e.1⟩
    obtain ⟨a, b, fa, fb, ha, hab, hb⟩ := sameRow wg (ag x ax) (ag y ay) c
    exact ⟨a.swap, b.swap, fa, fb, flipStep ha, flipStep hab, flipStep hb⟩
  · exact ⟨x, y, ax.1, ay.1, .inl rfl, .inr ⟨r,c⟩, .inl rfl⟩

variable {S I : Type}

/-- Slot names, one anchor for each slot. Each active cell occurs. -/
structure Layout (F : Cell X → Prop) (S : Type) where
  u : S → Cell X
  valid : ∀ i, active F (u i)
  cover : ∀ z, active F z → ∃ i, u i = z

structure Round (S I : Type) where
  code : S → I → Bool
  reply : S → I → Bool
  clean : ∀ i, ∃ j, code i j = false

def silent (r : Round S I) : Prop := ∀ i, ∃ j, r.reply i j = false

variable (L : Layout F S) (D : Cell X → Prop) (r : Round S I)

-- A computes the excluded cells privately by replaying prior rounds.
noncomputable def send (i : S) (j : I) : Bool := by
  classical
  exact if D (L.u i) then true else r.code i j

def after (z : Cell X) : Prop :=
  D z ∨
    (∃ i j, L.u i = z ∧ send L D r i j = false ∧ r.reply i j = true) ∨
    (∃ i j, edge (L.u i) z ∧ send L D r i j = true ∧ r.reply i j = false)

-- A legal answer at the actual cell must match A, B or C at that bit.
def legal (z : Cell X) : Prop :=
  ∀ i j, r.reply i j = send L D r i j ∨
    (r.reply i j = true ↔ z.1 ≠ (L.u i).1) ∨
    (r.reply i j = true ↔ z.2 ≠ (L.u i).2)

theorem survives (ok : legal L D r x) (live : ¬ D x) : ¬ after L D r x := by
  rintro (bad | ⟨i, j, eq, h, k⟩ | ⟨i, j, e, h, k⟩)
  · exact live bad
  · subst x
    simpa [h, k] using ok i j
  · simpa [h, k, Ne.symm e.1, Ne.symm e.2] using ok i j

theorem marker {i : S} (ones : ∀ j, r.reply i j = true) : after L D r (L.u i) := by
  by_cases h : D (L.u i)
  · exact .inl h
  obtain ⟨j, hj⟩ := r.clean i
  exact .inr (.inl ⟨i, j, rfl, by simp [send, h, hj], ones j⟩)

theorem initial (bad : ∃ i j, r.reply i j ≠ r.code i j) :
    ∃ z, active F z ∧ after L D r z := by
  obtain ⟨i, j, h⟩ := bad
  have a := L.valid i
  by_cases e : D (L.u i)
  · exact ⟨L.u i, a, .inl e⟩
  have same : send L D r i j = r.code i j := by simp [send, e]
  cases v : r.code i j
  · have yes : r.reply i j = true := by cases t : r.reply i j <;> simp_all
    exact ⟨L.u i, a, .inr (.inl ⟨i,j,rfl,same.trans v,yes⟩)⟩
  · have no : r.reply i j = false := by cases t : r.reply i j <;> simp_all
    obtain ⟨z, fz, adj⟩ := a.2
    exact ⟨z, along a fz (.inr adj), .inr (.inr ⟨i,j,adj,same.trans v,no⟩)⟩

theorem spread (quiet : silent r) (ax : active F x) (hit : D x)
    (s : step x y) : after L D r y := by
  rcases s with eq | adj
  · exact .inl (eq ▸ hit)
  obtain ⟨i, eq⟩ := L.cover x ax
  obtain ⟨j, no⟩ := quiet i
  exact .inr (.inr ⟨i,j,by rw [eq]; exact adj,by simp [send, eq, hit],no⟩)

-- A discrepancy in the first round cannot survive three further quiet rounds.
theorem delay (w : wide F) (ax : active F x)
    (r₁ r₂ r₃ : Round S I)
    (q₁ : silent r₁) (q₂ : silent r₂) (q₃ : silent r₃)
    (live : ¬ after L (after L (after L (after L D r) r₁) r₂) r₃ x) :
    ∀ i j, r.reply i j = r.code i j := by
  intro i j
  refine Classical.byContradiction fun ne => ?_
  obtain ⟨z, az, hz⟩ := initial L D r ⟨i,j,ne⟩
  obtain ⟨a,b,fa,fb,sa,sb,sx⟩ := diameter w az ax
  have aa := along az fa sa
  have ab := along aa fb sb
  have ha := spread L _ r₁ q₁ az hz sa
  have hb := spread L _ r₂ q₂ aa ha sb
  exact live (spread L _ r₃ q₃ ab hb sx)

#print axioms diameter
#print axioms survives
#print axioms marker
#print axioms delay

end BankReversals
