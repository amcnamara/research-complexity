import Mathlib.Combinatorics.Nullstellensatz
import Mathlib.Data.Real.Basic
import Mathlib.RingTheory.Polynomial.Basic

/- The weight sum, as opposed to the largest individual weight,
   controls the width of the binary register. -/
namespace VaryRegister
open MvPolynomial Finset

variable {I J : Type*} [Fintype I]

theorem lattice (P : MvPolynomial I ℝ) (hp : P ≠ 0) :
    ∃ w : I → ℕ, (∑ i, w i) ≤ P.totalDegree ∧ eval (fun i => (w i : ℝ)) P ≠ 0 := by
  classical
  obtain ⟨t,ht,he⟩ := Finset.exists_mem_eq_sup P.support
    (by simpa only [nonempty_iff_ne_empty, ne_eq, support_eq_empty] using hp)
    (fun s => s.sum fun _ e => e)
  have deg : P.totalDegree = t.sum (fun _ e => e) := he
  let S (i : I) := (range (t i + 1)).image (fun n : ℕ => (n : ℝ))
  have fit (i : I) : t i < (S i).card := by
    unfold S
    rw [card_image_of_injective _ Nat.cast_injective, card_range]
    exact Nat.lt_succ_self _
  obtain ⟨x,hx,nz⟩ := combinatorial_nullstellensatz_exists_eval_nonzero P t
    (mem_support_iff.mp ht) (by exact deg) S fit
  have mem (i : I) : ∃ j : ℕ, j ≤ t i ∧ (j : ℝ) = x i := by
    obtain ⟨v,hv,e⟩ := mem_image.mp (hx i)
    exact ⟨v, Nat.le_of_lt_succ (mem_range.mp hv), e⟩
  choose w hw eq using mem
  refine ⟨w, ?_, by rwa [funext eq]⟩
  rw [deg, Finsupp.sum_fintype _ _ (fun _ => rfl)]
  exact sum_le_sum fun i _ => hw i

theorem avoid (S : Finset J) (f : J → MvPolynomial I ℝ) (cost : J → ℕ)
    (hn : ∀ j ∈ S, f j ≠ 0) (hd : ∀ j ∈ S, (f j).totalDegree ≤ cost j) :
    ∃ w : I → ℕ, (∑ i, w i) ≤ ∑ j ∈ S, cost j ∧
      ∀ j ∈ S, eval (fun i => (w i : ℝ)) (f j) ≠ 0 := by
  classical
  obtain ⟨w,size,good⟩ := lattice (∏ j ∈ S, f j) (prod_ne_zero_iff.mpr hn)
  rw [map_prod] at good
  exact ⟨w, size.trans ((totalDegree_finset_prod S f).trans (sum_le_sum hd)),
    prod_ne_zero_iff.mp good⟩

#print axioms lattice
#print axioms avoid
end VaryRegister
