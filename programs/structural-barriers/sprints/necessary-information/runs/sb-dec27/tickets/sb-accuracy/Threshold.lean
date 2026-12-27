import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Scores for independent addresses with an arbitrary joint hint. -/
namespace TableThreshold

open Finset

variable {I A M : Type*}

private theorem split [DecidableEq I] (s : Finset I) {i : I} (hi : i ∉ s)
    (f : I → ℝ) (j : ℕ) :
    (∑ t ∈ (insert i s).powersetCard (j + 1), ∏ u ∈ t, f u) =
    (∑ t ∈ s.powersetCard (j + 1), ∏ u ∈ t, f u) +
      f i * ∑ t ∈ s.powersetCard j, ∏ u ∈ t, f u := by
  have out : ∀ t ∈ s.powersetCard j, i ∉ t :=
    fun _ ht h => hi ((mem_powersetCard.mp ht).1 h)
  rw [powersetCard_succ_insert hi, sum_union, sum_image, Finset.mul_sum]
  · congr 1
    exact sum_congr rfl fun t ht => prod_insert (out t ht)
  · intro a ha b hb h
    have eq := congrArg (fun t : Finset I => t.erase i) h
    simpa only [erase_insert (out a ha), erase_insert (out b hb)] using eq
  · refine disjoint_left.mpr ?_
    intro t ht hu
    obtain ⟨v, _, rfl⟩ := mem_image.mp hu
    exact hi ((mem_powersetCard.mp ht).1 (mem_insert_self _ _))

/-- To exceed j in total score, products of j+1 distinct scores must contribute. -/
theorem excess (s : Finset I) (f : I → ℝ) (hf : ∀ i, 0 ≤ f i ∧ f i ≤ 1) (j : ℕ) :
    ∑ i ∈ s, f i ≤ (j : ℝ) + ∑ t ∈ s.powersetCard (j + 1), ∏ i ∈ t, f i := by
  classical
  induction s using Finset.induction_on generalizing j with
  | empty =>
    rw [sum_empty]
    exact add_nonneg (Nat.cast_nonneg _)
      (sum_nonneg fun _ _ => prod_nonneg fun i _ => (hf i).1)
  | @insert i s hi ih =>
    rw [sum_insert hi, split s hi f j]
    cases j with
    | zero =>
      simpa [add_comm] using add_le_add_right (ih 0) (f i)
    | succ j =>
      have nn : 0 ≤ ∑ t ∈ s.powersetCard (j.succ + 1), ∏ u ∈ t, f u :=
        sum_nonneg fun _ _ => prod_nonneg fun u _ => (hf u).1
      have l := mul_le_mul_of_nonneg_left (ih j.succ) (sub_nonneg.mpr (hf i).2)
      have r := mul_le_mul_of_nonneg_left (ih j) (hf i).1
      have u := mul_nonneg (hf i).1 nn
      push_cast at l ⊢
      linarith only [l, r, u]

variable [Fintype I] [DecidableEq I] [Fintype A]

/-- Sum over independent coordinates, with the other positions left free. -/
private theorem fixed (T : Finset I) (g : I → A → ℝ) (E : ℝ)
    (cost : ∀ i, ∑ a, (g i a)^2 ≤ E) :
    (∑ x : I → A, (∏ i ∈ T, g i (x i))^2) ≤
      E^T.card * (Fintype.card A : ℝ)^(Fintype.card I - T.card) := by
  let f := fun i (a : A) => if i ∈ T then (g i a)^2 else 1
  calc
    _ = ∑ x : I → A, ∏ i, f i (x i) := by
      refine sum_congr rfl fun x _ => ?_
      simp only [f, prod_ite_mem, univ_inter, Finset.prod_pow]
    _ = ∏ i, ∑ a, f i a := (Fintype.prod_sum f).symm
    _ ≤ ∏ i, if i ∈ T then E else (Fintype.card A : ℝ) := by
      apply prod_le_prod
      · intro i _
        exact sum_nonneg fun a _ => by unfold f; split <;> positivity
      · intro i _
        by_cases h : i ∈ T
        · simpa [f,h] using cost i
        · simp [f,h]
    _ = _ := by
      rw [← T.prod_mul_prod_compl]
      have a : (∏ i ∈ T, if i ∈ T then E else (Fintype.card A : ℝ)) = E ^ T.card := by
        rw [← prod_const]
        exact prod_congr rfl fun i hi => if_pos hi
      have b : (∏ i ∈ Tᶜ, if i ∈ T then E else (Fintype.card A : ℝ)) =
          (Fintype.card A : ℝ)^Tᶜ.card := by
        rw [← prod_const]
        exact prod_congr rfl fun i hi => if_neg (mem_compl.mp hi)
      rw [a, b, card_compl]

variable [Fintype M]

