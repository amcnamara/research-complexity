import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Lemmas for the dimension cost of an exact repair. The random samples
   below index finite equiprobable draws of four positions per column. -/
namespace Repair
open Finset

/-- A centered moment matrix vanishes only on the specified line.
    Use a symmetric matrix Y with diagonal b. -/
theorem centered {I : Type*} (x b : I → ℝ) (Y : I → I → ℝ) (a : ℝ)
    (bit : ∀ i, x i = 0 ∨ x i = 1) (diag : ∀ i, Y i i = b i)
    (zero : ∀ i j, Y i j - b i * x j - x i * b j + a * x i * x j = 0) :
    (∀ i, b i = a*x i) ∧ ∀ i j, Y i j = a*x i*x j := by
  have eq : ∀ i, b i = a*x i := by
    intro i
    have hi := zero i i
    rw [diag] at hi
    rcases bit i with h | h <;> rw [h] at hi ⊢ <;> linarith
  refine ⟨eq,?_⟩
  intro i j
  have h := zero i j
  rw [eq i,eq j] at h
  linarith

/-- A level through x kills its defining row after centering. -/
theorem level {I : Type*} [Fintype I] (x z b : I → ℝ)
    (eq : ∑ j, b j * z j = ∑ j, b j * x j) (i : I) :
    ∑ j, ((z i - x i) * (z j - x j)) * b j = 0 := by
  have t : ∑ j, (b j * z j - b j * x j) = 0 := by
    rw [sum_sub_distrib,eq,sub_self]
  calc
    _ = (z i - x i) * ∑ j, (b j * z j - b j * x j) := by
      rw [mul_sum]
      exact sum_congr rfl (fun j _ => by ring)
    _ = 0 := by rw [t,mul_zero]

section
variable {X Y : Type*} [Zero X] [Zero Y] {I J : Type*}

/-- For a common kernel, detection by an independent test implies failure
    of injectivity on that test's entire image. Only symmetry is used. -/
theorem obstruction (T : I → X → X) (dot : X → X → Y) (a : J → X) (b : X)
    (sym : ∀ i x y, dot x (T i y) = dot (T i x) y)
    (z : ∀ x, dot 0 x = 0)
    (detected : ∃ i, (∀ j, T i (a j) = 0) ∧ T i b ≠ 0) :
    ∃ v, (∃ i, T i b = v) ∧ v ≠ 0 ∧ ∀ j, dot (a j) v = 0 := by
  obtain ⟨i,h,ne⟩ := detected
  exact ⟨T i b, ⟨i, rfl⟩, ne, fun j => by rw [sym,h,z]⟩
end

/-- Two orders of summation. The normalized row rank is d, the sum
    of row ranks divided by u² is L, and f records kernel detection.
    The row and column hypotheses are needed only below their thresholds. -/
theorem probe {I : Type*} [Fintype I] (d L : I → ℝ) (f : I → I → ℝ)
    (d0 : ∀ j, 0 ≤ d j) (L0 : ∀ i, 0 ≤ L i)
    (range : ∀ i j, 0 ≤ f i j ∧ f i j ≤ 1)
    (marginal : ∑ i, L i = 4096 * ∑ j, d j)
    (detect : ∀ i, L i < 1/8 → (Fintype.card I : ℝ) ≤ 32768 * ∑ j, f i j)
    (separate : ∀ j, d j ≤ 1 →
      4096^2 * ∑ i, f i j ≤ 96 * (Fintype.card I : ℝ)) :
    (Fintype.card I : ℝ) ≤ 2^18 * ∑ j, d j := by
  let N : ℝ := Fintype.card I
  have nn : 0 ≤ N := Nat.cast_nonneg _
  have l : ∀ i, N ≤ 32768 * ∑ j, f i j + 8 * N * L i := by
    intro i
    rcases lt_or_ge (L i) (1/8) with lo | hi
    · exact (detect i lo).trans (le_add_of_nonneg_right
        (mul_nonneg (mul_nonneg (by norm_num) nn) (L0 i)))
    have f0 : 0 ≤ ∑ j, f i j := sum_nonneg (fun j _ => (range i j).1)
    nlinarith
  have u : ∀ j, 4096^2 * ∑ i, f i j ≤ 96 * N + (4096^2 * N) * d j := by
    intro j
    rcases le_or_gt (d j) 1 with lo | hi
    · exact (separate j lo).trans (le_add_of_nonneg_right
        (mul_nonneg (mul_nonneg (by norm_num) nn) (d0 j)))
    have f1 : ∑ i, f i j ≤ N := by
      have h : ∑ i, f i j ≤ ∑ _i : I, (1:ℝ) := sum_le_sum (fun i _ => (range i j).2)
      simpa [N] using h
    nlinarith
  have lower := sum_le_sum (s := univ) (fun i _ => l i)
  have upper := sum_le_sum (s := univ) (fun j _ => u j)
  simp only [sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul] at lower upper
  rw [marginal, sum_comm] at lower
  change N*N ≤ 32768 * (∑ j, ∑ i, f i j) + 8*N*(4096 * ∑ j, d j) at lower
  change 4096^2 * (∑ j, ∑ i, f i j) ≤ 96*(N*N) + 4096^2*N*(∑ j, d j) at upper
  have dn : 0 ≤ ∑ j, d j := sum_nonneg (fun j _ => d0 j)
  rcases nn.eq_or_lt with h | h
  · change N ≤ _
    rw [← h]
    exact mul_nonneg (by norm_num) dn
  apply le_of_mul_le_mul_left _ h
  change N*N ≤ _
  linarith [mul_nonneg nn dn]

/-- In the dense final step, subadditivity on the binary group makes
    at least one of each pair of translated tests good. -/
theorem half {I : Type*} [Fintype I] (shift : I ≃ I) (rank : I → ℕ) (t : ℕ)
    (pair : ∀ i, t ≤ rank i + rank (shift i)) :
    Fintype.card I ≤ 2 * ∑ i, if t ≤ 2 * rank i then 1 else 0 := by
  let good (i : I) : ℕ := if t ≤ 2 * rank i then 1 else 0
  have h : ∀ i, 1 ≤ good i + good (shift i) := by
    intro i
    unfold good
    have p := pair i
    split <;> split <;> omega
  have a := sum_le_sum (s := univ) (fun i _ => h i)
  rw [sum_add_distrib, Equiv.sum_comp shift good, ← two_mul] at a
  simpa [good] using a

#print axioms centered
#print axioms level
#print axioms obstruction
#print axioms probe
#print axioms half

end Repair
