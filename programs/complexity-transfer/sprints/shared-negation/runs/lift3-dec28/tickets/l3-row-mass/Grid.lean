import Mathlib.Data.Nat.Basic

/-!
A charge to strict code changes plus increases of a coarse weight on
positive pairs. The very first charged step starts at a positive, so the
weight budget omits all levels below the least positive weight.
-/
namespace ClippedMass

structure Cell where
  p : ℕ
  q : ℕ
  pos : Prop
  neg : Prop

inductive Walk (base : ℕ) : Cell → ℕ → Prop where
  | start (x : Cell) : Walk base x 0
  | move {x y : Cell} {n c : ℕ} : Walk base x n →
      x.p ≤ y.p → x.q ≤ y.q → (x.pos → base ≤ x.q) →
      (c = 0 ∨ (c = 1 ∧ x.p < y.p ∧ x.pos ∧ y.neg) ∨
        (c = y.q - x.q ∧ x.pos ∧ y.pos)) → Walk base y (n+c)

theorem budget {base n : ℕ} {x : Cell} (path : Walk base x n) :
    n ≤ x.p + (x.q - base) := by
  induction path with
  | start => omega
  | move _ _ _ weight charge ih =>
    rcases charge with rfl | ⟨hc, hp, _, _⟩ | ⟨hc, hx, _⟩
    · omega
    · omega
    · have := weight hx
      omega

/-- Both signs occur at each of the consecutive low-weight cells.
Use the lower constraints imposed by appending one such step. -/
theorem both (N : ℕ) (levels : ℕ → ℕ)
    (edge : ∀ i, N ≤ i → i+1 < 3*N → levels i + 1 ≤ levels (i+1)) :
    ∀ j, N+j < 3*N → j ≤ levels (N+j) := by
  intro j
  induction j with
  | zero => omega
  | succ j ih =>
    intro h
    have first := ih (by omega)
    have next := edge (N+j) (by omega) (by omega)
    exact Nat.le_trans (Nat.succ_le_succ first) next

def code (last pad a : ℕ) := if a < last then a else pad

/-- The reachable positive is below the clip point. The later nearby
positives beat all negative levels inside its cone. -/
theorem clipped {N oldNeg fineNeg plus top high last pad excess : ℕ}
    (size : 4 ≤ N) (old : oldNeg < N) (small : 4*excess ≤ N+3)
    (bound : fineNeg ≤ oldNeg + excess)
    (paired : 2*N-1 ≤ plus) (sub : plus ≤ top)
    (over : top < high) (cap : high ≤ last) (stretch : last ≤ pad) :
    code last pad top < code last pad high ∧ code last pad fineNeg < code last pad plus := by
  unfold code
  split_ifs <;> omega

/-- For any step beating the negative maximum, the fine lower bound on
small deletions forces a large decrease of the normalized mass. -/
theorem charge {d loss threshold newWord unit start next : ℕ}
    (normal : next * 2^loss ≤ start) (large : unit ≤ 2^d)
    (close : loss ≤ d → threshold ≤ newWord) (beats : newWord < threshold) :
    next * (2 * unit) ≤ start := by
  have hl : d+1 ≤ loss := by
    exact Nat.lt_of_not_ge (fun h => (Nat.not_le_of_gt beats) (close h))
  have p : 2 * unit ≤ 2^loss := by
    calc
      2 * unit ≤ 2 * 2^d := Nat.mul_le_mul_left _ large
      _ = 2^(d+1) := by rw [Nat.pow_succ, Nat.mul_comm]
      _ ≤ 2^loss := Nat.pow_le_pow_right (by decide) hl
  exact Nat.le_trans (Nat.mul_le_mul_left next p) normal

#print axioms budget
#print axioms both
#print axioms clipped
#print axioms charge

end ClippedMass
