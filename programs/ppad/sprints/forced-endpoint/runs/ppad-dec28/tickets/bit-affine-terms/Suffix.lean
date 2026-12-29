import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

/- At a fixed input x, each f_i is the corresponding corrected character
   integral times chi_i(x_i) in the inverse transform. L indexes complete
   frequency tuples and G indexes shifts of one frequency. -/
namespace SuffixTest
open Finset

variable {L G : Type} [Fintype L] [Fintype G] [Nonempty G]
    (f : ℕ → L → ℝ) (shift : ℕ → G → L ≃ L)
    (later : ∀ i j, i < j → ∀ a l, f j (shift i a l) = f j l)

noncomputable def tailSum (n i : ℕ) : ℝ := ∑ l : L, ∏ j ∈ Ico i n, f j l

include later in
theorem peel {n i : ℕ} (hi : i < n) {v : ℝ}
    (row : ∀ l, ∑ a : G, f i (shift i a l) = (Fintype.card G : ℝ) * v) :
    tailSum f n i = v * tailSum f n (i+1) := by
  have hp : (0 : ℝ) < (Fintype.card G : ℝ) := by
    exact_mod_cast Fintype.card_pos
  apply mul_left_cancel₀ hp.ne'
  let g (l : L) := ∏ j ∈ Ico i n, f j l
  let h (l : L) := ∏ j ∈ Ico (i+1) n, f j l
  calc
    _ = ∑ _a : G, ∑ l : L, g l := by simp [g, tailSum]
    _ = ∑ a : G, ∑ l : L, g (shift i a l) := by
      exact sum_congr rfl fun a _ => ((shift i a).sum_comp g).symm
    _ = ∑ l : L, ∑ a : G, f i (shift i a l) * h l := by
      rw [sum_comm]
      refine sum_congr rfl fun l _ => sum_congr rfl fun a _ => ?_
      dsimp [g, h]
      rw [prod_eq_prod_Ico_succ_bot hi]
      congr 1
      exact prod_congr rfl fun j hj => later i j (mem_Ico.mp hj).1 a l
    _ = _ := by simp only [← sum_mul, row, mul_assoc, ← mul_sum, h, tailSum]

/- The first k correct names have no effect on inversion. -/
include later in
theorem prefix_ok {n k : ℕ} (hk : k ≤ n)
    (rows : ∀ i < k, ∀ l, ∑ a : G, f i (shift i a l) = (Fintype.card G : ℝ)) :
    tailSum f n 0 = tailSum f n k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [ih (Nat.le_of_succ_le hk) (fun i hi => rows i (Nat.lt_succ_of_lt hi))]
    simpa using peel f shift later hk (v := 1) (by simpa using rows k (Nat.lt_succ_self k))

/- Inversion on the completely correct word gives one after normalization. -/
include later in
theorem correct {n : ℕ}
    (rows : ∀ i < n, ∀ l, ∑ a : G, f i (shift i a l) = (Fintype.card G : ℝ)) :
    tailSum f n 0 = (Fintype.card L : ℝ) := by
  rw [prefix_ok f shift later (le_refl n) rows]
  simp [tailSum]

/- If the first differing name is live, the inverse is zero even on a
    mixed continuation. The remaining first differences are dead names. -/
include later in
theorem first_live_change {n k : ℕ} (hk : k < n)
    (rows : ∀ i < k, ∀ l, ∑ a : G, f i (shift i a l) = (Fintype.card G : ℝ))
    (bad : ∀ l, ∑ a : G, f k (shift k a l) = 0) :
    tailSum f n 0 = 0 := by
  rw [prefix_ok f shift later hk.le rows]
  simpa using peel f shift later hk (v := 0) (by simpa using bad)

#print axioms correct
#print axioms first_live_change
end SuffixTest