/-- Pay the number of hints once, even if a hint depends on every coordinate. -/
theorem joint (T : Finset I) (hint : (I → A) → M) (g : M → I → A → ℝ) (E : ℝ)
    (cost : ∀ m i, ∑ a, (g m i a)^2 ≤ E) :
    (∑ x : I → A, (∏ i ∈ T, g (hint x) i (x i))^2) ≤
    Fintype.card M * (E^T.card * (Fintype.card A : ℝ)^(Fintype.card I - T.card)) := by
  calc
    _ ≤ ∑ x : I → A, ∑ m, (∏ i ∈ T, g m i (x i))^2 := by
      exact sum_le_sum fun x _ => single_le_sum
        (f := fun m => (∏ i ∈ T, g m i (x i))^2) (fun _ _ => sq_nonneg _) (mem_univ (hint x))
    _ ≤ ∑ _m : M, E^T.card * (Fintype.card A : ℝ)^(Fintype.card I - T.card) := by
      rw [sum_comm]
      exact sum_le_sum fun m _ => fixed T (g m) E (cost m)
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]

private theorem cs {X : Type*} (S : Finset X) (f : X → ℝ) :
    (∑ i ∈ S, f i)^2 ≤ S.card * ∑ i ∈ S, (f i)^2 := by
  simpa using sum_mul_sq_le_sq_mul_sq S (fun _ => (1:ℝ)) f

/-- Unnormalized threshold inequality. H is the number of address tuples.
    The premise lower-bounds the mean total score by j + δ. -/
theorem threshold (hint : (I → A) → M) (g : M → I → A → ℝ) (E δ : ℝ) (j : ℕ)
    (hδ : 0 ≤ δ) (hg : ∀ m i a, 0 ≤ g m i a ∧ g m i a ≤ 1)
    (cost : ∀ m i, ∑ a, (g m i a)^2 ≤ E)
    (score : (j + δ) * Fintype.card (I → A) ≤ ∑ x : I → A, ∑ i, g (hint x) i (x i)) :
    (δ * Fintype.card (I → A))^2 ≤
    (Fintype.card (I → A) : ℝ) * ((Fintype.card I).choose (j+1) : ℝ)^2 *
      (Fintype.card M * (E^(j+1) * (Fintype.card A : ℝ)^(Fintype.card I - (j+1)))) := by
  let S := (univ : Finset I).powersetCard (j+1)
  let Y := fun (x : I → A) (T : Finset I) => ∏ i ∈ T, g (hint x) i (x i)
  let B := Fintype.card M * (E^(j+1) * (Fintype.card A : ℝ)^(Fintype.card I - (j+1)))
  have start : δ * Fintype.card (I → A) ≤ ∑ x : I → A, ∑ T ∈ S, Y x T := by
    have h : (∑ x : I → A, ∑ i, g (hint x) i (x i)) ≤
        ∑ x : I → A, ((j : ℝ) + ∑ T ∈ S, Y x T) :=
      sum_le_sum fun x _ => excess univ (fun i => g (hint x) i (x i))
        (fun i => hg _ _ _) j
    rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul] at h
    linarith only [score, h]
  have bd : (∑ x : I → A, (∑ T ∈ S, Y x T)^2) ≤ (S.card : ℝ)^2 * B := by
    calc
      _ ≤ ∑ x : I → A, (S.card : ℝ) * ∑ T ∈ S, (Y x T)^2 :=
        sum_le_sum fun x _ => cs S (Y x)
      _ ≤ (S.card : ℝ) * ∑ _T ∈ S, B := by
        rw [← Finset.mul_sum, sum_comm]
        refine mul_le_mul_of_nonneg_left (sum_le_sum ?_) (Nat.cast_nonneg _)
        intro T hT
        have n : T.card = j+1 := (mem_powersetCard.mp hT).2
        simpa only [n] using joint T hint g E cost
      _ = _ := by rw [sum_const, nsmul_eq_mul]; ring
  have count : S.card = (Fintype.card I).choose (j+1) := by
    simp only [S, card_powersetCard, card_univ]
  calc
    _ ≤ (∑ x : I → A, ∑ T ∈ S, Y x T)^2 := pow_le_pow_left₀ (by positivity) start 2
    _ ≤ (Fintype.card (I → A) : ℝ) * ∑ x : I → A, (∑ T ∈ S, Y x T)^2 := by
      simpa only [card_univ] using cs univ (fun x => ∑ T ∈ S, Y x T)
    _ ≤ (Fintype.card (I → A) : ℝ) * ((S.card : ℝ)^2 * B) :=
      mul_le_mul_of_nonneg_left bd (Nat.cast_nonneg _)
    _ = _ := by rw [count, ← mul_assoc]

#print axioms excess
#print axioms joint
#print axioms threshold

end TableThreshold
