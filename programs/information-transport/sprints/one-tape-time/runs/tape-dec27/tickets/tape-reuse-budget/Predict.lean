import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

namespace GridBudget
open Finset
abbrev Word (k : ℕ) := Fin k → Bool
variable {k B : ℕ}

def errors (b c : Word k) : Finset (Fin k) := univ.filter fun i => b i ≠ c i

def predict (s : Fin k → Bool → ℕ) : Word k :=
  fun i => decide (s i true < s i false)

/-- Sum the per-block expansion bills already totaled over a common set
    of offsets. N is the product of the tile width and the block size. -/
theorem errorCost (N : ℕ) (s : Fin k → Bool → ℕ) (r : Fin k → ℕ)
    (h : ∀ i, N ≤ 448 * (s i false + s i true + r i)) (b : Word k) :
    (errors b (predict s)).card * N ≤ 448 * (2 * (∑ i, s i (b i)) + ∑ i, r i) := by
  have point (i : Fin k) :
      (if b i ≠ predict s i then N else 0) ≤ 448 * (2 * s i (b i) + r i) := by
    split
    · rename_i ne
      have hx := h i
      unfold predict at ne
      cases e : b i <;> simp [e] at ne <;> omega
    · exact Nat.zero_le _
  have z := sum_le_sum (s := univ) (fun i _ => point i)
  rw [← sum_filter, sum_const, nsmul_eq_mul, ← mul_sum, sum_add_distrib,
      ← mul_sum] at z
  exact z

def masks (k d : ℕ) : Finset (Finset (Fin k)) :=
  (range (d+1)).biUnion fun j => powersetCard j univ

def flip (u : Word k) (T : Finset (Fin k)) : Word k :=
  fun i => if i ∈ T then !(u i) else u i

theorem recover (u b : Word k) : flip u (errors b u) = b := by
  funext i
  simp only [flip, errors, mem_filter, mem_univ, true_and]
  cases b i <;> cases u i <;> decide

theorem cover (d : ℕ) (P : Word B → Word k) (S : Finset (Word k))
    (h : ∀ b ∈ S, ∃ w, (errors b (P w)).card ≤ d) :
    S.card ≤ 2^B * ∑ j ∈ range (d+1), Nat.choose k j := by
  classical
  have vol : (masks k d).card ≤ ∑ j ∈ range (d+1), Nat.choose k j := by
    unfold masks
    refine card_biUnion_le.trans ?_
    simp [card_powersetCard]
  let ball := fun w => (masks k d).image (flip (P w))
  have sub : S ⊆ univ.biUnion ball := by
    intro b hb
    obtain ⟨w, near⟩ := h b hb
    refine mem_biUnion.mpr ⟨w, mem_univ _, mem_image.mpr ⟨errors b (P w), ?_, recover _ _⟩⟩
    exact mem_biUnion.mpr ⟨_, mem_range.mpr (Nat.lt_succ_of_le near),
      mem_powersetCard.mpr ⟨subset_univ _, rfl⟩⟩
  refine (card_le_card sub).trans (card_biUnion_le.trans ?_)
  have bound := sum_le_sum (s := (univ : Finset (Word B)))
    (f := fun w => (ball w).card) (g := fun _ => (masks k d).card) (fun _ _ => card_image_le)
  refine bound.trans ?_
  simpa [Word, Fintype.card_fun] using (Nat.mul_le_mul_left (2^B) vol :
    2^B * (masks k d).card ≤ 2^B * _)

/-- One potential history per padded binary string. The hypotheses are
    needed only for histories of the covered selectors. Ties predict zero. -/
theorem predictorCover (N d : ℕ) (s : Word B → Fin k → Bool → ℕ)
    (r : Word B → Fin k → ℕ) (S : Finset (Word k))
    (witness : ∀ b ∈ S, ∃ w,
      (∀ i, N ≤ 448 * (s w i false + s w i true + r w i)) ∧
      448 * (2 * (∑ i, s w i (b i)) + ∑ i, r w i) < (d+1)*N) :
    S.card ≤ 2^B * ∑ j ∈ range (d+1), Nat.choose k j := by
  apply cover d (fun w => predict (s w)) S
  intro b hb
  obtain ⟨w,expansion,cost⟩ := witness b hb
  exact ⟨w, Nat.lt_succ_iff.mp (Nat.lt_of_mul_lt_mul_right
    ((errorCost N (s w) (r w) expansion b).trans_lt cost))⟩

#print axioms predictorCover
end GridBudget
