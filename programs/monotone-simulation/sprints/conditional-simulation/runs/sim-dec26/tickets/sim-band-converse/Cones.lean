import Std

/- Local monotone interpolation for a signed promise. -/
namespace Cone

def clamp (r c : Nat) (a v d b : Prop) [Decidable a] [Decidable v]
    [Decidable d] [Decidable b] : Nat :=
  if a ∨ v then
    if d ∨ ¬b then c else max c r
  else
    if d ∨ ¬b then min c r else r

theorem interpolates (r c t f fd fv : Nat) (a v d b : Prop)
    [Decidable a] [Decidable v] [Decidable d] [Decidable b]
    (ha : a → f = 1) (hb : ¬b → f = 0) (hd : d → fd = f) (hv : v → fv = f) :
    t ≤ 2 * clamp r c a v d b + f ↔
      (a ∧ t ≤ 2 * c + 1) ∨ (v ∧ t ≤ 2 * c + fv) ∨
      (t ≤ 2 * r + f ∧ (¬d ∨ t ≤ 2 * c + fd) ∧ (b ∨ t ≤ 2 * c)) := by
  by_cases ha' : a <;> by_cases hv' : v <;> by_cases hd' : d <;> by_cases hb' : b <;>
    simp [clamp, ha', hv', hd', hb'] at * <;> omega

theorem anchor (r c : Nat) (a v d b : Prop)
    [Decidable a] [Decidable v] [Decidable d] [Decidable b]
    (h : (a ∧ d) ∨ (¬b ∧ v)) : clamp r c a v d b = c := by
  have s : a ∨ v := by rcases h with h | h <;> simp [h]
  have u : d ∨ ¬b := by rcases h with h | h <;> simp [h]
  simp [clamp, s, u]

theorem firstDown (rx ry fx : Nat) (h : rx ≤ ry) (low : ry = 0)
    (bit : fx ≤ 1) : (1 ≤ 2 * rx + fx ↔ fx = 1) := by omega

theorem lastUp (rx ry fy m : Nat) (h : rx ≤ ry) (bound : ry ≤ m) (high : rx = m)
    (bit : fy ≤ 1) : (2 * m + 1 ≤ 2 * ry + fy ↔ fy = 1) := by omega

theorem fullSteps (a b : Nat → Nat) (k : Nat)
    (pairs : ∀ i, i < k → a i < b i)
    (chain : ∀ i, i+1 < k → b i ≤ a (i+1))
    (bound : ∀ i, i < k → b i ≤ k)
    : ∀ i, i < k → a i = i ∧ b i = i+1 := by
  have lo : ∀ i, i < k → i ≤ a i := by
    intro i
    induction i with
    | zero => intro; omega
    | succ i ih =>
      intro h
      specialize ih (by omega)
      have := pairs i (by omega)
      have := chain i h
      omega
  have hi : ∀ j i, i+j+1 = k → b i ≤ i+1 := by
    intro j
    induction j with
    | zero =>
      intro i e
      have := bound i (by omega)
      omega
    | succ j ih =>
      intro i e
      specialize ih (i+1) (by omega)
      have := pairs (i+1) (by omega)
      have := chain i (by omega)
      omega
  intro i h
  have := lo i h
  have := hi (k-i-1) i (by omega)
  have := pairs i h
  omega

/-- Existence of one consistent binary choice for the eliminated position.
    Includes empty index types and comparisons of a position to itself. -/
theorem twoChoices {I : Type} (ok : I → Bool → Prop) :
    (∃ z, ∀ i, ok i z) ↔ ∀ i j, ∃ z, ok i z ∧ ok j z := by
  constructor
  · rintro ⟨z, h⟩ i j
    exact ⟨z, h i, h j⟩
  · intro pairs
    by_cases all : ∀ i, ok i false
    · exact ⟨false, all⟩
    · obtain ⟨i, hi⟩ := Classical.not_forall.mp all
      refine ⟨true, fun j => ?_⟩
      obtain ⟨z, h, hj⟩ := pairs i j
      cases z
      · exact (hi h).elim
      · exact hj

#print axioms interpolates
#print axioms anchor
#print axioms firstDown
#print axioms lastUp
#print axioms fullSteps
#print axioms twoChoices
end Cone
