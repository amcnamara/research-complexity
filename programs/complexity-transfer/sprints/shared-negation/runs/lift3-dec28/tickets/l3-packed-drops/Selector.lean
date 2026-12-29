import Mathlib.Data.Nat.Basic

/-!
The network below can be unfolded for the proof while sharing physical
nodes. Leaves can return any bit when read at an incorrect rank.
-/
namespace Drops

inductive Circuit where
  | leaf (rank : ℕ) (answer : ℕ → Prop)
  | hi (x y : Circuit)
  | lo (x y : Circuit)

def rank : Circuit → ℕ
  | .leaf r _ => r
  | .hi x y => max (rank x) (rank y)
  | .lo x y => min (rank x) (rank y)

def readAt (d : ℕ) : Circuit → Prop
  | .leaf _ f => f d
  | .hi x y => (d ≤ rank x ∧ readAt d x) ∨ (d ≤ rank y ∧ readAt d y)
  | .lo x y => (d < rank x ∨ readAt d x) ∧ (d < rank y ∨ readAt d y)

def CorrectLeaves (H : ℕ) (goal : Prop) : Circuit → Prop
  | .leaf r f => 1 ≤ r → r ≤ H → (f r ↔ goal)
  | .hi x y => CorrectLeaves H goal x ∧ CorrectLeaves H goal y
  | .lo x y => CorrectLeaves H goal x ∧ CorrectLeaves H goal y

theorem ties {d H : ℕ} {goal : Prop} (hd : 1 ≤ d) (hu : d ≤ H)
    (c : Circuit) (good : CorrectLeaves H goal c) (hr : rank c = d) :
    readAt d c ↔ goal := by
  induction c with
  | leaf r f =>
    simp only [rank] at hr
    subst r
    exact good hd hu
  | hi x y ix iy =>
    rw [rank] at hr
    rw [CorrectLeaves] at good
    rw [readAt]
    have hx := ix good.1
    have hy := iy good.2
    constructor
    · rintro (⟨hx', h⟩ | ⟨hy', h⟩)
      · exact (hx (by omega)).mp h
      · exact (hy (by omega)).mp h
    · intro h
      by_cases e : rank x = d
      · exact Or.inl ⟨by omega, (hx e).mpr h⟩
      · have e' : rank y = d := by omega
        exact Or.inr ⟨by omega, (hy e').mpr h⟩
  | lo x y ix iy =>
    rw [rank] at hr
    rw [CorrectLeaves] at good
    rw [readAt]
    have hx := ix good.1
    have hy := iy good.2
    constructor
    · intro h
      by_cases e : rank x = d
      · exact (hx e).mp (h.1.resolve_left (by omega))
      · have e' : rank y = d := by omega
        exact (hy e').mp (h.2.resolve_left (by omega))
    · intro h
      constructor
      · by_cases e : rank x = d
        · exact Or.inr ((hx e).mpr h)
        · exact Or.inl (by omega)
      · by_cases e : rank y = d
        · exact Or.inr ((hy e).mpr h)
        · exact Or.inl (by omega)

/-- One projected join adds four fields. A single deletion ties the top
    but deleting the batch gives a unit drop. -/
theorem four_fields {u r residue : ℕ} (h : 4 ≤ residue) (h' : residue < 4*u)
    (R : ℕ) (e : R = 4*u*(r+1) + residue) :
    R / (4*u) = r+1 ∧ (R-4) / (4*u) = r+1 ∧ (R-4*u) / (4*u) = r := by
  have hpos : 0 < 4*u := by omega
  have e1 : R = residue + 4*u*(r+1) := by omega
  have e2 : R-4 = (residue-4) + 4*u*(r+1) := by omega
  have e3 : R-4*u = residue + 4*u*r := by
    rw [Nat.mul_succ] at e
    omega
  rw [e2, e3, e1]
  simp only [Nat.add_mul_div_left _ _ hpos, Nat.div_eq_of_lt h',
    Nat.div_eq_of_lt (show residue - 4 < 4*u from by omega), Nat.zero_add, and_self]

/-- Any two charged unit drops at distinct places on the same numerical
    chain are disjoint, even if they occur in different products. -/
theorem joined_ranges {a b c d i j M p q k : ℕ} (hi : i < M) (hj : j < M)
    (ha : a + 1 = b) (hc : c + 1 = d)
    (hs : b + (M * p + i) = k) (ht : d + (M * q + j) = k)
    (common : ∃ e, a < e ∧ e ≤ b ∧ c < e ∧ e ≤ d) : p = q ∧ i = j := by
  obtain ⟨e, he⟩ := common
  have eq : M * p + i = M * q + j := by omega
  have less (x y : ℕ) (lt : x < y) : M * x + M ≤ M * y := by
    rw [← Nat.mul_succ]
    exact Nat.mul_le_mul_left M lt
  have same : p = q := by
    rcases Nat.lt_trichotomy p q with lt | eq' | gt
    · have := less p q lt
      omega
    · exact eq'
    · have := less q p gt
      omega
  subst q
  exact ⟨rfl, by omega⟩

#print axioms ties
#print axioms four_fields
#print axioms joined_ranges
end Drops
