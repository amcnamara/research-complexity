import Mathlib.Tactic

namespace LiftThree.SoundPairs

/-- The decoding threshold at the actual bin, including both endpoints. -/
theorem decode (a b d r : ℕ) (lo : r * d ≤ b) (hi : b < (r+1)*d)
    (promised : a = b ∨ b+d ≤ a) : (r+1)*d ≤ a ↔ b+d ≤ a := by
  rw [Nat.add_mul, Nat.one_mul] at hi ⊢
  omega

/-- Each odd threshold can be generated without selecting a bin. -/
theorem oddCut (r j a d z : ℕ) (hz : z ≤ 1) (defn : z = 1 ↔ (r+1)*d ≤ a) :
    2*j+1 ≤ 2*r+z ↔ j+1 ≤ r ∨ (j ≤ r ∧ (j+1)*d ≤ a) := by
  by_cases h : j = r
  · subst j
    omega
  · omega

/-- Hits are counted with multiplicity even when tests are repeated. -/
theorem countHits {ι : Type} (s : Finset ι) (a b : ι → ℕ) (sub : ∀ i, b i ≤ a i) :
    (∑ i ∈ s, b i) + (∑ i ∈ s, (a i - b i)) = ∑ i ∈ s, a i := by
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => Nat.add_sub_of_le (sub i)

/-- Along any descending path every new hit is paid for by a one-time
    crossing or by an exception on a step that starts below the veto. -/
theorem charge (n : ℕ) (v h e : ℕ → ℕ) (mono : ∀ i, v (i+1) ≤ v i)
    (unit : ∀ i, h i ≤ 1) (hit : ∀ i, h i = 1 → v (i+1) = 0)
    (exc : ∀ i, v i = 0 → h i ≤ e i) :
    (∑ i ∈ Finset.range n, h i) + v n ≤ v 0 + ∑ i ∈ Finset.range n, e i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    have := mono n
    have := unit n
    have := hit n
    have := exc n
    omega

#print axioms decode
#print axioms oddCut
#print axioms countHits
#print axioms charge

end LiftThree.SoundPairs
