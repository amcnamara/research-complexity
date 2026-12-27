import Projection
import Bound

/-! No run cap is required. Every seed is charged by the available
physical gate slots, including terminal slots. -/

namespace Slack.Jump
open FullRead Finset
open scoped BigOperators
noncomputable section

variable {n W : ℕ} {V S : Type} [Fintype V]

def successes (M : Jump n V) (x : Table n) : ℝ :=
  ∑ i, if x i = M.output (diag i x) then (1:ℝ) else 0

theorem count (n : ℕ) : Fintype.card (Addr n) = 2^n := by
  simp [Addr, Fintype.card_fun]

theorem size (M : Jump n V) (C : M.Complete) (hn : 32 ≤ n)
    (good : (2:ℝ)/3 * Fintype.card (Addr n) ≤ 𝔼 x, M.successes x) :
    n * 2^n ≤ 1716 * Fintype.card V := by
  refine C.program.size hn (count n) (by unfold len; omega) ?_
  simpa only [Program.correct, C.result] using good

theorem width (M : Jump n V) (C : M.Complete) (hn : 32 ≤ n)
    (slots : Fintype.card V ≤ (2 * len n + 1) * W)
    (good : (2:ℝ)/3 * Fintype.card (Addr n) ≤ 𝔼 x, M.successes x) :
    n ≤ 8580 * W := by
  refine C.program.width W hn (count n) (by unfold len; omega) slots ?_
  simpa only [Program.correct, C.result] using good

variable [Fintype S] [Nonempty S]

omit [Fintype V] in
theorem seed (M : S → Jump n V) (p : S → ℝ) (hp : ∀ s, 0 ≤ p s)
    (unit : ∑ s, p s = 1)
    (good : ∀ z, (2:ℝ)/3 ≤ ∑ s, p s * (if task z = (M s).output z then (1:ℝ) else 0)) :
    ∃ s, (2:ℝ)/3 * Fintype.card (Addr n) ≤ 𝔼 x, (M s).successes x := by
  have point (x : Table n) :
      (2:ℝ)/3 * Fintype.card (Addr n) ≤ ∑ s, p s * (M s).successes x := by
    have h := sum_le_sum (s := univ) fun i _ => good (diag i x)
    have exactDiag (i : Addr n) : task (diag i x) = x i := by
      unfold FullRead.task
      rw [if_pos (show FullRead.row (FullRead.diag i x) false =
        FullRead.row (FullRead.diag i x) true by rfl)]
      rfl
    simp only [exactDiag, sum_const, nsmul_eq_mul, card_univ] at h
    unfold successes
    simp only [mul_sum]
    rw [sum_comm, mul_comm]
    exact h
  have a := expect_le_expect (s := univ) fun x _ => point x
  simp only [Fintype.expect_const, expect_sum_comm, ← mul_expect] at a
  obtain ⟨s, _, high⟩ := exists_max_image univ
    (fun s => 𝔼 x, (M s).successes x) univ_nonempty
  refine ⟨s, a.trans ?_⟩
  have h := sum_le_sum fun t ht => mul_le_mul_of_nonneg_left (high t ht) (hp t)
  rw [← sum_mul, unit, one_mul] at h
  exact h

theorem pointwise (M : S → Jump n V) (C : ∀ s, (M s).Complete) (hn : 32 ≤ n)
    (slots : Fintype.card V ≤ (2 * len n + 1) * W)
    (p : S → ℝ) (hp : ∀ s, 0 ≤ p s) (unit : ∑ s, p s = 1)
    (good : ∀ z, (2:ℝ)/3 ≤ ∑ s, p s * (if task z = (M s).output z then (1:ℝ) else 0)) :
    n ≤ 8580 * W := by
  obtain ⟨s,hs⟩ := seed M p hp unit good
  exact width (M s) (C s) hn slots hs

#print axioms size
#print axioms width
#print axioms pointwise
end
end Slack.Jump
