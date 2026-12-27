import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Card

/- Finite implications used in the three common-cut arguments.
   The host embeddings and the certificate hypotheses are external. -/
namespace CommonCut
open Finset

/-- The score budget in one mesh cell. The second bound on each entry
is expressed as the error for the entire matched group. -/
theorem mesh {ℓ h d : ℕ} {W new old γ : ℚ}
    (hw : 0 ≤ W) (width : h ≤ ℓ + d - 1) (hd : 0 < d)
    (baseline : (ℓ : ℚ) * γ ≤ old)
    (paired : new ≤ (ℓ : ℚ) * γ + W + ((h : ℚ) - ℓ) * W) :
    new ≤ old + (d : ℚ) * W := by
  have room : (h : ℚ) + 1 ≤ ℓ + (d : ℚ) := by
    exact_mod_cast (show h + 1 ≤ ℓ + d by omega)
  linarith [mul_le_mul_of_nonneg_right room hw]

/-- After padding has covered the two endpoint score errors, the
adjacent-rank certificates squeeze the entire new vector. -/
theorem squeeze {ι : Type} {a r : ℕ}
    (lo hi mid trial err : ι → ℚ) (L U : Set ι)
    (left : ∀ i ∈ L, lo i + err i ≤ mid i)
    (right : ∀ i ∈ U, mid i + err i ≤ hi i)
    (minus : ∀ i ∈ L, mid i ≤ trial i + err i)
    (plus : ∀ i ∈ U, trial i ≤ mid i + err i)
    (lower : (∀ i ∈ L, lo i ≤ trial i) → a ≤ r)
    (upper : (∀ i ∈ U, trial i ≤ hi i) → r ≤ a) : r = a := by
  apply le_antisymm
  · exact upper fun i h => (plus i h).trans (right i h)
  · exact lower fun i h =>
      le_of_add_le_add_right ((left i h).trans (minus i h))

/-- A saved high no, or a restored high reference in a failed trial
with low yes, excludes all future opposite-side crossings. -/
theorem once (N : ℕ) (bad : Finset ℕ) (cut saved lo : ℕ → ℕ)
    (active : ∀ i < N, cut i ∈ bad)
    (paid : ∀ i < N, cut i ≤ saved i)
    (keep : ∀ i j, i < j → j < N → saved i ≤ lo j)
    (split : ∀ i < N, lo i < cut i) : N ≤ bad.card := by
  have mono : ∀ i j, i < j → j < N → cut i < cut j := by
    intro i j hij hj
    exact lt_of_le_of_lt ((paid i (lt_trans hij hj)).trans (keep i j hij hj)) (split j hj)
  have inj : Set.InjOn cut ↑(range N) := by
    intro i hi j hj eq
    have ai := mem_range.mp hi
    have aj := mem_range.mp hj
    rcases lt_trichotomy i j with h | h | h
    · exact False.elim ((mono i j h aj).ne eq)
    · exact h
    · exact False.elim ((mono j i h ai).ne eq.symm)
  have sub : (range N).image cut ⊆ bad := by
    intro z hz
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hz
    exact active i (mem_range.mp hi)
  have h := card_le_card sub
  rwa [card_image_of_injOn inj, card_range] at h

/-- The number of integer exit intervals meeting a succession of
ordered rank windows. The arrays give the first and last exit indices
at a single depth. Singleton windows and repeated endpoints are legal. -/
theorem exitCount (N : ℕ) (l h : ℕ → ℕ)
    (valid : ∀ j < N, l j ≤ h j)
    (order : ∀ j < N, h j ≤ l (j+1)) :
    (∑ j ∈ range N, (h j + 1 - l j)) + l 0 ≤ l N + N := by
  induction N with
  | zero => simp
  | succ n ih =>
    have a := ih (fun j hj => valid j (by omega)) (fun j hj => order j (by omega))
    have b := valid n (by omega)
    have c := order n (by omega)
    rw [sum_range_succ]
    omega

/-- Sum of the skipped lengths after the per-exit estimates. The
overlap price is absorbed just once per block, across all heights. -/
theorem blockPrice (k N m : ℕ) (price hits count : ℕ → ℕ)
    (bill : N*m ≤ ∑ i ∈ range k, hits i * price i)
    (depth : ∀ i < k, hits i ≤ count i + N)
    (room : 2 * (∑ i ∈ range k, price i) ≤ m) :
    N*m ≤ 2 * (∑ i ∈ range k, count i * price i) := by
  have b : N*m ≤ ∑ i ∈ range k, (count i + N)*price i :=
    bill.trans (sum_le_sum fun i hi =>
      Nat.mul_le_mul_right _ (depth i (mem_range.mp hi)))
  simp_rw [Nat.add_mul] at b
  rw [sum_add_distrib, ← mul_sum] at b
  have cap : 2 * (N * ∑ i ∈ range k, price i) ≤ N*m := by
    rw [mul_left_comm]
    exact Nat.mul_le_mul_left _ room
  omega

/-- Deterministic part of the stopping-time calculation. At a fixed
history let the gaps be zeros between successive hits, including the
two end gaps. The mass of each gap is equal by exchangeability. -/
theorem waitCost (g d u : ℕ) (mass : ℕ → ℚ)
    (hd : d ≤ g) (same : ∀ i ≤ g, mass i = mass 0)
    (budget : (∑ i ∈ range (g+1), mass i) + g = (u : ℚ)) :
    ((d : ℚ) + ∑ i ∈ range d, mass i) * ((g : ℚ)+1) = d * ((u : ℚ)+1) := by
  have total (t : ℕ) (ok : t ≤ g+1) :
      (∑ i ∈ range t, mass i) = (t : ℚ)*mass 0 := by
    calc
      _ = ∑ _i ∈ range t, mass 0 :=
        sum_congr rfl fun i hi => same i (by have := mem_range.mp hi; omega)
      _ = _ := by simp
  rw [total (g+1) (le_refl _), Nat.cast_add, Nat.cast_one] at budget
  rw [total d (by omega), ← budget]
  ring

/-- Two complementary no counts and two complementary yes counts
cannot be separated by one ordered rank if the physical overlap is
at least two bins. This formulation handles bins of arbitrary width. -/
theorem fourWords (n₁ n₂ y₁ y₂ D a : ℕ) (pos : 0 < D)
    (overlap : y₁ + y₂ + 2*D ≤ n₁ + n₂)
    (low₁ : n₁ / D ≤ a) (low₂ : n₂ / D ≤ a)
    (high₁ : a ≤ y₁ / D) (high₂ : a ≤ y₂ / D) : False := by
  have hn₁ := (Nat.div_lt_iff_lt_mul pos).mp (Nat.lt_succ_of_le low₁)
  have hn₂ := (Nat.div_lt_iff_lt_mul pos).mp (Nat.lt_succ_of_le low₂)
  have hy₁ := (Nat.le_div_iff_mul_le pos).mp high₁
  have hy₂ := (Nat.le_div_iff_mul_le pos).mp high₂
  rw [Nat.succ_mul] at hn₁ hn₂
  omega

end CommonCut

#print axioms CommonCut.mesh
#print axioms CommonCut.squeeze
#print axioms CommonCut.once
#print axioms CommonCut.exitCount
#print axioms CommonCut.blockPrice
#print axioms CommonCut.waitCost
#print axioms CommonCut.fourWords
