import Std.Tactic

namespace ResidualScore

/-- The score is a clipped excess count. -/
def score (floor width weight : Nat) := min width (weight - floor)

theorem change (floor width wt wt' edits : Nat) (h : wt' ≤ wt + edits) :
    score floor width wt' ≤ score floor width wt + edits := by
  unfold score
  omega

/-- The three boundaries are all internal. The high value is inclusive. -/
theorem four (lo hi period edits : Nat)
    (room : lo + 2 * edits + period ≤ hi) (cap : hi < 4 * period) :
    ∃ cut, (cut = period ∨ cut = 2 * period ∨ cut = 3 * period) ∧
      lo + edits < cut ∧ cut + edits ≤ hi := by
  by_cases a : lo + edits < period
  · exact ⟨period, Or.inl rfl, a, by omega⟩
  by_cases b : lo + edits < 2 * period
  · exact ⟨2 * period, Or.inr (Or.inl rfl), b, by omega⟩
  exact ⟨3 * period, Or.inr (Or.inr rfl), by omega, by omega⟩

/-- Any number of equal-width bins. -/
theorem crossing (lo hi period edits bins : Nat) (pos : 0 < period)
    (room : lo + 2 * edits + period ≤ hi) (cap : hi < bins * period) :
    ∃ i, 0 < i ∧ i < bins ∧
      lo + edits < i * period ∧ i * period + edits ≤ hi := by
  let i := (lo + edits) / period + 1
  have h1 := Nat.mod_add_div (lo + edits) period
  have h2 := Nat.mod_lt (lo + edits) pos
  have eq : i * period = period * ((lo + edits) / period) + period := by
    unfold i
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm _ period]
  have hit : i * period + edits ≤ hi := by omega
  have small : i < bins := by
    apply Nat.lt_of_not_ge
    intro bad
    have hh := Nat.mul_le_mul_right period bad
    omega
  exact ⟨i, Nat.succ_pos _, small, by omega, hit⟩

/-- For one dense block, losing even one unit has an entry cost. -/
theorem dense (floor width weight actual edits slack : Nat)
    (full : floor + width + slack ≤ weight) (near : weight ≤ actual + edits)
    (drop : score floor width actual < width) :
    width + slack ≤ score floor width actual + edits := by
  unfold score at *
  omega

/-- Sum over the edited coordinates of disjoint dense blocks. At least one
    block must lose score before the sum can drop. -/
theorem aggregate (width slack : Nat) (blocks : List (Nat × Nat))
    (each : ∀ p ∈ blocks, p.1 < width → width + slack ≤ p.1 + p.2)
    (cap : ∀ p ∈ blocks, p.1 ≤ width)
    (drop : (blocks.map Prod.fst).sum < blocks.length * width) :
    blocks.length * width + slack ≤
      (blocks.map Prod.fst).sum + (blocks.map Prod.snd).sum := by
  induction blocks with
  | nil => simp at drop
  | cons p ps ih =>
    simp only [List.length_cons, List.map_cons, List.sum_cons, Nat.add_mul,
      Nat.one_mul] at drop ⊢
    have all : ∀ q ∈ ps, q.1 < width → width + slack ≤ q.1 + q.2 :=
      fun q hq => each q (List.mem_cons_of_mem _ hq)
    have bound : ∀ q ∈ ps, q.1 ≤ width :=
      fun q hq => cap q (List.mem_cons_of_mem _ hq)
    have one := each p (by simp)
    have limit := cap p (by simp)
    by_cases e : (ps.map Prod.fst).sum < ps.length * width
    · have h := ih all bound e
      omega
    · omega

theorem excess (r d g width slack observed edits : Nat)
    (count : r + 1 = d + g) (cross : observed < d * width)
    (price : r * width + slack ≤ observed + edits) :
    g * width + slack < edits + width := by
  have eq := congrArg (fun a => a * width) count
  simp only [Nat.add_mul, Nat.one_mul] at eq
  omega

end ResidualScore

#print axioms ResidualScore.change
#print axioms ResidualScore.four
#print axioms ResidualScore.crossing
#print axioms ResidualScore.dense
#print axioms ResidualScore.aggregate
#print axioms ResidualScore.excess
