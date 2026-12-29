import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Exact first-order evaluation along one fixed ray. No convexity of
the intermediate nodes is assumed. Maxima keep all winning base slots.
Finset elements are slot indices and can refer to repeated functions. -/

namespace DepthReview

open Finset

variable {I : Type*}

def Soon (P : ℝ → Prop) : Prop := ∃ r : ℝ, 0 < r ∧ ∀ t : ℝ, 0 ≤ t → t < r → P t

def Ray (f : ℝ → ℝ) (a b : ℝ) : Prop := Soon fun t => f t = a + t * b

private theorem batch (s : Finset I) (P : I → ℝ → Prop)
    (each : ∀ i ∈ s, Soon (P i)) : Soon fun t => ∀ i ∈ s, P i t := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨1, one_pos, by simp⟩
  | @insert i s hi ih =>
    obtain ⟨r, hr, h⟩ := each i (mem_insert_self _ _)
    obtain ⟨r', hr', h'⟩ := ih (fun j hj => each j (mem_insert_of_mem hj))
    refine ⟨min r r', lt_min hr hr', fun t ht htr j hj => ?_⟩
    rcases mem_insert.mp hj with rfl | hj
    · exact h t ht (lt_min_iff.mp htr).1
    exact h' t ht (lt_min_iff.mp htr).2 j hj

/-- An affine combination of ray evaluations drops the bias in its slope. -/
theorem affineRay (s : Finset I) (f : I → ℝ → ℝ) (a b w : I → ℝ) (c : ℝ)
    (input : ∀ i ∈ s, Ray (f i) (a i) (b i)) :
    Ray (fun t => c + ∑ i ∈ s, w i * f i t)
        (c + ∑ i ∈ s, w i * a i) (∑ i ∈ s, w i * b i) := by
  obtain ⟨r, hr, h⟩ := batch s (fun i t => f i t = a i + t * b i) input
  refine ⟨r, hr, fun t ht htr => ?_⟩
  dsimp only
  rw [add_assoc, mul_sum, ← sum_add_distrib]
  congr 1
  refine sum_congr rfl fun i hi => ?_
  rw [h t ht htr i hi]
  ring

private theorem below (a b A B : ℝ) (ha : a ≤ A) (hb : a = A → b ≤ B) :
    Soon fun t => a + t * b ≤ A + t * B := by
  by_cases h : b ≤ B
  · exact ⟨1, one_pos, fun t ht _ => add_le_add ha (mul_le_mul_of_nonneg_left h ht)⟩
  have gap : 0 < A - a := sub_pos.mpr (lt_of_le_of_ne ha (fun e => h (hb e)))
  have speed : 0 < b - B := sub_pos.mpr (lt_of_not_ge h)
  refine ⟨(A - a) / (b - B), div_pos gap speed, fun t _ ht => ?_⟩
  linarith only [(lt_div_iff₀ speed).mp ht]

noncomputable def winners (s : Finset I) (hs : s.Nonempty) (a : I → ℝ) : Finset I :=
  s.filter fun i => a i = s.sup' hs a

theorem hasWinner (s : Finset I) (hs : s.Nonempty) (a : I → ℝ) :
    (winners s hs a).Nonempty := by
  obtain ⟨i, hi, e⟩ := exists_mem_eq_sup' hs a
  exact ⟨i, mem_filter.mpr ⟨hi, e.symm⟩⟩

/-- For any fixed ray, take the maximum slope over the full set chosen
    using the intercepts alone. The radius may depend on the slopes. -/
theorem maxRay (s : Finset I) (hs : s.Nonempty) (f : I → ℝ → ℝ) (a b : I → ℝ)
    (input : ∀ i ∈ s, Ray (f i) (a i) (b i)) :
    Ray (fun t => s.sup' hs fun i => f i t) (s.sup' hs a)
        ((winners s hs a).sup' (hasWinner s hs a) b) := by
  let A := s.sup' hs a
  let B := (winners s hs a).sup' (hasWinner s hs a) b
  have dom (i : I) (hi : i ∈ s) : Soon fun t => a i + t * b i ≤ A + t * B :=
    below _ _ _ _ (le_sup' a hi) (fun e =>
      le_sup' b (show i ∈ winners s hs a from mem_filter.mpr ⟨hi, e⟩))
  obtain ⟨r, hr, h⟩ := batch s (fun i t => f i t = a i + t * b i) input
  obtain ⟨r', hr', h'⟩ := batch s (fun i t => a i + t * b i ≤ A + t * B) dom
  refine ⟨min r r', lt_min hr hr', fun t ht htr => ?_⟩
  obtain ⟨ht₁, ht₂⟩ := lt_min_iff.mp htr
  apply le_antisymm
  · refine sup'_le _ _ fun i hi => ?_
    rw [h t ht ht₁ i hi]
    exact h' t ht ht₂ i hi
  · obtain ⟨i, hi, e⟩ := exists_mem_eq_sup' (hasWinner s hs a) b
    obtain ⟨hi', ea⟩ := mem_filter.mp hi
    refine le_sup'_of_le _ hi' ?_
    rw [h t ht ht₁ i hi', ea, e]

/-- When visibly distinct slots have different base values, one fixed
    slot works simultaneously for all retained directions. This conclusion
    does not require either a unique base winner or a common radius. -/
theorem firstRay {X : Type*} (s : Finset I) (hs : s.Nonempty)
    (f : I → X → ℝ → ℝ) (a : I → ℝ) (b : I → X → ℝ)
    (input : ∀ v, ∀ i ∈ s, Ray (f i v) (a i) (b i v))
    (separate : ∀ i ∈ s, ∀ j ∈ s, b i ≠ b j → a i ≠ a j) :
    ∃ j ∈ s, ∀ v, Ray (fun t => s.sup' hs fun i => f i v t) (a j) (b j v) := by
  obtain ⟨j, hj, e⟩ := exists_mem_eq_sup' hs a
  refine ⟨j, hj, fun v => ?_⟩
  have same (i : I) (hi : i ∈ winners s hs a) : b i v = b j v := by
    obtain ⟨hi', ei⟩ := mem_filter.mp hi
    have eq : b i = b j := by
      by_contra ne
      exact separate i hi' j hj ne (ei.trans e)
    rw [eq]
  have ray := maxRay s hs (fun i => f i v) a (fun i => b i v) (input v)
  rw [sup'_eq_of_forall _ _ same, e] at ray
  exact ray

#print axioms affineRay
#print axioms hasWinner
#print axioms maxRay
#print axioms firstRay

end DepthReview
