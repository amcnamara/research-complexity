import Std

/- The nonisolated component, projected to the path joining the longest tips.
   The short tip has coordinate 0, the attachment vertex L, the long tip 2L+1.
   Off that path all vertices project to L. We allow arbitrary shortcuts
   among them. The graph-to-distance hypotheses are supplied by hand. -/
namespace Start

structure Profile (V : Type) where
  L : Nat
  positive : 0 < L
  pos : V → Nat
  ht : V → Nat
  d : V → V → Nat
  a : V
  b : V
  c : V
  bound : ∀ x, pos x ≤ 2*L + 1
  low : ∀ x, ht x < L
  spine : ∀ x, pos x ≠ L → ht x = 0
  left : ∀ x, pos x = 0 ↔ x = a
  right : ∀ x, pos x = 2*L + 1 ↔ x = b
  center : ∀ x, pos x = L ∧ ht x = 0 ↔ x = c
  branch : ∃ y, pos y = L ∧ ht y = 1
  step : ∃ z, pos z = L + 1
  upper : ∀ p x, d p x ≤ ht p + ht x + (pos p - pos x) + (pos x - pos p)
  ends : ∀ p x, pos p ≠ L ∨ pos x ≠ L →
      ht p + ht x + (pos p - pos x) + (pos x - pos p) ≤ d p x

variable {V : Type} (g : Profile V)

def Single (p : V) (k : Nat) (x : V) : Prop :=
  ∀ y, g.d p y = k ↔ y = x

def Read (f x : V) : Prop :=
  Single g f (g.L + 1) x ∨
    ((¬ ∃ z, Single g f (g.L + 1) z) ∧ Single g f g.L x)

def Last (p f : V) : Prop :=
  g.d p f ≤ 2*g.L + 1 ∧ ∀ x, x ≠ f → g.d p x < g.d p f

theorem forced (p : V) :
    (g.pos p ≤ g.L → Last g p g.b) ∧ (g.L < g.pos p → Last g p g.a) := by
  have hp := g.bound p
  have ht := g.low p
  have hs := g.spine p
  have l := g.positive
  constructor
  · intro h
    have hb := (g.right g.b).mpr rfl
    have t := g.spine g.b (by omega)
    have u := g.upper p g.b
    have v := g.ends p g.b (Or.inr (by omega))
    refine ⟨by omega, ?_⟩
    intro x hx
    have xn := mt (g.right x).mp hx
    have xb := g.bound x
    have xt := g.low x
    have xs := g.spine x
    have xu := g.upper p x
    omega
  · intro h
    have ha := (g.left g.a).mpr rfl
    have t := g.spine g.a (by omega)
    have u := g.upper p g.a
    have v := g.ends p g.a (Or.inr (by omega))
    refine ⟨by omega, ?_⟩
    intro x hx
    have xn := mt (g.left x).mp hx
    have xb := g.bound x
    have xt := g.low x
    have xs := g.spine x
    have xu := g.upper p x
    omega

theorem layers :
    Single g g.b (g.L + 1) g.c ∧ Single g g.a g.L g.c ∧
    ¬ ∃ z, Single g g.a (g.L + 1) z := by
  have l := g.positive
  have ha := (g.left g.a).mpr rfl
  have hb := (g.right g.b).mpr rfl
  have ta := g.spine g.a (by omega)
  have tb := g.spine g.b (by omega)
  have da (x : V) : g.d g.a x = g.pos x + g.ht x := by
    have u := g.upper g.a x
    have v := g.ends g.a x (Or.inl (by omega))
    omega
  constructor
  · intro y
    have u := g.upper g.b y
    have v := g.ends g.b y (Or.inl (by omega))
    have s := g.spine y
    have k := g.bound y
    rw [← g.center y]
    omega
  constructor
  · intro y
    have s := g.spine y
    rw [da, ← g.center y]
    omega
  · rintro ⟨w, hw⟩
    obtain ⟨y, hy, ty⟩ := g.branch
    obtain ⟨z, hz⟩ := g.step
    have tz := g.spine z (by omega)
    have ey := (hw y).mp (by rw [da, hy, ty])
    have ez := (hw z).mp (by rw [da, hz, tz, Nat.add_zero])
    rw [ey, ← ez] at hy
    omega

theorem unique {p x y : V} {k : Nat}
    (hx : Single g p k x) (hy : Single g p k y) : x = y :=
  (hy x).mp ((hx x).mpr rfl)

theorem recover (p x : V) : (∃ f, Last g p f ∧ Read g f x) ↔ x = g.c := by
  obtain ⟨long, short, many⟩ := layers g
  have viaB : Read g g.b x ↔ x = g.c := by
    constructor
    · rintro (h | ⟨no, _⟩)
      · exact unique g h long
      · exact (no ⟨_, long⟩).elim
    · rintro rfl
      exact Or.inl long
  have viaA : Read g g.a x ↔ x = g.c := by
    constructor
    · rintro (h | ⟨_, h⟩)
      · exact (many ⟨_, h⟩).elim
      · exact unique g h short
    · rintro rfl
      exact Or.inr ⟨many, short⟩
  have key (y : V) (last : Last g p y) (read : Read g y x ↔ x = g.c) :
      (∃ f, Last g p f ∧ Read g f x) ↔ x = g.c := by
    constructor
    · rintro ⟨f, hf, hx⟩
      by_cases h : f = y
      · subst f
        exact read.mp hx
      · exact False.elim (Nat.lt_asymm (last.2 f h) (hf.2 y (Ne.symm h)))
    · exact fun h => ⟨y, last, read.mpr h⟩
  by_cases h : g.pos p ≤ g.L
  · exact key _ ((forced g p).1 h) viaB
  · exact key _ ((forced g p).2 (by omega)) viaA

#print axioms forced
#print axioms layers
#print axioms recover

end Start
