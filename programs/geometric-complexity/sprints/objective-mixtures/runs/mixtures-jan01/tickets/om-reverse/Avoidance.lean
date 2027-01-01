import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.SymmDiff
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Checks for the barrier from ambient facets avoiding fixed target winners.
Construction of the historical faces and passage from a lift are by hand. -/
namespace Avoidance
open Finset
open scoped symmDiff

abbrev Word (p : ℕ) := Finset (Fin p)
variable {p : ℕ}

/-- Each outside slice has a linear term minus the square of the weight
after normalizing the common strictly negative pair coefficient to -2. -/
noncomputable def gap (h : ℝ) (l : Fin p → ℝ) (x : Word p) :=
  h + (∑ i ∈ x, l i) - (x.card : ℝ)^2

theorem unique_weight {h : ℝ} {l : Fin p → ℝ}
    (hn : ∀ x, 0 ≤ gap h l x) {a b : Word p}
    (ha : gap h l a = 0) (hb : gap h l b = 0)
    (he : a.card = b.card) : a = b := by
  have hu := hn (a ∪ b)
  have hi := hn (a ∩ b)
  have H : ((a ∪ b).card : ℝ) + (a ∩ b).card = (a.card : ℝ) + b.card := by
    exact_mod_cast card_union_add_card_inter a b
  have hs := sum_union_inter (f := l) (s₁ := a) (s₂ := b)
  unfold gap at ha hb hu hi
  rw [← he] at hb H
  have hsquare : ((a ∪ b).card : ℝ)^2 + ((a ∩ b).card : ℝ)^2 ≤
      2 * (a.card : ℝ)^2 := by linarith
  have hle : (a ∪ b).card ≤ a.card := by
    by_contra! hlt
    have hp : (0 : ℝ) < (a ∪ b).card - (a.card : ℝ) :=
      sub_pos.mpr (Nat.cast_lt.mpr hlt)
    have hh : ((a ∩ b).card : ℝ) = 2 * a.card - (a ∪ b).card := by linarith
    rw [hh] at hsquare
    nlinarith [pow_pos hp 2]
  exact (eq_of_subset_of_card_le subset_union_left hle).trans
    (eq_of_subset_of_card_le subset_union_right (hle.trans he.le)).symm

/-- At most p+1 common coordinate flips can put a particular word on
one facet, even when the other slice coefficients depend on the word. -/
theorem switch_count {h : ℝ} {l : Fin p → ℝ}
    (hn : ∀ x, 0 ≤ gap h l x) (w : Word p) (S : Finset (Word p))
    (hs : ∀ v ∈ S, gap h l (w ∆ v) = 0) : S.card ≤ p + 1 := by
  rw [← card_range (p+1)]
  apply card_le_card_of_injOn (fun v => (w ∆ v).card)
  · intro v _
    apply mem_range.mpr
    have hu := card_le_card (subset_univ (w ∆ v))
    rw [card_univ, Fintype.card_fin] at hu
    omega
  · intro v hv u hu he
    have heq := unique_weight hn (hs v hv) (hs u hu) he
    simpa only [symmDiff_symmDiff_cancel_left] using
      congrArg (fun x => w ∆ x) heq

/-- Average over flips only after fixing the full list of forbidden
incidences for each facet. -/
theorem common_switch {ι : Type*} (F : Finset ι)
    (bad : ι → Finset (Word p)) (B : ℕ)
    (hb : ∀ i ∈ F, (bad i).card ≤ B) (hB : 2 * B ≤ 2 ^ p) :
    ∃ v, F.card ≤ 2 * (F.filter (fun i => v ∉ bad i)).card := by
  let count := fun v => (F.filter (fun i => v ∈ bad i)).card
  have total : (∑ v, count v) ≤ F.card * B := by
    unfold count
    simp only [card_filter]
    rw [sum_comm]
    calc
      _ = ∑ i ∈ F, (bad i).card := by
        apply sum_congr rfl
        intro i _
        rw [← card_filter]
        simp
      _ ≤ ∑ _i ∈ F, B := sum_le_sum hb
      _ = _ := by simp
  obtain ⟨v, _, hv⟩ := exists_min_image univ count univ_nonempty
  have low : (2^p) * count v ≤ F.card * B := by
    have H := (sum_le_sum (fun u h => hv u h)).trans total
    simpa using H
  have hmul : 2 ^ p * (2 * count v) ≤ 2 ^ p * F.card := by
    calc
      _ = 2 * (2 ^ p * count v) := by ring
      _ ≤ 2 * (F.card * B) := Nat.mul_le_mul_left _ low
      _ = (2 * B) * F.card := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ hB
  have hle := Nat.le_of_mul_le_mul_left hmul (by exact Nat.two_pow_pos p)
  have split : count v + (F.filter (fun i => v ∉ bad i)).card = F.card :=
    by
      unfold count
      exact filter_card_add_filter_neg_card_eq_card (s := F) (fun i => v ∈ bad i)
  exact ⟨v, by omega⟩

/-- At one column (x,q), the source support vanishes. For the second
row compare at (y,q) with y target-tight there. Its translation loss
and its word-independent factors need not vanish at q. -/
theorem support_order {ι : Type*} (S T : Finset ι) (f g a b : ι → ℝ)
    (hST : T ⊆ S) (ha : ∀ i ∈ S, 0 < a i) (hb : ∀ i ∈ T, 0 ≤ b i)
    (hf : ∀ i, 0 ≤ f i) (hg : ∀ i, 0 ≤ g i)
    (r v t d : ℝ) (hr : 0 ≤ r) (hd : 0 ≤ d)
    (hs : r + ∑ i ∈ S, a i * f i = 0)
    (hx : v + ∑ i ∈ T, b i * f i = d + t)
    (hy : v + ∑ i ∈ T, b i * g i = t) : d = 0 := by
  have nn : ∀ i ∈ S, 0 ≤ a i * f i :=
    fun i hi => mul_nonneg (ha i hi).le (hf i)
  have z : ∑ i ∈ S, a i * f i = 0 := by linarith [sum_nonneg nn]
  have z' : ∑ i ∈ T, b i * f i = 0 := by
    apply sum_eq_zero
    intro i hi
    have hi' := hST hi
    have h := (sum_eq_zero_iff_of_nonneg nn).mp z i hi'
    rw [(mul_eq_zero.mp h).resolve_left (ha i hi').ne', mul_zero]
  have gg : 0 ≤ ∑ i ∈ T, b i * g i :=
    sum_nonneg (fun i hi => mul_nonneg (hb i hi) (hg i))
  linarith

#print axioms unique_weight
#print axioms switch_count
#print axioms common_switch
#print axioms support_order
end Avoidance
