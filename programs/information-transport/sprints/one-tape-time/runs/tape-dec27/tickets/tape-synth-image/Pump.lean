import Std

/- The length and configuration implications of two.md.
   The existence of a legal joined path is an explicit hypothesis. -/

namespace SparseImage.Pump

/-- Every increasing arithmetic progression hits the k-th dyadic
    interval when the start is at most 2^k and the step is smaller. -/
theorem hit {n d k : Nat} (dpos : 0 < d) (start : n ≤ 2 ^ k)
    (step : d < 2 ^ k) : ∃ j, (n + d * j).log2 = k := by
  let r := 2 ^ k - n
  have total := Nat.div_add_mod r d
  have modlt := Nat.mod_lt r dpos
  have rdef : r + n = 2 ^ k := Nat.sub_add_cancel start
  refine ⟨r / d + 1, ?_⟩
  have min : 2 ^ k < n + d * (r / d + 1) := by
    rw [Nat.mul_succ]
    omega
  have max : n + d * (r / d + 1) < 2 ^ (k + 1) := by
    rw [Nat.mul_succ, Nat.pow_succ]
    omega
  have pos : n + d * (r / d + 1) ≠ 0 := by omega
  have below := (Nat.le_log2 pos).mpr (Nat.le_of_lt min)
  have above := (Nat.log2_lt pos).mpr max
  omega

theorem noProgression {n d c : Nat} (dpos : 0 < d)
    (fixed : ∀ j, (n + d * j).log2 % 2 = c) : False := by
  let k := n + d
  have small : n < 2 ^ k := by have := Nat.lt_two_pow_self (n := k); unfold k at *; omega
  have short : d < 2 ^ k := by have := Nat.lt_two_pow_self (n := k); unfold k at *; omega
  have grows : 2 ^ k ≤ 2 ^ (k + 1) := Nat.pow_le_pow_right (by decide) (by omega)
  obtain ⟨i, hi⟩ := hit (k := k) dpos (Nat.le_of_lt small) short
  obtain ⟨j, hj⟩ := hit (k := k+1) (n := n) dpos (by omega) (by omega)
  have a := fixed i
  have b := fixed j
  rw [hi] at a
  rw [hj] at b
  omega

/-- admissible means accepting on the chosen regular slice, retaining
    the near edge record and the inner history from the original run.
    A join takes the original far interior and a current near exterior. -/
theorem silent {Run : Type} (size : Run → Nat) (admissible : Run → Prop)
    {near far c : Nat} (r : Run) (base : admissible r) (order : near ≤ far)
    (fixed : ∀ q, admissible q → (size q).log2 % 2 = c)
    (join : ∀ q, admissible q →
      ∃ z, admissible z ∧ size z + near = size q + far) : far = near := by
  by_cases eq : far = near
  · exact eq
  let d := far - near
  have pos : d > 0 := by unfold d; omega
  have family : ∀ j : Nat, ∃ q, admissible q ∧ size q = size r + d * j := by
    intro j
    induction j with
    | zero => exact ⟨r, base, by simp⟩
    | succ j ih =>
      obtain ⟨q, hq, hsize⟩ := ih
      obtain ⟨z, hz, hjoin⟩ := join q hq
      refine ⟨z, hz, ?_⟩
      rw [Nat.mul_succ]
      have hd : d + near = far := Nat.sub_add_cancel order
      omega
  exfalso
  apply noProgression (n := size r) (c := c) pos
  intro j
  obtain ⟨q, hp, hlen⟩ := family j
  rw [← hlen]
  exact fixed q hp

/-- Two active tiles ordered outwards cannot have equal near-edge
    records. The first tile contributes at least one advance to the gap. -/
theorem distinct {I Record Run : Type} (trace : I → Record) (inside : I → Nat)
    (i j : I) (positive : inside i < inside j)
    (size : Run → Nat) (admissible : Run → Prop) {c : Nat}
    (r : Run) (base : admissible r)
    (fixed : ∀ q, admissible q → (size q).log2 % 2 = c)
    (duplication : trace i = trace j → ∀ q, admissible q →
      ∃ z, admissible z ∧ size z + inside i = size q + inside j) :
    trace i ≠ trace j := by
  intro h
  have eq := silent size admissible r base (Nat.le_of_lt positive) fixed (duplication h)
  omega

/-- For each payload position the answer to its continuation is a
    deterministic function of this same configuration and the index. -/
theorem recover {I Config : Type} (c : Bool)
    (cfg : (I → Bool) → Config) (accept : Config → I → Prop)
    (probe : ∀ x i, accept (cfg x) i ↔ x i = c)
    (x y : I → Bool) (same : cfg x = cfg y) : x = y := by
  funext i
  have h : x i = c ↔ y i = c := by rw [← probe, same, probe]
  cases c <;> cases hx : x i <;> cases hy : y i <;> simp_all

#print axioms hit
#print axioms noProgression
#print axioms silent
#print axioms distinct
#print axioms recover

end SparseImage.Pump
