import Mathlib.Algebra.MvPolynomial.SchwartzZippel
import Mathlib.Data.Real.Basic
import Mathlib.RingTheory.Polynomial.Basic

/- Algebraic grid avoidance for the supervisor's projected restriction.
   The hypotheses are the degree and nonvanishing tests on the visible
   comparisons. A tie on an invisible comparison is permitted. -/
open Finset MvPolynomial
namespace ProjectedStep

variable {m : ℕ}

theorem nonzero_grid (p : MvPolynomial (Fin m) ℝ) (nz : p ≠ 0)
    (S : Finset ℝ) (small : p.totalDegree < S.card) :
    ∃ x : Fin m → ℝ, (∀ i, x i ∈ S) ∧ eval x p ≠ 0 := by
  classical
  by_contra! h
  have eq : {x ∈ Fintype.piFinset (fun _ : Fin m => S) | eval x p = 0} =
      Fintype.piFinset (fun _ : Fin m => S) :=
    filter_true_of_mem (fun x hx => h x (Fintype.mem_piFinset.mp hx))
  have bad := schwartz_zippel_totalDegree nz S
  rw [eq, Fintype.card_piFinset] at bad
  have pos : 0 < S.card := Nat.zero_lt_of_lt small
  have raw : 1 ≤ (p.totalDegree : ℚ≥0) / S.card := by
    simpa [prod_const, div_self (by positivity : (S.card : ℚ≥0)^m ≠ 0)] using bad
  have large := (one_le_div (by positivity : 0 < (S.card : ℚ≥0))).mp raw
  exact (Nat.not_le.mpr small) (by exact_mod_cast large)

theorem simultaneous {ι : Type} (A : Finset ι)
    (f : ι → MvPolynomial (Fin m) ℝ)
    (nz : ∀ i ∈ A, f i ≠ 0)
    (quad : ∀ i ∈ A, (f i).totalDegree ≤ 2)
    (S : Finset ℝ) (fit : 2*A.card < S.card) :
    ∃ x : Fin m → ℝ, (∀ j, x j ∈ S) ∧ ∀ i ∈ A, eval x (f i) ≠ 0 := by
  classical
  have size : (∏ i ∈ A, f i).totalDegree < S.card := by
    apply lt_of_le_of_lt (totalDegree_finset_prod A f)
    apply lt_of_le_of_lt (sum_le_sum quad)
    simpa [Nat.mul_comm] using fit
  obtain ⟨x,hx,ok⟩ := nonzero_grid _ (prod_ne_zero_iff.mpr nz) S size
  rw [map_prod] at ok
  exact ⟨x,hx,prod_ne_zero_iff.mp ok⟩

/-- If visible comparisons are strict, every tied input of a maximum has
    the same restriction. Includes gates with multiple winning slots. -/
theorem tied {ι X : Type} {value : ι → ℝ} {view : ι → X → ℝ}
    (separated : ∀ i j, view i ≠ view j → value i ≠ value j)
    {i j : ι} (hi : ∀ k, value k ≤ value i) (hj : ∀ k, value k ≤ value j) :
    view i = view j := by
  by_contra h
  exact separated i j h (le_antisymm (hj i) (hi j))

#print axioms nonzero_grid
#print axioms simultaneous
#print axioms tied
end ProjectedStep
