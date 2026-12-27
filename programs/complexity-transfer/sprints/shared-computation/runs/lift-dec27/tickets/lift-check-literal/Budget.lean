import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Sqrt
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Conditional arithmetic for the cutwidth estimate. The graph arguments
   producing growth, heavy, stack and trace are separate hand proofs. -/
namespace LiteralCheck

/-- Place s disjoint blocks (4s + i b, 4s + (i+1)b] with
    b = s - 8. A physical edge has a single static position, irrespective
    of how often that position occurs on paths for different words. -/
theorem oneWindow {Edge : Type} (edges : Finset Edge) (label : Edge → ℕ)
    (s L : ℕ) (large : 10 ≤ s) (fits : s*s ≤ L) :
    ∃ p q : ℕ, 4*s < p ∧ p < q ∧ q ≤ L-4*s ∧ q+1-p = s-8 ∧
      s * (edges.filter (fun e => p ≤ label e ∧ label e ≤ q)).card ≤ edges.card := by
  classical
  let b := s-8
  have width : 2 ≤ b := by dsimp [b]; omega
  let blocks := Finset.range s
  let block (i : ℕ) := edges.filter fun e =>
    4*s+i*b+1 ≤ label e ∧ label e ≤ 4*s+(i+1)*b
  have disj : (blocks : Set ℕ).PairwiseDisjoint block := by
    intro i _ j _ ne
    rw [Function.onFun, Finset.disjoint_left]
    intro h hi hj
    obtain ⟨_, a, c⟩ := Finset.mem_filter.mp hi
    obtain ⟨_, d, f⟩ := Finset.mem_filter.mp hj
    rcases lt_or_gt_of_ne ne with lt|gt
    · have := Nat.mul_le_mul_right b (show i+1 ≤ j from lt)
      omega
    · have := Nat.mul_le_mul_right b (show j+1 ≤ i from gt)
      omega
  have union : blocks.biUnion block ⊆ edges := by
    intro h hh
    obtain ⟨i, _, hi⟩ := Finset.mem_biUnion.mp hh
    exact (Finset.mem_filter.mp hi).1
  have total : (∑ i ∈ blocks, (block i).card) ≤ edges.card := by
    rw [← Finset.card_biUnion disj]
    exact Finset.card_le_card union
  have cost : (∑ i ∈ blocks, s*(block i).card) ≤ ∑ _i ∈ blocks, edges.card := by
    rw [← Finset.mul_sum, Finset.sum_const]
    have card : blocks.card = s := Finset.card_range s
    rw [card]
    change s * _ ≤ s * edges.card
    exact Nat.mul_le_mul_left _ total
  have someBlock : blocks.Nonempty := ⟨0, Finset.mem_range.mpr (by omega)⟩
  obtain ⟨i, hi, cheap⟩ := Finset.exists_le_of_sum_le someBlock cost
  have right := Nat.mul_le_mul_right b (show i+1 ≤ s from Finset.mem_range.mp hi)
  have full : s*b + 8*s = s*s := by
    rw [Nat.mul_comm 8, ← Nat.mul_add, show b + 8 = s by dsimp [b]; omega]
  refine ⟨4*s+i*b+1, 4*s+(i+1)*b, ?_, ?_, ?_, ?_, cheap⟩
  all_goals
    simp only [Nat.add_mul, Nat.one_mul] at *
    omega

/-- Arithmetic of the core reduction. The inputs are the disjoint ball
    count and the bound on twice the excess from the simple quotient. -/
theorem chainBudget {g L m centers J : ℕ} (length : 3 ≤ g)
    (small : m < g*L) (packing : centers*((g-3)/10+1) ≤ m)
    (excess : J ≤ centers*centers) :
    8*((g-3)/10)+2 < g ∧ 3*J ≤ 1000*L^2 := by
  let r := (g-3)/10
  have gBound : g ≤ 12*(r+1) := by dsimp [r]; omega
  have net : centers ≤ 12*L := by
    apply Nat.le_of_mul_le_mul_left _ (show 0 < g by omega)
    calc
      g*centers ≤ (12*(r+1))*centers := Nat.mul_le_mul_right _ gBound
      _ = 12*(centers*(r+1)) := by ring
      _ ≤ 12*(g*L) := Nat.mul_le_mul_left _ (packing.trans small.le)
      _ = g*(12*L) := by ring
  have size := excess.trans (Nat.mul_le_mul net net)
  exact ⟨by omega, by nlinarith⟩

private theorem logCube (d : ℕ) : (d+1)^3 ≤ 8*2^d := by
  have fromThree (j : ℕ) (hj : 3 ≤ j) : (j+1)^3 ≤ 8*2^j := by
    induction j, hj using Nat.le_induction with
    | base => decide
    | succ j hj ih =>
      have scale : 4*(j+2) ≤ 5*(j+1) := by omega
      have c := Nat.pow_le_pow_left scale 3
      rw [Nat.pow_succ 2]
      nlinarith
  match d with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | k+3 => exact fromThree (k+3) (by omega)

private theorem logIndex {i d N : ℕ} (a : 2^i ≤ N) (b : N < 2^(d+1)) :
    i ≤ d := by
  by_contra! h
  have c := Nat.pow_le_pow_right (by decide : 0 < 2) (show d+1 ≤ i by omega)
  omega

theorem fallback {g N P d : ℕ} (lo : 2^d ≤ N) (hi : N < 2^(d+1))
    (growth : 2^((g-1)/2) ≤ N) (fail : P < 16 ∨ 2^P.sqrt < N) :
    g*P ≤ 32*N := by
  have rad := logIndex growth hi
  have girth : g ≤ 2*(d+1) := by omega
  rcases fail with small | many
  · have lin := Nat.lt_two_pow_self (n := d)
    exact (Nat.mul_le_mul girth (show P ≤ 16 by omega)).trans (by omega)
  · have h := logIndex many.le hi
    have ps : P ≤ (d+1)^2 :=
      (Nat.lt_succ_sqrt' P).le.trans (Nat.pow_le_pow_left (by omega) _)
    calc
      g*P ≤ 2*(d+1)*(d+1)^2 := Nat.mul_le_mul girth ps
      _ = 2*(d+1)^3 := by ring
      _ ≤ 32*N := by have := logCube d; omega

theorem cutwidth {N g P Q W : ℕ} (cycle : g ≤ N)
    (growth : 2^((g-1)/2) ≤ N) (heavy : g*Q ≤ 2*N)
    (stack : W ≤ Q + 3*(P+1))
    (trace : 16 ≤ P → N ≤ 2^P.sqrt → g*(P + P.sqrt) ≤ 2^37*N) :
    g*W ≤ (3*2^37+5)*N := by
  have cost : g*P ≤ 2^37*N := by
    by_cases small : P < 16 ∨ 2^P.sqrt < N
    · have pos : N ≠ 0 := by
        have : 0 < 2^((g-1)/2) := by positivity
        omega
      have t := fallback (Nat.pow_log_le_self 2 pos)
        (Nat.lt_pow_succ_log_self (by decide : 1 < 2) N) growth small
      omega
    · push_neg at small
      exact (Nat.mul_le_mul_left g (Nat.le_add_right P P.sqrt)).trans
        (trace small.1 small.2)
  have step := Nat.mul_le_mul_left g stack
  rw [show g*(Q + 3*(P+1)) = g*Q + 3*(g*P) + 3*g by ring] at step
  omega

end LiteralCheck

#print axioms LiteralCheck.oneWindow
#print axioms LiteralCheck.chainBudget
#print axioms LiteralCheck.fallback
#print axioms LiteralCheck.cutwidth
