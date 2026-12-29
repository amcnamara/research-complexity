import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace OffIndex

/-- Two distinct singleton masks omit the port. At least one has positive
    exterior rank when the sum of the two active ranks is at most the total. -/
theorem zeroIndex (p : Prop) (a b r : ℕ) (live : 0 < r) (disjoint : a + b ≤ r) :
    ((a < r ∧ p) ∨ (b < r ∧ p)) ↔ p := by
  constructor
  · rintro (⟨_,hp⟩ | ⟨_,hp⟩) <;> exact hp
  · intro hp
    by_cases h : a < r
    · exact Or.inl ⟨h,hp⟩
    · exact Or.inr ⟨by omega,hp⟩

def rail (h e : ℕ) (absent port : Prop) :=
  (h ≤ e ∧ absent) ∨ (h < e ∧ port)

theorem below (h e : ℕ) (a p : Prop) (lt : e < h) : ¬ rail h e a p := by
  unfold rail
  simp [Nat.not_le.mpr lt, Nat.not_lt.mpr (Nat.le_of_lt lt)]

theorem matched (h : ℕ) (a p : Prop) : rail h h a p ↔ a := by
  simp [rail]

theorem escapes (h e : ℕ) (lt : h < e) (p : Prop) :
    rail h e False p ↔ p := by
  simp [rail, lt]

variable {I : Type}

/-- At strict surplus the conjunction fills precisely a full group.
    The geometric identification of the simultaneous unit directions
    with full dimension is separate. -/
theorem fill (e : I → ℕ) (dirs : I → Prop) (p : Prop)
    (high : ∀ i, 1 < e i) :
    (∀ i, rail 1 (e i) (dirs i) p) ↔ (p ∨ ∀ i, dirs i) := by
  constructor
  · intro hh
    by_cases hit : p
    · exact Or.inl hit
    · exact Or.inr (fun i => ((hh i).resolve_right (fun v => hit v.2)).2)
  · rintro (h | h) i
    · exact Or.inr ⟨high i,h⟩
    · exact Or.inl ⟨Nat.le_of_lt (high i),h i⟩

/-- At a real interval index, equality can occur on a required positive.
    The active threshold covers equality. -/
theorem covered (a t w e : ℕ) (port direction : Prop)
    (yes : port) (rank : a ≤ w + e) (range : t ≤ a) :
    t ≤ w ∨ rail (a-t) e direction port := by
  by_cases hit : t ≤ w
  · exact Or.inl hit
  · exact Or.inr (Or.inr ⟨by omega, yes⟩)

/-- The next threshold above the active score is available, including
    when the exterior has reached its capacity. -/
theorem next (a g w e cap d : ℕ) (positive : d < a)
    (deficit : w < d) (rank : a ≤ w + e)
    (top : w + e ≤ a + g) (fits : e ≤ cap) :
    let t := w + 1
    let h := a - t
    t ≤ d ∧ 0 < h ∧ h < cap ∧ h < e ∧ e ≤ h + (g+1) := by
  dsimp
  omega

theorem recover (h e t w : I → ℕ) (absent : I → Prop) (port : Prop)
    (always : ∀ i, t i ≤ w i ∨ h i < e i)
    (block : ∃ i, w i < t i ∧ ¬ absent i) :
    (∀ i, t i ≤ w i ∨ rail (h i) (e i) (absent i) port) ↔ port := by
  constructor
  · intro got
    obtain ⟨i,ht,ha⟩ := block
    have r := (got i).resolve_left (Nat.not_le.mpr ht)
    exact (r.resolve_left (fun v => ha v.2)).2
  · intro p i
    rcases always i with guard | strict
    · exact Or.inl guard
    · exact Or.inr (Or.inr ⟨strict,p⟩)

/-- For a pivot in the first column, an equation using it excludes
    the corresponding unit vector from the homogeneous solutions. -/
theorem noUnit (s : Finset I) (b : I) [DecidableEq I] (hb : b ∈ s)
    (x : I → ℕ) (unit : ∀ j, x j = if j = b then 1 else 0) :
    (∑ i ∈ s, x i) % 2 ≠ 0 := by
  rw [Finset.sum_eq_single b]
  · simp [unit]
  · intro j _ neq
    simp [unit, neq]
  · exact fun h => (h hb).elim

/-- A small connected witness misses some chosen singleton. -/
theorem outside [DecidableEq I] (masks support : Finset I)
    (short : support.card < masks.card) : ∃ i ∈ masks, i ∉ support := by
  by_contra h
  have sub : masks ⊆ support := fun i hi =>
    Classical.byContradiction fun miss => h ⟨i,hi,miss⟩
  exact Nat.not_le.mpr short (Finset.card_le_card sub)

#print axioms zeroIndex
#print axioms below
#print axioms matched
#print axioms escapes
#print axioms fill
#print axioms covered
#print axioms next
#print axioms recover
#print axioms noUnit
#print axioms outside
end OffIndex
