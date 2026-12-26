import Stock

/-! Source price and finite consequence of the randomized AND transfer.
All counters refer to the padded length N, including the negation schedule. -/

namespace Cslib.Circuits.Boolean.Prescribed
open Host Signed Convexity Cslib.BitString

def height (L p : ℕ) := L / (8*(p+1))
def bands (p : ℕ) := 2^(2*p)
def seedBits (L p : ℕ) := (bands p * height L p - 1) / copies p
def live (L p : ℕ) := copies p * seedBits L p

/-- A deliberately loose bound for the core including a complete clip tree
for every band, all address logic and two shared constants. -/
def corePrice (M D B : ℕ) := 2^16 * (M+1)^4 * B^2 * (M+1)^D

theorem spare {L p : ℕ} (hp : 10 ≤ p) (hL : 2^p ≤ L) :
    32 * (p+1) ≤ L := by
  suffices 32 * (p+1) ≤ 2^p from this.trans hL
  clear hL
  induction p, hp using Nat.le_induction with
  | base => decide
  | succ n hn ih => rw [pow_succ]; omega

theorem source_price {N L p : ℕ} (hN : 2^L ≤ N)
    (hp : 10 ≤ p) (lo : 2^p ≤ L) (hi : L < 2^(p+1)) :
    let D := height L p
    let B := bands p
    let M := live L p
    M+1 ≤ B*D ∧ M < N ∧ corePrice M D B + (N-M) ≤ N^2 := by
  let D := height L p
  let B := bands p
  let M := live L p
  have room := spare hp lo
  have dpos : 0 < D := Nat.div_pos (by omega) (by omega)
  have bpos : 0 < B := Nat.pow_pos (by decide)
  have total := Nat.mul_pos bpos dpos
  have fits : M+1 ≤ B*D := by
    have h := Nat.mul_div_le (B*D-1) (copies p)
    change copies p * ((B*D-1) / copies p) + 1 ≤ B*D
    omega
  have short : D ≤ L := Nat.div_le_self _ _
  have width : M+1 ≤ 2^(3*(p+1)) := by
    apply fits.trans
    have h := Nat.mul_le_mul_left B (short.trans hi.le)
    unfold B bands at h
    rw [← pow_add] at h
    exact h.trans (Nat.pow_le_pow_right (by decide) (by omega))
  have lower : M < N :=
    (width.trans (Nat.pow_le_pow_right (by decide : 0 < 2)
      (show 3*(p+1) ≤ L by omega))).trans hN
  have per : 8*(p+1)*D ≤ L := Nat.mul_div_le L (8*(p+1))
  have exponent : 16 + 3*(p+1)*4 + (2*p)*2 + 3*(p+1)*D ≤ L := by
    rw [Nat.mul_assoc] at per
    rw [Nat.mul_assoc 3 (p+1) D]
    omega
  have payment : corePrice M D B ≤ N := by
    unfold corePrice
    apply le_trans (Nat.mul_le_mul
      (Nat.mul_le_mul_right (B^2) (Nat.mul_le_mul_left (2^16) (Nat.pow_le_pow_left width 4)))
      (Nat.pow_le_pow_left width D))
    unfold B bands
    rw [← pow_mul, ← pow_mul, ← pow_mul, ← pow_add, ← pow_add, ← pow_add]
    exact (Nat.pow_le_pow_right (by decide) exponent).trans hN
  have two : 2 ≤ N := (show 2^1 ≤ 2^L from Nat.pow_le_pow_right (by decide) (by omega)).trans hN
  have h := Nat.mul_le_mul_right N two
  refine ⟨fits, lower, ?_⟩
  rw [sq]
  change corePrice M D B + (N-M) ≤ _
  omega

/-- A fixed projection onto the hard component of every copy suffices,
even if the receiver is an arbitrary pointwise mixture with shared wires. -/
theorem target_price {N u p e v J : ℕ} {F : BooleanFunction N} {g : BooleanFunction e}
    (ρ : Fin N → Fin (copies p * e) ⊕ Bool)
    (factors : ∀ x, F (substitute ρ x) = true ↔
      ∀ j : Fin (copies p), g (fun k => x (finProdFinEquiv (j, k))) = true)
    (one : g (fun _ => true) = true)
    (hard : ∀ k, IsTest k g → 2 ^ (2 * v) < e + k + 2)
    (fits : copies p * e ≤ N) (epos : 0 < e) (scale : u+N+2 ≤ 2^J)
    {ι : Type*} [Fintype ι] (law : StdSimplex ℝ ι) (c : ι → Circuit signature N 1)
    (size : ∀ i, (c i).size ≤ u) (neg : ∀ i, (c i).program.cost notCost ≤ p)
    (good : ∀ x, (2 : ℝ) / 3 ≤ ∑ j, law.weights j *
      ((decide ((c j).eval interpretation x 0 = F x)).toNat : ℝ)) :
    v < 64*J := by
  have cap : 2^p ≤ N := calc
    _ ≤ copies p := by unfold copies; omega
    _ ≤ copies p * e := Nat.le_mul_of_pos_right _ epos
    _ ≤ _ := fits
  have edges := (Nat.le_mul_of_pos_left e (show 0 < copies p by unfold copies; omega)).trans fits
  by_contra! large
  have small := price (by omega : N ≤ 12 * (u+N) + 6) scale cap edges fits
  have high : ¬ IsTest (voteCost (copies p * e) (u+N+2) p) g := by
    intro test
    have up := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.mul_le_mul_left 2 large)
    exact (not_lt_of_ge (small.trans up)) (hard _ test)
  have bad := bound_in_band (lo := 0) (D := N+1) ρ (fun x =>
    ⟨Nat.zero_le _, by simpa using Nat.lt_succ_of_le (weight_le_length (substitute ρ x))⟩) factors one high law c
    (fun i => (size i).trans (Nat.le_add_right _ N)) neg (fun x _ _ => good x)
  unfold copies at bad
  omega

#print axioms source_price
#print axioms target_price

end Cslib.Circuits.Boolean.Prescribed
