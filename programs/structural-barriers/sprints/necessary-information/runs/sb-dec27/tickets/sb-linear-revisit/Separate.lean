import Scales

/-! The same hard table is used at every scale. Half-open length
intervals at geometrically increasing parameters do not overlap. -/
namespace Revisit.Gap
open Finset
open scoped Classical
noncomputable section

variable {I V G : Type} [Fintype I] [DecidableEq I]
  {R : Records I V} {x : Table I} {n k : ℕ} {P : Paths R x n k}

variable {r m : ℕ}
def digit (k r j : ℕ) := 4^j*(4*(k+r+2))

lemma grow {j l : ℕ} (h : j < l) : 4 * digit k r j ≤ digit k r l := by
  unfold digit
  rw [← Nat.mul_assoc, Nat.mul_comm 4,← pow_succ]
  exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide) h)

lemma valid (log : n ≤ 2^r) (space : 16*digit k r (m-1) ≤ n)
    {j : ℕ} (hj : j < m) : Scale n k r (digit k r j) := by
  refine ⟨log,?_,?_⟩
  · exact Nat.le_mul_of_pos_left _ (by exact Nat.pow_pos (by decide))
  exact (Nat.mul_le_mul_left 16 (Nat.mul_le_mul_right _
    (Nat.pow_le_pow_right (by decide) (show j ≤ m-1 by omega)))).trans space

lemma sizes (log : n ≤ 2^r) (space : 16*digit k r (m-1) ≤ n) :
    m ≤ r+1 ∧ m ≤ n ∧ k ≤ n := by
  have x : 2^(m-1) ≤ digit k r (m-1) :=
    (Nat.pow_le_pow_left (show 2 ≤ 4 by decide) (m-1)).trans
      (Nat.le_mul_of_pos_right _ (by omega))
  have base : 4*(k+r+2) ≤ digit k r (m-1) :=
    Nat.le_mul_of_pos_left _ (Nat.pow_pos (by decide))
  have lm := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    (show 2^(m-1) ≤ 2^r by omega)
  have := large_power (m-1)
  omega

variable [Fintype G] (P) (S : Scan P G)
def gates (r j : ℕ) := interval P S (2^(n-8*digit k r j)) (2^(n-2*digit k r j))
def omitted (r j : ℕ) := absent P S (2^(n-8*digit k r j)) (2^(n-2*digit k r j))

lemma apart (r : ℕ) {j l : ℕ} (h : j < l) : Disjoint (gates P S r j) (gates P S r l) := by
  have := grow (k := k) (r := r) h
  have le := Nat.pow_le_pow_right (by decide : 0 < 2)
    (show n-2*digit k r l ≤ n-8*digit k r j by omega)
  exact disjoint_left.mpr fun _ ha hb =>
    not_lt_of_ge (le.trans (mem_filter.mp ha).2.1) (mem_filter.mp hb).2.2

variable [Fintype V]

include S in
theorem separate (size : Fintype.card I = 2^n)
    (enough : 2^n ≤ Fintype.card G)
    (small : Fintype.card V ≤ 2^k*(n*2^n)) (hard : ∀ u, (R.served u x).card < 6*n)
    (log : n ≤ 2^r) (pos : 1 ≤ m) (space : 16*digit k r (m-1) ≤ n) :
    m*2^n ≤ 2*Fintype.card G := by
  have dis : (↑(range m) : Set ℕ).PairwiseDisjoint (gates P S r) := by
    intro j _ l _ ne
    rcases lt_or_gt_of_ne ne with h|h
    · exact apart P S r h
    exact (apart P S r h).symm
  have once : ∑ j ∈ range m, (gates P S r j).card ≤ Fintype.card G := by
    rw [← card_biUnion dis]
    exact card_le_univ _
  have each (j : ℕ) (hj : j ∈ range m) : m*(omitted P S r j).card ≤ Fintype.card G := by
    have ok := valid log space (mem_range.mp hj)
    have := (sizes log space).1
    have := ok.base
    have cap := single ok P S size enough small hard
    apply Nat.le_of_mul_le_mul_left _ (show 0 < 4 by decide)
    rw [← Nat.mul_assoc]
    exact (Nat.mul_le_mul_right _ (show 4*m ≤ digit k r j by omega)).trans cap
  have all := sum_le_sum each
  rw [← mul_sum,sum_const,nsmul_eq_mul,Nat.cast_id,card_range] at all
  have lost := Nat.le_of_mul_le_mul_left all pos
  have cells (j : ℕ) (_ : j ∈ range m) :
      2^n ≤ (omitted P S r j).card + (gates P S r j).card :=
    size.ge.trans (misses P S _ _)
  have count := sum_le_sum cells
  rw [sum_add_distrib,sum_const,nsmul_eq_mul,Nat.cast_id,card_range] at count
  omega

#print axioms separate
end
end Revisit.Gap
