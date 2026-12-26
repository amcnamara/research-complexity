import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/- Independent arithmetic for the rectangular stream. The formulas for
   one signed evaluator, one count table and one multiplexer level are
   assumptions about the serialization, checked separately. -/
namespace UniformCheck

def node (m v : ℕ) := 2*m^2 + 4*v^3 + 6*v^2 + v + 2

def tree (m v : ℕ) : ℕ → ℕ
  | 0 => 2*m^2 + 1
  | d+1 => node m v + m * tree m v d

def decoder : ℕ → ℕ
  | 0 => 0
  | q+1 => decoder q + (4*2^q + 1)

def charge (m v d q : ℕ) :=
  2 + 2^q * tree m v d + 2*m^2 + decoder q + 2*2^q

theorem decode_cost (q : ℕ) : decoder q + 4 = 4*2^q + q := by
  induction q with
  | zero => rfl
  | succ q ih => rw [decoder, pow_succ]; omega

theorem tree_bound (m v d : ℕ) (hv : v ≤ 2*m) :
    tree m v d ≤ 128 * (m+1)^3 * (m+1)^d := by
  have per : node m v ≤ 128 * (m+1)^3 := by
    calc
      node m v ≤ node m (2*m) := by unfold node; gcongr
      _ ≤ _ := by unfold node; ring_nf; omega
  induction d with
  | zero => rw [tree]; ring_nf; omega
  | succ d ih =>
    have grow : 1 ≤ (m+1)^d := Nat.one_le_pow _ _ (by omega)
    have top : node m v ≤ 128 * (m+1)^3 * (m+1)^d :=
      per.trans (Nat.le_mul_of_pos_right _ grow)
    rw [tree, pow_succ]
    exact (Nat.add_le_add top (Nat.mul_le_mul_left m ih)).trans_eq (by ring)

theorem majorant (m v d q : ℕ) (hv : v ≤ 2*m) :
    charge m v d q ≤ 2^16 * (m+1)^4 * (2^q)^2 * (m+1)^d := by
  have hq : q < 2^q := Nat.lt_two_pow_self
  have hd := decode_cost q
  have hc : decoder q ≤ 5 * 2^q := by omega
  unfold charge
  calc
    _ ≤ 2 + 2^q * (128 * (m+1)^3 * (m+1)^d) + 2*m^2 + 5*2^q + 2*2^q := by
      gcongr
      exact tree_bound m v d hv
    _ ≤ _ := by
      obtain ⟨a, ha⟩ := Nat.exists_eq_add_of_le (show 1 ≤ 2^q by omega)
      obtain ⟨b, hb⟩ := Nat.exists_eq_add_of_le (show 1 ≤ (m+1)^d from
        Nat.one_le_pow _ _ (by omega))
      rw [ha, hb]
      ring_nf
      omega

/-- Input m is the total core bit count and v counts vertices on both shores.
    The three inequalities on l, m, d are the integer schedule bounds. -/
theorem linear (n l p m v d : ℕ) (hn : 2^l ≤ n) (hp : 10 ≤ p) (hv : v ≤ 2*m)
    (space : 32*(p+1) ≤ l) (size : m+1 ≤ 2^(3*(p+1))) (width : 8*(p+1)*d ≤ l) :
    charge m v d (2*p) + (n-m) ≤ 2*n := by
  have exponent : 16 + 3*(p+1)*4 + 2*p*2 + 3*(p+1)*d ≤ l := by
    rw [Nat.mul_assoc] at width
    rw [Nat.mul_assoc 3 (p+1) d]
    omega
  have main : charge m v d (2*p) ≤ n := by
    refine (majorant _ _ _ _ hv).trans ?_
    apply le_trans (Nat.mul_le_mul
      (Nat.mul_le_mul_right ((2^(2*p))^2) (Nat.mul_le_mul_left (2^16)
        (Nat.pow_le_pow_left size 4))) (Nat.pow_le_pow_left size d))
    rw [← pow_mul, ← pow_mul, ← pow_mul, ← pow_add, ← pow_add, ← pow_add]
    exact (Nat.pow_le_pow_right (by decide) exponent).trans hn
  omega

/-- The actual floor schedule needs no assumptions on rounding, beyond
    l and p being the indicated bit lengths and p being in the large case. -/
theorem schedule (n l p : ℕ) (hn : 2^l ≤ n) (hp : 10 ≤ p)
    (lo : 2^p ≤ l) (hi : l < 2^(p+1)) :
    let d := l / (8*(p+1))
    let t := 6*(2^p-1)+1
    let m := t * ((2^(2*p)*d-1) / t)
    m+1 ≤ 2^(2*p)*d ∧ ∀ v ≤ 2*m, charge m v d (2*p) + (n-m) ≤ 2*n := by
  intro d t m
  have room : 32*(p+1) ≤ l := by
    refine le_trans ?_ lo
    clear hn lo hi d t m
    induction p, hp using Nat.le_induction with
    | base => decide
    | succ p _ ih => rw [pow_succ]; omega
  have hd : 0 < d := Nat.div_pos (by omega) (by omega)
  have pos : 0 < 2^(2*p)*d := Nat.mul_pos (by exact Nat.two_pow_pos _) hd
  have fits : m+1 ≤ 2^(2*p)*d := by
    have h : m ≤ 2^(2*p)*d-1 := Nat.mul_div_le _ _
    omega
  refine ⟨fits, fun v hv => linear n l p m v d hn hp hv room ?_ (Nat.mul_div_le _ _)⟩
  have hd' : d ≤ l := Nat.div_le_self _ _
  calc
    m+1 ≤ 2^(2*p)*d := fits
    _ ≤ 2^(2*p)*2^(p+1) := Nat.mul_le_mul_left _ (hd'.trans hi.le)
    _ = 2^(2*p+(p+1)) := (pow_add _ _ _).symm
    _ ≤ _ := Nat.pow_le_pow_right (by decide) (by omega)

#print axioms decode_cost
#print axioms tree_bound
#print axioms majorant
#print axioms linear
#print axioms schedule
end UniformCheck
