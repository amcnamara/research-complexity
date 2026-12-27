import Std

namespace Polylog

/-- Positive closure from the least rank by the defined jump. -/
inductive Rank (r n : Nat) : Nat → Prop
  | first (h : 0 < n) : Rank r n 0
  | next {x} (prev : Rank r n x) (fits : (x+1)*r-1 < n) : Rank r n ((x+1)*r-1)

theorem powers (r n x : Nat) (hr : 1 < r) :
    Rank r n x ↔ ∃ i : Nat, x+1 = r^i ∧ r^i ≤ n := by
  constructor
  · intro h
    induction h with
    | first h => exact ⟨0, by simp, by simpa using h⟩
    | @next x _ fits ih =>
      obtain ⟨i, eq, _⟩ := ih
      have pos : 0 < (x+1)*r := Nat.mul_pos (by omega) (by omega)
      refine ⟨i+1, ?_⟩
      rw [Nat.pow_succ, ← eq]
      omega
  · rintro ⟨i, eq, small⟩
    induction i generalizing x with
    | zero =>
      rw [Nat.pow_zero] at eq small
      rw [show x = 0 by omega]
      exact .first (by omega)
    | succ i ih =>
      change x+1 = r^(i+1) at eq
      have pos : 0 < r^i := Nat.pow_pos (by omega)
      have le := Nat.pow_lt_pow_succ (n := i) hr
      have prev := ih (r^i-1) (by omega) (by omega)
      have step : (r^i-1+1)*r-1 = x := by
        rw [Nat.sub_add_cancel pos, ← Nat.pow_succ, ← eq, Nat.add_sub_cancel]
      rw [← step]
      exact .next prev (by omega)

def ranks (r L : Nat) := (List.range L).map fun i => r^i-1

theorem listRanks (r n L x : Nat) (hr : 1 < r) (upper : n+1 ≤ r^L)
    (least : ∀ j, j < L → r^j ≤ n) :
    x ∈ ranks r L ↔ Rank r n x := by
  rw [powers r n x hr, ranks, List.mem_map]
  constructor
  · rintro ⟨i, hi, he⟩
    have pos : 0 < r^i := Nat.pow_pos (by omega)
    exact ⟨i, by omega, least i (List.mem_range.mp hi)⟩
  · rintro ⟨i, he, small⟩
    have lt : i < L := (Nat.pow_lt_pow_iff_right hr).mp (by omega)
    exact ⟨i, List.mem_range.mpr lt, by omega⟩

theorem distinctRanks (r L : Nat) (hr : 1 < r) : (ranks r L).Nodup := by
  apply List.pairwise_map.mpr
  apply List.Pairwise.imp _ List.pairwise_lt_range
  intro i j h
  have lt := Nat.pow_lt_pow_of_lt hr h
  have pos : 0 < r^i := Nat.pow_pos (by omega)
  change r^i-1 ≠ r^j-1
  omega

/-- Indices in two lists with simultaneous immediate successor. -/
inductive Pair (a b : Nat) : Nat → Nat → Prop
  | first (ha : 0 < a) (hb : 0 < b) : Pair a b 0 0
  | next {i j} (prev : Pair a b i j) (ha : i+1 < a) (hb : j+1 < b) :
      Pair a b (i+1) (j+1)

theorem aligned (a b i j : Nat) :
    Pair a b i j ↔ i = j ∧ i < a ∧ j < b := by
  constructor
  · intro h
    induction h with
    | first ha hb => exact ⟨rfl, ha, hb⟩
    | next _ ha hb ih => exact ⟨by omega, ha, hb⟩
  · rintro ⟨rfl, ha, hb⟩
    induction i with
    | zero => exact .first ha hb
    | succ i ih => exact .next (ih (by omega) (by omega)) ha hb

/-- The first list has one entry per ordered k-tuple of ranks, the
    second one per marked point. The last tuple must be reached. -/
def test (r L k b : Nat) :=
  let a := (ranks r L).length^k
  ∃ j, Pair a b (a-1) j

theorem threshold (r L k b : Nat) (pos : 0 < L) :
    test r L k b ↔ L^k ≤ b := by
  have big : 0 < L^k := Nat.pow_pos pos
  simp only [test, ranks, List.length_map, List.length_range, aligned]
  constructor
  · rintro ⟨j, h⟩
    omega
  · intro le
    exact ⟨L^k-1, by omega⟩

theorem twoSigns (r L k n b : Nat) (pos : 0 < L) :
    test r L k b ∧ test r L k (n-b) ↔ L^k ≤ min b (n-b) := by
  rw [threshold _ _ _ _ pos, threshold _ _ _ _ pos, Nat.le_min]

#print axioms listRanks
#print axioms distinctRanks
#print axioms aligned
#print axioms twoSigns

end Polylog
