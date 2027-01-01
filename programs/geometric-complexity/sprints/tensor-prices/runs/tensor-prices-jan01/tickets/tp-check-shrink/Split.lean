import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShrinkSplit
open Finset

variable {I : Type} [Fintype I]

/-- The scale works on an interval including zero, at once on the
    entire finite family. A zero base coordinate must stay put. -/
theorem interval (u a : I → ℝ) (hu : ∀ i, 0 ≤ u i)
    (fixed : ∀ i, u i = 0 → a i = 0) :
    ∃ T : ℝ, 0 < T ∧ ∀ t, 0 ≤ t → t ≤ T → ∀ i, 0 ≤ u i + t * a i := by
  classical
  suffices ∀ s : Finset I, ∃ T : ℝ, 0 < T ∧
      ∀ t, 0 ≤ t → t ≤ T → ∀ i ∈ s, 0 ≤ u i + t * a i by
    simpa using this univ
  intro s
  induction s using Finset.induction_on with
  | empty => exact ⟨1, one_pos, by simp⟩
  | @insert j s _ ih =>
    obtain ⟨T, ht, good⟩ := ih
    have localBound : ∃ R : ℝ, 0 < R ∧ ∀ t, 0 ≤ t → t ≤ R → 0 ≤ u j + t * a j := by
      rcases (hu j).eq_or_lt with eq|pos
      · exact ⟨1, one_pos, by simp [fixed j eq.symm, eq.symm]⟩
      have hp := add_pos_of_nonneg_of_pos (abs_nonneg (a j)) one_pos
      refine ⟨u j / (|a j|+1), div_pos pos hp, ?_⟩
      intro t tn le
      have h := (le_div_iff₀ hp).mp le
      linarith [mul_le_mul_of_nonneg_left (neg_le_abs (a j)) tn]
    obtain ⟨R, hr, valid⟩ := localBound
    refine ⟨min T R, lt_min ht hr, fun t tn le i hi => ?_⟩
    rcases mem_insert.mp hi with rfl|inside
    · exact valid t tn (le_min_iff.mp le).2
    · exact good t tn (le_min_iff.mp le).1 i inside

noncomputable def count (I : Type) [Fintype I] : ℝ := (Fintype.card I : ℝ)+1

noncomputable def left (x : I → ℝ) : Unit ⊕ I → ℝ :=
  Sum.elim (fun _ => -(∑ i, x i)) x

noncomputable def right (y : I → ℝ) : Unit ⊕ I → ℝ :=
  let h := (∑ i, y i) / count I
  Sum.elim (fun _ => h) (fun i => h - y i)

theorem count_pos : 0 < count I := add_pos_of_nonneg_of_pos (Nat.cast_nonneg _) one_pos

theorem algebra (u v t : ℝ) (x y : I → ℝ) :
    (∑ k, (u+t*left x k)*(v/count I+t*right y k)) =
        u*v - t^2 * ∑ i, x i*y i := by
  have l : ∑ k, left x k = 0 := by
    simp [Fintype.sum_sum_type, left]
  have r : ∑ k, right y k = 0 := by
    rw [Fintype.sum_sum_type]
    simp only [right, Sum.elim_inl, Sum.elim_inr, sum_sub_distrib,
      sum_const, card_univ, nsmul_eq_mul, Fintype.card_unit, Nat.cast_one, one_mul]
    have eq := mul_div_cancel₀ (∑ i, y i) (@count_pos I _).ne'
    unfold count at *
    linarith
  have xy : (∑ k, left x k * right y k) = -(∑ i, x i*y i) := by
    rw [Fintype.sum_sum_type]
    simp only [left, right, Sum.elim_inl, Sum.elim_inr, sum_const,
      card_univ, nsmul_eq_mul, Fintype.card_unit, Nat.cast_one, one_mul,
      mul_sub, sum_sub_distrib, ← sum_mul, neg_mul]
    ring
  calc
    _ = ∑ k, (u*(v/count I) + t*(v/count I)*left x k + t*u*right y k +
        t^2*(left x k * right y k)) := sum_congr rfl (fun _ _ => by ring)
    _ = _ := by
      rw [sum_add_distrib, sum_add_distrib, sum_add_distrib, sum_const,
        card_univ, nsmul_eq_mul, ← mul_sum, ← mul_sum, ← mul_sum, l, r, xy]
      have card : (Fintype.card (Unit ⊕ I) : ℝ) = count I := by
        simp [count, add_comm]
      rw [card, mul_left_comm (count I), mul_div_cancel₀ _ (@count_pos I _).ne']
      ring

/-- One nonnegative product absorbs any signed factorization with the
    indicated row and column supports using one extra product per pair.
    The new factors are chosen simultaneously on the whole matrix. -/
theorem split {F Z : Type} [Fintype F] [Fintype Z]
    (u : F → ℝ) (v : Z → ℝ) (x : F → I → ℝ) (y : Z → I → ℝ)
    (hu : ∀ f, 0 ≤ u f) (hv : ∀ z, 0 ≤ v z)
    (hx : ∀ f, u f = 0 → ∀ i, x f i = 0) (hy : ∀ z, v z = 0 → ∀ i, y z i = 0) :
    Fintype.card (Unit ⊕ I) = Fintype.card I + 1 ∧
    ∃ T : ℝ, 0 < T ∧ ∀ t, 0 ≤ t → t ≤ T →
      ∃ (U : F → Unit ⊕ I → ℝ) (V : Z → Unit ⊕ I → ℝ),
        (∀ f k, 0 ≤ U f k) ∧ (∀ z k, 0 ≤ V z k) ∧
        ∀ f z, (∑ k, U f k * V z k) = u f * v z - t^2 * ∑ i, x f i * y z i := by
  have cp := @count_pos I _
  have lx (p : F × (Unit ⊕ I)) (h : u p.1 = 0) : left (x p.1) p.2 = 0 := by
    obtain ⟨f, k⟩ := p
    cases k <;> simp [left, hx f h]
  have ry (p : Z × (Unit ⊕ I)) (h : v p.1 / count I = 0) :
      right (y p.1) p.2 = 0 := by
    have h' := (div_eq_zero_iff.mp h).resolve_right cp.ne'
    obtain ⟨z, k⟩ := p
    cases k <;> simp [right, hy z h']
  obtain ⟨R, r, A⟩ := interval (fun p : F × (Unit ⊕ I) => u p.1) (fun p => left (x p.1) p.2)
    (fun p => hu p.1) lx
  obtain ⟨S, s, B⟩ := interval (fun p : Z × (Unit ⊕ I) => v p.1 / count I)
    (fun p => right (y p.1) p.2) (fun p => div_nonneg (hv p.1) cp.le) ry
  refine ⟨by simp [add_comm], min R S, lt_min r s, ?_⟩
  intro t tn ht
  exact ⟨fun f k => u f + t * left (x f) k,
    fun z k => v z / count I + t * right (y z) k,
    fun f k => A t tn (le_min_iff.mp ht).1 (f,k),
    fun z k => B t tn (le_min_iff.mp ht).2 (z,k),
    fun f z => algebra (u f) (v z) t (x f) (y z)⟩

#print axioms split
end ShrinkSplit
