import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Ring

/- A finite prefix uses all readers active by its end.
An inactive coordinate or an unscored round has increment zero. -/
namespace ForcedBit

variable {I : Type} [Fintype I]

def energy (z : I → ℤ) : ℤ := ∑ j, z j ^ 2

theorem energyStep (z w : I → ℤ) (hsize : ∀ j, w j ^ 2 ≤ 1)
    (hdot : (∑ j, z j * w j) ≤ 0) :
    energy (fun j => z j + w j) ≤ energy z + Fintype.card I := by
  have hw : (∑ j, w j ^ 2) ≤ (Fintype.card I : ℤ) := by
    calc
      _ ≤ ∑ _j : I, (1 : ℤ) := Finset.sum_le_sum fun j _ => hsize j
      _ = _ := by simp
  have expand : energy (fun j => z j + w j) =
      energy z + (∑ j, z j * w j) + (∑ j, z j * w j) + ∑ j, w j ^ 2 := by
    simp only [energy, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [expand]
  omega

/-- The imbalance of every reader over its scored rounds. -/
theorem scoreBound (z w : ℕ → I → ℤ) (T : ℕ) (start : ∀ j, z 0 j = 0)
    (step : ∀ i < T, ∀ j, z (i+1) j = z i j + w i j)
    (small : ∀ i < T, ∀ j, w i j ^ 2 ≤ 1)
    (control : ∀ i < T, (∑ j, z i j * w i j) ≤ 0) (j : I) :
    z T j ^ 2 ≤ (T : ℤ) * Fintype.card I := by
  have bound : ∀ i ≤ T, energy (z i) ≤ (i : ℤ) * Fintype.card I := by
    intro i
    induction i with
    | zero =>
      intro _
      simp [energy, start]
    | succ i ih =>
      intro hi
      have lt : i < T := hi
      have eq : z (i+1) = fun j => z i j + w i j := funext (step i lt)
      rw [eq]
      apply le_trans (energyStep (z i) (w i) (small i lt) (control i lt))
      rw [Nat.cast_succ, add_mul, one_mul]
      exact add_le_add_right (ih lt.le) _
  apply le_trans _ (bound T le_rfl)
  exact Finset.single_le_sum (f := fun k => z T k ^ 2)
    (fun k _ => sq_nonneg _) (Finset.mem_univ j)

/-- If at most half the surviving tapes pass each round, a catalogue
of fewer than 2^t tapes is empty after t rounds. -/
theorem eliminate (n : ℕ → ℕ) (t : ℕ) (start : n 0 < 2^t)
    (halve : ∀ i < t, 2 * n (i + 1) ≤ n i) : n t = 0 := by
  have h : ∀ i ≤ t, 2^i * n i ≤ n 0 := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro hi
      rw [pow_succ, mul_assoc]
      exact le_trans (Nat.mul_le_mul_left _ (halve i hi)) (ih (by omega))
  by_contra hne
  have hbad := lt_of_le_of_lt (h t le_rfl) start
  exact (Nat.not_le_of_gt hbad) (Nat.le_mul_of_pos_right _ (by omega))

#print axioms energyStep
#print axioms scoreBound
#print axioms eliminate

end ForcedBit
