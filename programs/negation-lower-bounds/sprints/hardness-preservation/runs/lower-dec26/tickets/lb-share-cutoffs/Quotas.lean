import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace Quotas

/-- Two prescriptions with the same total and pivotal difference give
the same incidence at the next weight given agreement at this one. -/
theorem nextPin (q total prev next alt c : ℤ)
    (target : next - (q * total - prev) = q * c)
    (proposed : alt + prev = q * (total + c)) : next = alt := by
  rw [mul_add] at proposed
  omega

/-- The ratio of successive binomial denominations is at most n. -/
theorem adjacent (n i : ℕ) :
    n.choose (i+1) ≤ n * n.choose i := by
  have h := Nat.choose_succ_right_eq n i
  calc
    n.choose (i+1) ≤ n.choose (i+1) * (i+1) :=
      Nat.le_mul_of_pos_right _ (by omega)
    _ = (n-i) * n.choose i := by nlinarith
    _ ≤ n * n.choose i := Nat.mul_le_mul_right _ (by omega)

/-- All remainders below a principal denomination are representable
with at most n coins of each strictly smaller index. -/
theorem rem (n i a : ℕ) (below : a < n.choose i) :
    ∃ f : ℕ → ℕ, (∀ j, f j ≤ n) ∧ (∀ j, i ≤ j → f j = 0) ∧
      ∑ j ∈ Finset.range i, f j * n.choose j = a := by
  induction i generalizing a with
  | zero =>
    simp at below
    exact ⟨fun _ => 0, fun _ => Nat.zero_le _, fun _ _ => rfl, by simp [below]⟩
  | succ i ih =>
    have bound := lt_of_lt_of_le below (adjacent n i)
    have pos : 0 < n.choose i := Nat.pos_of_ne_zero (by
      intro h
      rw [h, mul_zero] at bound
      omega)
    have cnt : a / n.choose i < n := (Nat.div_lt_iff_lt_mul pos).mpr bound
    obtain ⟨f, few, supp, val⟩ := ih (a % n.choose i) (Nat.mod_lt _ pos)
    refine ⟨fun j => if j = i then a / n.choose i else f j, ?_, ?_, ?_⟩
    · intro j
      dsimp only
      split
      · exact cnt.le
      · exact few j
    · intro j hj
      dsimp only
      rw [if_neg (show j ≠ i by omega)]
      exact supp _ (by omega)
    · dsimp only
      rw [Finset.sum_range_succ, if_pos rfl]
      have v : (∑ j ∈ Finset.range i, (if j = i then a / n.choose i else f j) *
          n.choose j) = a % n.choose i := by
        refine Eq.trans ?_ val
        apply Finset.sum_congr rfl
        intro j hj
        rw [if_neg (Finset.mem_range.mp hj).ne]
      rw [v, Nat.mul_comm (a / n.choose i), Nat.mod_add_div]

#print axioms nextPin
#print axioms adjacent
#print axioms rem
end Quotas
