import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Tactic.Linarith

/-! Scalar product bound and arbitrary choice of report from price.md. -/
namespace ReportPrice
open Finset
noncomputable section

variable {I : Type*}

def mass (s : Finset I) (x : I → ℝ) (k : ℕ) : ℝ :=
  ∑ t ∈ s.powersetCard k, ∏ j ∈ t, x j

lemma step [DecidableEq I] (s : Finset I) (x : I → ℝ) (k : ℕ) (i : I) (h : i ∉ s) :
    mass (insert i s) x (k+1) = mass s x (k+1) + x i * mass s x k := by
  have avoid : ∀ t ∈ s.powersetCard k, i ∉ t :=
    fun _ ht hit => h ((mem_powersetCard.mp ht).1 hit)
  have inj : Set.InjOn (insert i) (s.powersetCard k : Set (Finset I)) := by
    intro a ha b hb hab
    have eq := congrArg (fun t : Finset I => t.erase i) hab
    simpa only [erase_insert (avoid a ha), erase_insert (avoid b hb)] using eq
  have dis : Disjoint (s.powersetCard (k+1)) ((s.powersetCard k).image (insert i)) := by
    apply disjoint_left.mpr
    intro t ht him
    obtain ⟨a, _, rfl⟩ := mem_image.mp him
    exact h ((mem_powersetCard.mp ht).1 (mem_insert_self _ _))
  unfold mass
  rw [powersetCard_succ_insert h, sum_union dis, sum_image inj, mul_sum]
  congr 1
  exact sum_congr rfl fun t ht => prod_insert (avoid t ht)

lemma bound (s : Finset I) (x : I → ℝ) (lo : ∀ i, 0 ≤ x i)
    (hi : ∀ i, x i ≤ 1) (k : ℕ) :
    (∑ i ∈ s, x i) ≤ k + mass s x (k+1) := by
  classical
  induction s using Finset.induction_on generalizing k with
  | empty =>
    rw [sum_empty]
    exact add_nonneg (Nat.cast_nonneg k) (sum_nonneg fun _ _ => prod_nonneg fun j _ => lo j)
  | @insert i s h ih =>
    cases k with
    | zero =>
      have h₀ := ih 0
      have m0 : mass s x 0 = 1 := by simp [mass]
      rw [step s x 0 i h, sum_insert h, m0]
      linarith only [h₀]
    | succ n =>
      rw [step s x (n+1) i h, sum_insert h, Nat.cast_succ]
      have large := mul_le_mul_of_nonneg_left (ih (n+1)) (sub_nonneg.mpr (hi i))
      rw [Nat.cast_succ] at large
      have small := mul_le_mul_of_nonneg_left (ih n) (lo i)
      have nn : 0 ≤ mass s x (n+1+1) :=
        sum_nonneg fun _ _ => prod_nonneg fun j _ => lo j
      linarith only [large, small, mul_nonneg (lo i) nn]

theorem triples (s : Finset I) (x : I → ℝ) (lo : ∀ i, 0 ≤ x i)
    (hi : ∀ i, x i ≤ 1) :
    (∑ i ∈ s, x i) ≤ 2 + ∑ t ∈ s.powersetCard 3, ∏ j ∈ t, x j := by
  have h := bound s x lo hi 2
  unfold mass at h
  norm_num at h
  exact h

theorem selected {Ω M : Type*} [Fintype Ω] [Fintype M]
    (pick : Ω → M) (z : M → Ω → ℝ) :
    (∑ w, z (pick w) w)^2 ≤ (Fintype.card Ω : ℝ) * ∑ m, ∑ w, z m w ^ 2 := by
  have h : (∑ w, z (pick w) w)^2 ≤
      (Fintype.card Ω : ℝ) * ∑ w, z (pick w) w ^ 2 := by
    simpa only [card_univ] using
      (sq_sum_le_card_mul_sum_sq (s := univ) (f := fun w => z (pick w) w))
  refine le_trans h (mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _))
  rw [sum_comm (s := (univ : Finset M))]
  apply sum_le_sum
  intro w _
  exact single_le_sum (f := fun m => z m w ^ 2)
    (fun m _ => sq_nonneg _) (mem_univ (pick w))

#print axioms triples
#print axioms selected
end
end ReportPrice
