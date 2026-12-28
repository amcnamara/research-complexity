import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/-! A witness of high rank with low-rank extensions on individual answer
supports charges the sum of ordinary ranks even for signed solutions. -/

namespace AnswerRanks
open Matrix
variable {X Y W K : Type} [Fintype X] [Fintype Y] [Fintype W] [Field K]

theorem factors (A : Matrix X Y K) :
    ∃ (u : X → Fin A.rank → K) (v : Y → Fin A.rank → K),
      ∀ x y, (∑ i, u x i * v y i) = A x y := by
  classical
  let S := Submodule.span K (Set.range A.col)
  let b := (Module.finBasis K S).reindex (finCongr A.rank_eq_finrank_span_cols.symm)
  let a (y : Y) : S := ⟨A.col y, Submodule.subset_span (Set.mem_range_self _)⟩
  refine ⟨fun x i => (b i).val x, fun y i => b.repr (a y) i, ?_⟩
  intro x y
  have eq := congrArg (fun z : S => z.val x) (b.sum_repr (a y))
  simpa [Submodule.coe_sum, Finset.sum_apply, mul_comm, a, Matrix.col] using eq

theorem charge (M : Matrix X Y K) (A B : W → Matrix X Y K)
    (unit : ∀ x y, ∑ w, A w x y = 1)
    (agree : ∀ w x y, A w x y ≠ 0 → B w x y = M x y) :
    M.rank ≤ ∑ w, (A w).rank * (B w).rank := by
  classical
  choose u v ha using fun w => factors (A w)
  choose p q hb using fun w => factors (B w)
  let I := Σ w, Fin (A w).rank × Fin (B w).rank
  let L : Matrix X I K := Matrix.of fun x t => u t.1 x t.2.1 * p t.1 x t.2.2
  let R : Matrix I Y K := Matrix.of fun t y => v t.1 y t.2.1 * q t.1 y t.2.2
  have e : M = L * R := by
    ext x y
    rw [Matrix.mul_apply]
    change M x y = ∑ t : Σ w, Fin (A w).rank × Fin (B w).rank, L x t * R t y
    rw [Fintype.sum_sigma]
    conv_lhs => rw [← one_mul (M x y), ← unit x y, Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro w _
    have h : A w x y * M x y = A w x y * B w x y := by
      by_cases h0 : A w x y = 0
      · simp [h0]
      · rw [agree w x y h0]
    rw [h, ← ha w x y, ← hb w x y, Fintype.sum_prod_type, Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i _
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    exact mul_mul_mul_comm _ _ _ _
  rw [e]
  exact (Matrix.rank_mul_le_left L R).trans
    (L.rank_le_card_width.trans (by simp [I, Fintype.card_sigma]))

#print axioms factors
#print axioms charge
end AnswerRanks
