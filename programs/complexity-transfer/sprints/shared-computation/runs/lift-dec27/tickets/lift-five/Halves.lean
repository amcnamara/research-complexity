import Std

/- Only the fixed slots of a nonempty zero cylinder appear in "needs".
   Coordinates of repeated tables impose no restrictions on the row. -/
namespace Halves

variable {I C : Type} (live short : C → Prop) (needs : C → I → Bool → Prop)

def hit (a : I → Bool) (c : C) :=
  live c ∧ ∀ i b, needs c i b → a i = b

def occurs (i : I) (b : Bool) := ∃ c, live c ∧ needs c i b

/-- Any row missing the long cylinders gives a short cylinder, all of
    whose requested values also occur with their opposite somewhere.
    The proof also permits an empty remaining scope. -/
theorem shortConflict (covers : ∀ a, ∃ c, hit live needs a c)
    (a : I → Bool) (avoids : ∀ c, hit live needs a c → short c) :
    ∃ c, live c ∧ short c ∧ ∀ i b, needs c i b → occurs live needs i (!b) := by
  classical
  let p := occurs live needs
  let w := fun i => if p i true then (if p i false then a i else false) else true
  obtain ⟨c,hc,h⟩ := covers w
  have retain (i : I) (b : Bool) (he : needs c i b) :
      a i = b ∧ p i (!b) := by
    have hw := h i b he
    have hp : p i b := ⟨c,hc,he⟩
    cases b with
    | false =>
      by_cases e : p i true
      · exact ⟨by simpa [w,hp,e] using hw,e⟩
      · simp [w,e] at hw
    | true =>
      by_cases e : p i false
      · exact ⟨by simpa [w,hp,e] using hw,e⟩
      · simp [w,e,hp] at hw
  exact ⟨c,hc,avoids c ⟨hc,fun i b e => (retain i b e).1⟩,
    fun i b e => (retain i b e).2⟩

/-- A fixed half uses either its own four slots or two quarters.
    A leaf points into a real block and exposes only that row's tuple. -/
abbrev Port (C : Type) := C × (Fin 3 → Bool)

def choose (s : C → Fin 3 → I) (a : I → Bool) (c : C) : Port C :=
  (c,fun t => a (s c t))

def total (s : C → Fin 3 → I) (U : Port C → Prop) :=
  ∀ a, ∃ c, U (choose s a c)

theorem halves (s : C → Fin 3 → I) (U : Port C → Prop) (x : I)
    (left : ∀ a : I → Bool, a x = false → ∃ c, U (choose s a c))
    (right : ∀ a : I → Bool, a x = true → ∃ c, U (choose s a c)) :
    total s U := by
  intro a
  cases h : a x with
  | false => exact left a h
  | true => exact right a h

theorem quarters (s : C → Fin 3 → I) (U : Port C → Prop)
    (x y : I) (b : Bool) (d : Bool → C)
    (i j : Bool → Fin 3) (hx : ∀ e, s (d e) (i e) = x) (hy : ∀ e, s (d e) (j e) = y)
    (reach : ∀ e (t : Fin 3 → Bool), t (i e) = b → t (j e) = e → U (d e,t)) :
    ∀ a : I → Bool, a x = b → ∃ c, U (choose s a c) := by
  intro a ha
  refine ⟨d (a y),reach (a y) (fun k => a (s (d (a y)) k)) ?_ ?_⟩
  · exact (congrArg a (hx (a y))).trans ha
  · exact congrArg a (hy (a y))

theorem budget (l r k : Nat) (hl : l ≤ 4) (hr : r ≤ 4) (h : 8 ≤ l + r + k) :
    (4 - l) + (4 - r) ≤ k := by omega

/-- Two maps on possibly overlapping column classes combine by AND.
    A single deterministic choice is enough on their overlap. -/
theorem combine {W : Type} (P A B f g : W → Prop) (E F : W → W)
    (allowed : W → W → Prop)
    (pos : ∀ u, P u → f u ∧ g u)
    (ha : ∀ y, A y → allowed y (E y) ∧ ¬ f (E y))
    (hb : ∀ y, B y → allowed y (F y) ∧ ¬ g (F y)) :
    ∃ H : W → W, (∀ u, P u → f u ∧ g u) ∧
      ∀ y, A y ∨ B y → allowed y (H y) ∧ ¬ (f (H y) ∧ g (H y)) := by
  classical
  refine ⟨fun y => if A y then E y else F y,pos,?_⟩
  intro y h
  by_cases a : A y
  · simp only [if_pos a]
    exact ⟨(ha y a).1,fun e => (ha y a).2 e.1⟩
  · simp only [if_neg a]
    have b := hb y (h.resolve_left a)
    exact ⟨b.1,fun e => b.2 e.2⟩

#print axioms shortConflict
#print axioms halves
#print axioms quarters
#print axioms budget
#print axioms combine
end Halves
