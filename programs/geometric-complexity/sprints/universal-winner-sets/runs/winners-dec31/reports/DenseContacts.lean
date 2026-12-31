import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace DenseContacts

/-- Residual length probability, row normalization and conditional word law. -/
theorem ternary (t p : ℝ) (h : t ≤ 1/2) :
    let m := (1-p)*(2-t)/(2*(1-t))
    let a := (1-t)/(2-t)
    m*a = (1-p)/2 ∧ m*(1-a)*(1-t) = (1-p)/2 ∧ (1-m)+m*(1-a)*t = p := by
  have h1 : 1-t ≠ 0 := by linarith
  have h2 : 2-t ≠ 0 := by linarith
  dsimp
  constructor
  · field_simp
    ring
  constructor
  · field_simp
    ring
  · field_simp
    ring

/-- Bounding the tilted row mass by the valid moment weight. -/
theorem reweight (w a : ℝ) (hw : 0 < w) (ha : w ≤ a)
    (j n : ℕ) (hj : j ≤ n) :
    a^j * w^n ≤ w^j * a^n := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hj
  rw [pow_add, pow_add]
  calc
    _ = (a^j*w^j)*w^k := by ring
    _ ≤ (a^j*w^j)*a^k := mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ hw.le ha _) (by exact mul_nonneg (pow_nonneg (hw.le.trans ha) _) (by positivity))
    _ = _ := by ring

/-- One mismatch transition costs at most the old mismatch plus a bit. -/
theorem step {S : Type} (f : S → Bool → S) (u v : S) (a b : Bool)
    [DecidableEq S] :
    (if f u a = f v b then 0 else 1 : ℕ) ≤
    (if u = v then 0 else 1 : ℕ) + (if a = b then 0 else 1 : ℕ) := by
  by_cases h : u = v
  · subst v
    by_cases e : a = b
    · subst b
      simp
    · simp [e]
      split <;> decide
  · simp [h]
    split_ifs <;> decide

/-- A smaller raw label has larger complement count. -/
theorem counts (a b m : ℕ) (h : a < b) (hm : b ≤ m) :
    m-b < m-a := by omega

/-- Reconcile the parity and count reserves before the orientation split. -/
theorem pool (d m g L H P Q : ℝ) :
    d*m*(1+g)*(L-H) + d*(1+g)*(m*H-P) + d*(g*P-Q) + d*(P+Q)
      = d*m*(1+g)*L := by ring

theorem orient (a b x : ℝ) :
    (1-a)*b + (1-x)*a*(1-b) + x*a*(1-b) = a*(1-b)+(1-a)*b := by ring

/-- A fixed nonzero difference sees one fair bit even with an arbitrary offset. -/
theorem fair (a b : Bool) :
    (if a = b then 1 else 0 : ℕ) + (if a = !b then 1 else 0 : ℕ) = 1 := by
  cases a <;> cases b <;> decide

#print axioms ternary
#print axioms reweight
#print axioms step
#print axioms counts
#print axioms pool
#print axioms orient
#print axioms fair
end DenseContacts
