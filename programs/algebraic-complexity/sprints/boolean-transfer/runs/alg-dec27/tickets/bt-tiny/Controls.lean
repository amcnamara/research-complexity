import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The fixed-pair cancellation in (5), plus the local scalar identities used
in the conversion to nonnegative tables.  All sums and products are finite.
-/

namespace SharedPrefix

open Finset
noncomputable section

variable {I P : Type} [Fintype I] [DecidableEq P]

/-- Disjoint pairs, fewer distinguished locations than pairs. -/
theorem free_pair (p : I × Bool → P) (hp : Function.Injective p)
    (U : Finset P) (h : U.card < Fintype.card I) :
    ∃ i : I, ∀ b : Bool, p (i,b) ∉ U := by
  by_contra! bad
  choose b hb using bad
  let f := fun i => p (i, b i)
  have hf : Function.Injective f := by
    intro i j hij
    exact congrArg Prod.fst (hp hij)
  have sub : univ.image f ⊆ U := by
    intro x hx
    obtain ⟨i, _, rfl⟩ := mem_image.mp hx
    exact hb i
  have le := card_le_card sub
  rw [card_image_of_injective _ hf, card_univ] at le
  exact (Nat.not_le.mpr h) le

def chosen (p : I × Bool → P) (x : I → Bool) : Finset P :=
  univ.image (fun i => p (i, x i))

def weight (x : I → Bool) : ℝ :=
  ∏ i, if x i then (-1 : ℝ) else 1

variable [DecidableEq I]

def turn (i : I) (x : I → Bool) (j : I) : Bool :=
  if j = i then !(x j) else x j

theorem turn_weight (i : I) (x : I → Bool) : weight (turn i x) = -weight x := by
  unfold weight
  rw [← mul_prod_erase _ _ (mem_univ i), ← mul_prod_erase univ
    (fun j => if x j then (-1 : ℝ) else 1) (mem_univ i)]
  have same :
      (∏ j ∈ univ.erase i, if turn i x j then (-1 : ℝ) else 1) =
      ∏ j ∈ univ.erase i, if x j then (-1 : ℝ) else 1 := by
    apply prod_congr rfl
    intro j hj
    simp [turn, (mem_erase.mp hj).1]
  rw [same]
  cases h : x i <;> simp [turn, h]

theorem turn_inter (p : I × Bool → P) (U : Finset P) (i : I)
    (hi : ∀ b : Bool, p (i,b) ∉ U) (x : I → Bool) :
    chosen p (turn i x) ∩ U = chosen p x ∩ U := by
  ext y
  by_cases hy : y ∈ U
  · have e : ∀ j, p (j, turn i x j) = y ↔ p (j, x j) = y := by
      intro j
      by_cases h : j = i
      · subst j
        have ne : ∀ b, p (i, b) ≠ y := by
          intro b he
          exact hi b (he.symm ▸ hy)
        exact iff_of_false (ne _) (ne _)
      · simp [turn, h]
    simp [chosen, hy, e]
  · simp [hy]

/-- Every fixed pairing kills arbitrary top coefficients that are functions
of the intersection with fewer distinguished locations than pairs. -/
theorem paired_cancel (p : I × Bool → P) (hp : Function.Injective p)
    (U : Finset P) (h : U.card < Fintype.card I) (f : Finset P → ℝ) :
    ∑ x : I → Bool, weight x * f (chosen p x ∩ U) = 0 := by
  obtain ⟨i, hi⟩ := free_pair p hp U h
  have inv : Function.Involutive (turn i) := by
    intro x
    funext j
    by_cases hji : j = i <;> simp [turn, hji]
  let e : (I → Bool) ≃ (I → Bool) := ⟨turn i, turn i, inv, inv⟩
  let g := fun x => weight x * f (chosen p x ∩ U)
  have neg : ∀ x, g (e x) = -g x := by
    intro x
    change weight (turn i x) * f (chosen p (turn i x) ∩ U) = -g x
    rw [turn_weight, turn_inter p U i hi, neg_mul]
  have eq := e.sum_comp g
  simp_rw [neg, sum_neg_distrib] at eq
  change ∑ x, g x = 0
  linarith

theorem residual (l : ℕ) (B : ℝ) (hb : B ≤ 1) :
    0 ≤ (l : ℝ) - (if l = 0 then 0 else B) := by
  split
  · simp_all
  · have h : 1 ≤ l := Nat.one_le_iff_ne_zero.mpr (by assumption)
    have hr : (1 : ℝ) ≤ l := by exact_mod_cast h
    exact sub_nonneg.mpr (hb.trans hr)

/-- Telescope the extended violations at one fixed assignment. -/
theorem bias_sum (n : ℕ) (H B : ℕ → ℝ) (h0 : H 0 = 1) (hn : H n = -1)
    (step : ∀ i < n, H i - H (i+1) = 2 * B i * H i)
    (C R d : ℝ) (hc : C = R + ∑ i ∈ range n, B i) :
    R + ∑ i ∈ range n, B i * (1 - d * H i) = C - d := by
  have aux : ∀ k ≤ n, (∑ i ∈ range k, B i * H i) = (H 0 - H k) / 2 := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      intro hk
      rw [sum_range_succ, ih (Nat.le_of_succ_le hk)]
      linarith [step k hk]
  have total : ∑ i ∈ range n, B i * H i = 1 := by
    rw [aux n le_rfl, h0, hn]
    norm_num
  have split (i) : B i * (1 - d * H i) = B i - d * (B i * H i) := by ring
  simp_rw [split, sum_sub_distrib, ← mul_sum, total, hc]
  ring

theorem convex_pair (x y A B : ℝ) (ha : 0 < A) (hb : 0 < B) :
    A / (A+B) * (1 + x/A) + B / (A+B) * (1 + y/B) =
    1 + (x+y)/(A+B) := by
  have h : 0 < A+B := add_pos ha hb
  field_simp
  ring

theorem product_pair (x y : ℝ) :
    ((1+x)*(1+y) + (1-x)*(1-y))/2 = 1 + x*y := by
  ring

theorem half_repair (C R B BF E d : ℝ) (hc : C = R + B) (he : E = BF - 1) :
    (R + (B - d * BF))/2 + (C + d * E)/2 = C - d/2 := by
  rw [hc, he]
  ring

end
end SharedPrefix
