import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Algebraic part of the shifted slack bound. The list of nonnegative
multipliers, their mixed error bounds and the LP identity are inputs.
All prices are normalized to infinity norm at most one.
-/
namespace JointWitness
open Finset

variable {I J V D : Type} [Fintype V] [Fintype D]

/-- Split a nearly additive nonnegative table after paying for its mixed part. -/
theorem split [Fintype J] (i₀ : I) (j₀ : J) (s : I → J → ℝ) (c : ℝ)
    (pos : ∀ i j, 0 ≤ s i j)
    (bound : ∀ i j, s i j - (s i₀ j + s i j₀ - s i₀ j₀) ≤ c) :
    ∃ u : J → ℝ, ∃ r : I → ℝ,
      (∀ j, 0 ≤ u j) ∧ (∀ i, 0 ≤ r i) ∧
      ∀ i j, u j + r i = s i₀ j + s i j₀ - s i₀ j₀ + c := by
  obtain ⟨b, _, h⟩ := exists_min_image univ (s i₀) ⟨j₀, mem_univ _⟩
  refine ⟨fun j => s i₀ j - s i₀ b, fun i => s i₀ b + s i j₀ - s i₀ j₀ + c,
    fun j => sub_nonneg.mpr (h j (mem_univ _)), ?_, ?_⟩
  · intro i
    dsimp only
    linarith [bound i b, pos i b]
  · intro i j
    ring

/-- E i k j prices the error at (k,j) with row i's price. The offset
is the negative summand's slack on a possibly different row's optimizer.
The last term in the conclusion is factored separately by `restore`. -/
theorem shifted [Fintype J] (i₀ : I) (j₀ : J) (ε : ℝ) (he : 0 ≤ ε)
    (S : I → J → ℝ) (E : I → I → J → ℝ) (offset : I → I → ℝ)
    (s : V → I → J → ℝ) (a : I → V → ℝ) (cost : V → ℝ)
    (diag : ∀ i, offset i i = 0)
    (err : ∀ i k j, |E i k j| ≤ ε)
    (sa : ∀ v i j, 0 ≤ s v i j) (aa : ∀ i v, 0 ≤ a i v)
    (mixed : ∀ v i j, s v i j - (s v i₀ j + s v i j₀ - s v i₀ j₀) ≤
      cost v * (4 * ε))
    (budget : ∀ i, ∑ v, a i v * cost v ≤ 2)
    (dual : ∀ i k j, ∑ v, a i v * s v k j = S i j + offset i k - E i k j) :
    ∃ U : V → J → ℝ, ∃ R : I → ℝ,
      (∀ v j, 0 ≤ U v j) ∧ (∀ i, 0 ≤ R i) ∧
      ∀ i j, S i j + 11 * ε = (∑ v, a i v * U v j) + R i + (ε + E i i₀ j) := by
  classical
  choose U r hu hr eq using fun v =>
    split i₀ j₀ (s v) (cost v * (4 * ε)) (sa v) (mixed v)
  refine ⟨U, fun i => (∑ v, a i v * r v i) +
    (2 - ∑ v, a i v * cost v) * (4 * ε) +
    (2 * ε + E i i j₀ - E i i₀ j₀), hu, ?_, ?_⟩
  · intro i
    dsimp only
    refine add_nonneg (add_nonneg (sum_nonneg fun v _ => mul_nonneg (aa i v) (hr v i))
      (mul_nonneg (sub_nonneg.mpr (budget i)) (by linarith))) ?_
    linarith [(abs_le.mp (err i i j₀)).1, (abs_le.mp (err i i₀ j₀)).2]
  · intro i j
    have h : (∑ v, a i v * (U v j + r v i)) =
        ∑ v, a i v * (s v i₀ j + s v i j₀ - s v i₀ j₀ + cost v * (4 * ε)) :=
      sum_congr rfl fun v _ => congrArg (a i v * ·) (eq v i j)
    simp only [mul_add, mul_sub, ← mul_assoc, sum_add_distrib, sum_sub_distrib,
      ← sum_mul, dual, diag] at h
    dsimp only
    linarith only [h]

/-- Nonnegative factors of the remaining column error, using two
columns per coordinate and one residual column. -/
theorem restore (ε : ℝ) (w : I → D → ℝ) (p n : J → D → ℝ)
    (hw : ∀ i k, |w i k| ≤ 1)
    (hp : ∀ j k, 0 ≤ p j k) (hn : ∀ j k, 0 ≤ n j k)
    (budget : ∀ j, ∑ k, (p j k + n j k) ≤ ε) :
    ∃ A B : I → D → ℝ, ∃ C : J → ℝ,
      (∀ i k, 0 ≤ A i k) ∧ (∀ i k, 0 ≤ B i k) ∧ (∀ j, 0 ≤ C j) ∧
      (∀ j k, 0 ≤ p j k ∧ 0 ≤ n j k) ∧
      ∀ i j, ε + (∑ k, w i k * (p j k - n j k)) =
        C j + (∑ k, A i k * p j k) + (∑ k, B i k * n j k) := by
  refine ⟨fun i k => 1 + w i k, fun i k => 1 - w i k,
    fun j => ε - ∑ k, (p j k + n j k), ?_, ?_, fun j => sub_nonneg.mpr (budget j),
    fun j k => ⟨hp j k, hn j k⟩, ?_⟩
  · intro i k
    dsimp only
    linarith [(abs_le.mp (hw i k)).1]
  · intro i k
    dsimp only
    linarith [(abs_le.mp (hw i k)).2]
  · intro i j
    simp only [add_mul, sub_mul, mul_sub, one_mul, sum_add_distrib, sum_sub_distrib]
    ring

#print axioms JointWitness.split
#print axioms JointWitness.shifted
#print axioms JointWitness.restore
end JointWitness
