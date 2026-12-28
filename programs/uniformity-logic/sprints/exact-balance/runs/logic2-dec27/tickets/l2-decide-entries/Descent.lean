import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Linarith

namespace EntryDescent
open Finset

-- For a tree with k+1 levels of choices, check a candidate route
-- from the current subtree downward. Counts need not be small globally.
def step (mass : ℕ → ℕ) (k v : ℕ) : ℕ :=
  if mass (2*v) < 2^k then 2*v else 2*v+1

def leaf (mass : ℕ → ℕ) : ℕ → ℕ → ℕ
  | 0,v => v
  | k+1,v => leaf mass k (step mass k v)

def follows (mass : ℕ → ℕ) : ℕ → ℕ → ℕ → Prop
  | 0,v,z => v = z
  | k+1,v,z => (mass (2*v) < 2^k ∧ follows mass k (2*v) z) ∨
      (2^k ≤ mass (2*v) ∧ follows mass k (2*v+1) z)

theorem forced (mass : ℕ → ℕ) (k v z : ℕ) :
    follows mass k v z ↔ leaf mass k v = z := by
  induction k generalizing v with
  | zero => rfl
  | succ k ih =>
    rw [leaf, step, follows, ih, ih]
    split <;> rename_i h <;> simp [h, show (2^k ≤ mass (2*v)) ↔ ¬ mass (2*v) < 2^k by omega]

-- A consistent path has an empty endpoint if the starting node is underfull.
theorem emptyEnd (mass : ℕ → ℕ) (k v : ℕ) (pos : 0 < v)
    (splits : ∀ i, 0 < i → 2*(i+1) ≤ 2^k*(v+1) →
       mass (2*i) + mass (2*i+1) = mass i)
    (low : mass v < 2^k) : mass (leaf mass k v) = 0 := by
  induction k generalizing v with
  | zero => simp only [leaf, pow_zero] at *; omega
  | succ k ih =>
    rw [leaf]
    have p : 0 < (2:ℕ)^k := by positivity
    have enough : 2*(v+1) ≤ 2^(k+1)*(v+1) := by
      rw [pow_succ]
      exact Nat.mul_le_mul_right _ (by omega)
    have split := splits v pos enough
    apply ih
    · unfold step
      split <;> omega
    · intro i hp hi
      apply splits i hp
      rw [pow_succ]
      unfold step at hi
      split at hi <;> nlinarith
    · rw [pow_succ] at low
      unfold step
      split <;> omega

-- Natural magnitudes of a reflected and an unreflected even power.
def gap (x d : ℕ) := (x-d)+(d-x)

theorem weak (x d k : ℕ) : gap x d ^ (2*k) ≤ (x+d) ^ (2*k) :=
  Nat.pow_le_pow_left (by unfold gap; omega) _

theorem strong (x d k : ℕ) (lo : d ≤ x) (hi : x < 2*d) :
    9^k * gap x d ^ (2*k) ≤ (x+d) ^ (2*k) := by
  rw [show (9:ℕ) = 3^2 from rfl, ← pow_mul, ← mul_pow]
  apply Nat.pow_le_pow_left
  unfold gap
  omega

theorem reflectProduct (T : Finset ℕ) (x d k : ℕ)
    (mem : d ∈ T) (lo : d ≤ x) (hi : x < 2*d) :
    9^k * (∏ q ∈ T, gap x q ^ (2*k)) ≤ ∏ q ∈ T, (x+q) ^ (2*k) := by
  rw [← mul_prod_erase T (fun q => gap x q ^ (2*k)) mem,
      ← mul_prod_erase T (fun q => (x+q) ^ (2*k)) mem, ← Nat.mul_assoc]
  apply Nat.mul_le_mul (strong x d k lo hi)
  exact prod_le_prod (fun _ _ => Nat.zero_le _) (fun q _ => weak x q k)

def reflection (I : Finset ℕ) (a b : ℕ → ℕ) (j : ℕ) :=
  b j * ∏ i ∈ I.erase j, a i

-- No credit from an incorrect path even if off-promise counts are huge.
theorem reject (I : Finset ℕ) (a b : ℕ → ℕ) (j : ℕ)
    (mem : j ∈ I) (bad : a j ≤ b j) :
    (∏ i ∈ I, a i) ≤ ∑ i ∈ I, reflection I a b i := by
  rw [← mul_prod_erase I a mem]
  apply le_trans _ (single_le_sum (f := reflection I a b) (fun i _ => Nat.zero_le _) mem)
  exact Nat.mul_le_mul_right _ bad

theorem accept (I : Finset ℕ) (a b : ℕ → ℕ) (K : ℕ)
    (room : I.card < K) (pos : ∀ j ∈ I, 0 < a j)
    (ratio : ∀ j ∈ I, K * b j ≤ a j) :
    (∑ i ∈ I, reflection I a b i) < ∏ i ∈ I, a i := by
  have hp : 0 < ∏ i ∈ I, a i := prod_pos pos
  apply (Nat.mul_lt_mul_left (by omega : 0 < K)).mp
  calc
    _ = ∑ i ∈ I, K * reflection I a b i := mul_sum _ _ _
    _ ≤ ∑ _ ∈ I, ∏ i ∈ I, a i := by
      refine sum_le_sum fun i hi => ?_
      unfold reflection
      rw [← Nat.mul_assoc, ← mul_prod_erase I a hi]
      exact Nat.mul_le_mul_right _ (ratio i hi)
    _ = I.card * ∏ i ∈ I, a i := by simp
    _ < _ := (Nat.mul_lt_mul_right hp).mpr room

def firstMissing (V : ℕ → Prop) (i : ℕ) := ¬ V i ∧ ∀ j < i, V j

theorem single (V : ℕ → Prop) (i j : ℕ)
    (a : firstMissing V i) (b : firstMissing V j) : i = j := by
  rcases lt_trichotomy i j with h|h|h
  · exact (a.1 (b.2 i h)).elim
  · exact h
  · exact (b.1 (a.2 j h)).elim

#print axioms forced
#print axioms emptyEnd
#print axioms weak
#print axioms strong
#print axioms reflectProduct
#print axioms reject
#print axioms accept
#print axioms single
end EntryDescent
